/-!
# "No choice": the Consequence Argument and fatalism, machine-checked

Van Inwagen's operator N: "p, and no one has (or ever had) any choice about p".
Ability semantics (McKay & Johnson 1996): the agent has a set of actions;
each action may lead to several worlds. The agent can render p false iff
some action guarantees ¬p.

Results:
1. Beta 2 (N p, □(p → q) ⊢ N q) is valid.
2. Beta (N p, N(p → q) ⊢ N q) is invalid: a coin-toss countermodel.
3. Agglomeration (N p, N q ⊢ N(p ∧ q)) is invalid: same countermodel.
4. The Consequence Argument is valid with one premise N(past ∧ laws).
5. With two premises N past and N laws it is invalid in general...
6. ...but valid when every action has a determined outcome.
7. Fatalism (logical and theological) is valid given a necessitating
   past fact that is hard (no choice about it).
8. If past fact and future act necessarily coincide, "no choice about
   the past fact" is equivalent to the conclusion (the Ockhamist reply).
9. A merely true (fallible) belief fixes nothing.
10. Primitives (World: past, laws): determinism + "no action leads to a
    different past" + "no action leads to a world where our laws fail"
    give no leeway and no ultimacy, with no agglomeration needed. Each
    keep premise is needed (local-miracle and backtracking countermodels).

Check: `lean NoChoice.lean` (no output means every proof passed).
-/

structure Model where
  W : Type
  Act : Type
  actual : W
  out : Act → W → Prop          -- the worlds an action may lead to
  nonempty : ∀ a, ∃ w, out a w  -- every action leads somewhere

namespace Model

/-- The agent can render p false: some action guarantees ¬p. -/
def CanFalsify (M : Model) (p : M.W → Prop) : Prop :=
  ∃ a, ∀ w, M.out a w → ¬ p w

/-- N p: p is true and the agent has no choice about it. -/
def N (M : Model) (p : M.W → Prop) : Prop :=
  p M.actual ∧ ¬ M.CanFalsify p

/-- □p: p holds in every world. -/
def Nec (M : Model) (p : M.W → Prop) : Prop :=
  ∀ w, p w

/-- Every action has exactly one possible outcome. -/
def DetActs (M : Model) : Prop :=
  ∀ a v v', M.out a v → M.out a v' → v = v'

end Model

/-! ## Valid rules -/

/-- Rule Alpha: no one has a choice about necessary truths. -/
theorem alpha (M : Model) (p : M.W → Prop) (h : M.Nec p) : M.N p := by
  refine ⟨h _, ?_⟩
  intro ⟨a, ha⟩
  obtain ⟨w, hw⟩ := M.nonempty a
  exact ha w hw (h w)

/-- Rule Beta 2: no choice about p, and p necessitates q: no choice about q. -/
theorem beta2 (M : Model) (p q : M.W → Prop)
    (hp : M.N p) (hpq : M.Nec (fun w => p w → q w)) : M.N q := by
  refine ⟨hpq _ hp.1, ?_⟩
  intro ⟨a, ha⟩
  exact hp.2 ⟨a, fun w hw hpw => ha w hw (hpq w hpw)⟩

/-- The Consequence Argument with one premise about past and laws together. -/
theorem consequence_valid (M : Model) (P L F : M.W → Prop)
    (hPL : M.N (fun w => P w ∧ L w))
    (hdet : M.Nec (fun w => P w ∧ L w → F w)) : M.N F :=
  beta2 M _ F hPL hdet

/-- Agglomeration holds when every action has a determined outcome. -/
theorem agglomeration_det (M : Model) (hd : M.DetActs) (p q : M.W → Prop)
    (hp : M.N p) (hq : M.N q) : M.N (fun w => p w ∧ q w) := by
  refine ⟨⟨hp.1, hq.1⟩, ?_⟩
  intro ⟨a, ha⟩
  obtain ⟨w, hw⟩ := M.nonempty a
  cases Classical.em (p w) with
  | inl hpw =>
    exact hq.2 ⟨a, fun v hv hqv => ha v hv ⟨(hd a v w hv hw) ▸ hpw, hqv⟩⟩
  | inr hpw =>
    exact hp.2 ⟨a, fun v hv hpv => hpw ((hd a v w hv hw) ▸ hpv)⟩

/-- So with determined outcomes, separate premises N past and N laws suffice. -/
theorem consequence_det (M : Model) (hd : M.DetActs) (P L F : M.W → Prop)
    (hP : M.N P) (hL : M.N L)
    (hdet : M.Nec (fun w => P w ∧ L w → F w)) : M.N F :=
  consequence_valid M P L F (agglomeration_det M hd P L hP hL) hdet

/-! ## The coin countermodel (McKay & Johnson)

The agent does not toss a coin. It could have tossed it, but could not
have chosen how it lands. -/

inductive Coin where
  | none | heads | tails
  deriving DecidableEq

inductive CoinAct where
  | refrain | toss

def coin : Model where
  W := Coin
  Act := CoinAct
  actual := .none
  out := fun a w => match a with
    | .refrain => w = .none
    | .toss => w = .heads ∨ w = .tails
  nonempty := fun a => match a with
    | .refrain => ⟨.none, rfl⟩
    | .toss => ⟨.heads, Or.inl rfl⟩

def notHeads : Coin → Prop := fun w => w ≠ .heads
def notTails : Coin → Prop := fun w => w ≠ .tails

theorem coin_N_notHeads : coin.N notHeads := by
  refine ⟨(by intro h; cases h), ?_⟩
  intro ⟨a, ha⟩
  cases a with
  | refrain => exact ha .none rfl (by intro h; cases h)
  | toss => exact ha .tails (Or.inr rfl) (by intro h; cases h)

theorem coin_N_notTails : coin.N notTails := by
  refine ⟨(by intro h; cases h), ?_⟩
  intro ⟨a, ha⟩
  cases a with
  | refrain => exact ha .none rfl (by intro h; cases h)
  | toss => exact ha .heads (Or.inl rfl) (by intro h; cases h)

/-- Tossing guarantees "heads or tails", so the agent has a choice about
"neither heads nor tails". -/
theorem coin_not_N_both : ¬ coin.N (fun w => notHeads w ∧ notTails w) := by
  intro h
  apply h.2
  exact ⟨.toss, fun w hw ⟨hh, ht⟩ => hw.elim hh ht⟩

/-- "If not heads, then neither" is equivalent here to "not tails". -/
theorem coin_N_implication : coin.N (fun w => notHeads w → notHeads w ∧ notTails w) := by
  refine ⟨fun _ => ⟨(by intro h; cases h), (by intro h; cases h)⟩, ?_⟩
  intro ⟨a, ha⟩
  cases a with
  | refrain => exact ha .none rfl (fun _ => ⟨(by intro h; cases h), (by intro h; cases h)⟩)
  | toss => exact ha .heads (Or.inl rfl) (fun h => absurd rfl h)

/-! ## Invalid rules -/

theorem agglomeration_fails :
    ¬ ∀ (M : Model) (p q : M.W → Prop), M.N p → M.N q → M.N (fun w => p w ∧ q w) :=
  fun h => coin_not_N_both (h coin notHeads notTails coin_N_notHeads coin_N_notTails)

theorem beta_fails :
    ¬ ∀ (M : Model) (p q : M.W → Prop), M.N p → M.N (fun w => p w → q w) → M.N q :=
  fun h => coin_not_N_both
    (h coin notHeads (fun w => notHeads w ∧ notTails w) coin_N_notHeads coin_N_implication)

/-- Two separate premises do not give the Consequence Argument in general. -/
theorem consequence_separate_fails :
    ¬ ∀ (M : Model) (P L F : M.W → Prop),
      M.N P → M.N L → M.Nec (fun w => P w ∧ L w → F w) → M.N F :=
  fun h => coin_not_N_both
    (h coin notHeads notTails (fun w => notHeads w ∧ notTails w)
      coin_N_notHeads coin_N_notTails (fun _ hw => hw))

/-! ## Fatalism: logical (truth) and theological (foreknowledge)

Pike (1965): God believed long ago that you will do A. God is infallible,
so necessarily, if God believed A then A. No one has a choice about the
past. So no one has a choice about A. The same shape gives logical
fatalism, with "it was true long ago that A" in place of God's belief. -/

/-- The fatalist argument is valid: a necessitating past fact we have no
choice about leaves us no choice about what it necessitates. -/
theorem fatalism (M : Model) (B A : M.W → Prop)
    (hinfallible : M.Nec (fun w => B w → A w)) (hpast : M.N B) : M.N A :=
  beta2 M B A hpast hinfallible

/-- The Ockhamist reply, made exact: if the past fact and the future act
necessarily go together, "no choice about the past fact" is equivalent to
the conclusion. The premise is then no more secure than what it proves. -/
theorem fatalism_circular (M : Model) (B A : M.W → Prop)
    (h : M.Nec (fun w => B w ↔ A w)) : M.N B ↔ M.N A :=
  ⟨fun hb => beta2 M B A hb (fun w => (h w).1),
   fun ha => beta2 M A B ha (fun w => (h w).2)⟩

/-- Infallibility matters: a belief that is merely true does not fix
anything. -/
theorem fallible_fails :
    ¬ ∀ (M : Model) (B A : M.W → Prop),
      (B M.actual → A M.actual) → M.N B → M.N A := by
  intro h
  have hN := h coin (fun _ => True) (fun w => w = .none) (fun _ => rfl)
    (alpha coin _ (fun _ => trivial))
  apply hN.2
  refine ⟨.toss, fun w hw hnone => ?_⟩
  subst hnone
  cases hw with
  | inl h => cases h
  | inr h => cases h

/-! ## The luck argument (Mele, van Inwagen's "Mind argument")

Source control over which option occurs: the agent can render A false and
can render ¬A false, each by some available action. An undetermined
decision with no agent causation: every available action can lead to an A
world and to a ¬A world. Then the agent can guarantee neither. The
substantive premise is that control means guaranteeing by an action;
Kane's "plural voluntary control" denies it. -/

/-- Two-way control: some action guarantees ¬A and some action guarantees A. -/
def Model.TwoWay (M : Model) (A : M.W → Prop) : Prop :=
  M.CanFalsify A ∧ M.CanFalsify (fun w => ¬ A w)

/-- Undetermined: every available action can lead either way. -/
def Model.Undetermined (M : Model) (A : M.W → Prop) : Prop :=
  ∀ a, (∃ w, M.out a w ∧ A w) ∧ (∃ w, M.out a w ∧ ¬ A w)

theorem luck (M : Model) (A : M.W → Prop) (h : M.Undetermined A) :
    ¬ M.TwoWay A := by
  intro ⟨⟨a, ha⟩, _⟩
  obtain ⟨w, hw, hA⟩ := (h a).1
  exact ha w hw hA

/-! ## Primitives: past, laws, determinism

The free-will atoms defined from primitives. A `World` adds the actual
past and the actual laws to a model. Determinism, leeway and ultimacy are
then definitions, and the Consequence Argument needs only two premises
about where actions can lead: never to a world with a different past
(KeepPast), never to a world where our laws fail (KeepLaws). -/

structure World extends Model where
  past : W → Prop
  laws : W → Prop
  past_actual : past actual
  laws_actual : laws actual

namespace World

/-- Determinism: any world with our past and our laws is our world. -/
def Det (M : World) : Prop :=
  ∀ w, M.past w → M.laws w → w = M.actual

/-- No action leads to a world with a different past. -/
def KeepPast (M : World) : Prop :=
  ∀ a w, M.out a w → M.past w

/-- No action leads to a world where our laws fail. -/
def KeepLaws (M : World) : Prop :=
  ∀ a w, M.out a w → M.laws w

/-- Leeway about A: some available action guarantees ¬A. -/
def Leeway (M : World) (A : M.W → Prop) : Prop :=
  M.CanFalsify A

/-- Ultimacy about A: A is not necessitated by a past-and-laws that no one
has a choice about. -/
def Ultimate (M : World) (A : M.W → Prop) : Prop :=
  ¬ (M.N (fun w => M.past w ∧ M.laws w) ∧
     M.Nec (fun w => M.past w ∧ M.laws w → A w))

end World

/-- The two keep premises give "no choice about past and laws" jointly,
so no agglomeration (and no rule Beta) is needed. -/
theorem keep_no_choice (M : World) (kp : M.KeepPast) (kl : M.KeepLaws) :
    M.N (fun w => M.past w ∧ M.laws w) := by
  refine ⟨⟨M.past_actual, M.laws_actual⟩, ?_⟩
  intro ⟨a, ha⟩
  obtain ⟨w, hw⟩ := M.nonempty a
  exact ha w hw ⟨kp a w hw, kl a w hw⟩

/-- Under determinism, past and laws necessitate whatever actually happens. -/
theorem det_necessitates (M : World) (hd : M.Det) (A : M.W → Prop)
    (hA : A M.actual) : M.Nec (fun w => M.past w ∧ M.laws w → A w) := by
  intro w ⟨hp, hl⟩
  rw [hd w hp hl]
  exact hA

/-- The Consequence Argument from primitives: determinism + the two keep
premises leave no leeway about anything that actually happens. -/
theorem consequence_primitive (M : World) (hd : M.Det) (kp : M.KeepPast)
    (kl : M.KeepLaws) (A : M.W → Prop) (hA : A M.actual) : ¬ M.Leeway A :=
  (consequence_valid M.toModel M.past M.laws A (keep_no_choice M kp kl)
    (det_necessitates M hd A hA)).2

/-- The same premises rule out ultimacy. -/
theorem no_ultimacy (M : World) (hd : M.Det) (kp : M.KeepPast)
    (kl : M.KeepLaws) (A : M.W → Prop) (hA : A M.actual) : ¬ M.Ultimate A :=
  fun h => h ⟨keep_no_choice M kp kl, det_necessitates M hd A hA⟩

/-- Lewis's local miracle: determinism holds, the past is kept, but the
agent can act so that a law would have been broken, and so has leeway. -/
def miracle : World where
  W := Bool
  Act := Bool
  actual := true
  out := fun a w => w = a          -- action `false` leads to the miracle world
  nonempty := fun a => ⟨a, rfl⟩
  past := fun _ => True
  laws := fun w => w = true
  past_actual := trivial
  laws_actual := rfl

theorem miracle_det : miracle.Det := fun _ _ hl => hl

theorem miracle_keeps_past : miracle.KeepPast := fun _ _ _ => trivial

theorem miracle_leeway : miracle.Leeway (fun w => w = true) :=
  ⟨false, fun w hw h => by
    have : w = false := hw
    rw [this] at h
    exact Bool.noConfusion h⟩

/-- So KeepLaws is needed: without it, determinism and leeway coexist. -/
theorem consequence_needs_keep_laws :
    ¬ ∀ (M : World) (A : M.W → Prop),
      M.Det → M.KeepPast → A M.actual → ¬ M.Leeway A :=
  fun h => h miracle (fun w => w = true) miracle_det miracle_keeps_past rfl miracle_leeway

/-- Backtracking: determinism holds and the laws are kept, but the agent can
act so that the past would have been different, and so has leeway. -/
def backtrack : World where
  W := Bool
  Act := Bool
  actual := true
  out := fun a w => w = a
  nonempty := fun a => ⟨a, rfl⟩
  past := fun w => w = true
  laws := fun _ => True
  past_actual := rfl
  laws_actual := trivial

/-- So KeepPast is needed too. -/
theorem consequence_needs_keep_past :
    ¬ ∀ (M : World) (A : M.W → Prop),
      M.Det → M.KeepLaws → A M.actual → ¬ M.Leeway A := by
  intro h
  apply h backtrack (fun w => w = true) (fun _ hp _ => hp) (fun _ _ _ => trivial) rfl
  refine ⟨false, fun w hw hA => ?_⟩
  have : w = false := hw
  rw [this] at hA
  exact Bool.noConfusion hA

/-! ## Reasons-responsiveness (Fischer & Ravizza)

Two more primitives: a sufficient reason to refrain, and the agent's actual
deliberative mechanism. The agent is reasons-responsive about A if in some
possible world with a reason to refrain and the same mechanism, A does not
happen. That world may have a different past, which actions cannot reach,
so reasons-responsiveness does not need leeway. -/

structure Agent extends World where
  reason : W → Prop  -- a sufficient reason to refrain from the act
  mech : W → Prop    -- the actual deliberative mechanism operates

def Agent.ReasonsResponsive (M : Agent) (A : M.W → Prop) : Prop :=
  ∃ w, M.reason w ∧ M.mech w ∧ ¬ A w

/-- One agent, one act, two worlds. In the actual world there is no reason
to refrain and the act happens; in the other world (different past) there
is a reason and the same mechanism, and the agent refrains. -/
def guidance : Agent where
  W := Bool
  Act := Unit
  actual := true
  out := fun _ w => w = true
  nonempty := fun _ => ⟨true, rfl⟩
  past := fun w => w = true
  laws := fun _ => True
  past_actual := rfl
  laws_actual := trivial
  reason := fun w => w = false
  mech := fun _ => True

/-- Guidance control without regulative control: determinism and both keep
premises hold, there is no leeway, yet the agent is reasons-responsive. -/
theorem guidance_without_leeway :
    ∃ (M : Agent) (A : M.W → Prop),
      M.toWorld.Det ∧ M.toWorld.KeepPast ∧ M.toWorld.KeepLaws ∧ A M.actual ∧
      ¬ M.toWorld.Leeway A ∧ M.ReasonsResponsive A := by
  refine ⟨guidance, fun w => w = true, fun _ hp _ => hp, fun _ _ hw => hw,
    fun _ _ _ => trivial, rfl, ?_, ⟨false, rfl, trivial, fun h => Bool.noConfusion h⟩⟩
  intro ⟨a, ha⟩
  exact ha true rfl rfl

/-! ## Time on primitives: hard facts and fatalism

A fact is about the past if every world with our past agrees on it. With
KeepPast (shared with the Consequence Argument), such a fact is hard: no
one has a choice about it. Fatalism (logical or theological) then needs
three things: a past fact that necessitates the act, is about the past,
and is protected by KeepPast. Ockham denies the second for past truths
and God's past beliefs: they are soft, partly about the future. -/

/-- B is about the past: every world with our past agrees on B. -/
def World.AboutPast (M : World) (B : M.W → Prop) : Prop :=
  ∀ w, M.past w → (B w ↔ B M.actual)

/-- Facts about the past, protected by KeepPast, are hard. -/
theorem about_past_hard (M : World) (B : M.W → Prop) (hB : B M.actual)
    (hab : M.AboutPast B) (kp : M.KeepPast) : M.N B := by
  refine ⟨hB, ?_⟩
  intro ⟨a, ha⟩
  obtain ⟨w, hw⟩ := M.nonempty a
  exact ha w hw ((hab w (kp a w hw)).2 hB)

/-- Fatalism from primitives. -/
theorem fatalism_primitive (M : World) (B A : M.W → Prop) (hB : B M.actual)
    (hab : M.AboutPast B) (kp : M.KeepPast)
    (hinf : M.Nec (fun w => B w → A w)) : M.N A :=
  fatalism M.toModel B A hinf (about_past_hard M B hB hab kp)

/-- A fixed future (no choice about A) leaves no leeway about A, by
definition. -/
theorem fixed_no_leeway (M : World) (A : M.W → Prop) (h : M.N A) : ¬ M.Leeway A :=
  h.2

/-- Ockham's way out: let the "past truth" be A itself (it was true that A).
The past is kept and the truth necessitates A, but the truth is not about
the past, and the agent has leeway. -/
def soft : World where
  W := Bool
  Act := Bool
  actual := true
  out := fun a w => w = a
  nonempty := fun a => ⟨a, rfl⟩
  past := fun _ => True
  laws := fun _ => True
  past_actual := trivial
  laws_actual := trivial

theorem ockham_soft :
    soft.KeepPast ∧ ¬ soft.AboutPast (fun w => w = true) ∧
    soft.Leeway (fun w => w = true) := by
  refine ⟨fun _ _ _ => trivial, fun h => ?_, ⟨false, fun w hw hA => ?_⟩⟩
  · have := (h false trivial).2 rfl
    exact Bool.noConfusion this
  · have : w = false := hw
    rw [this] at hA
    exact Bool.noConfusion hA

/-- So fatalism needs the about-the-past premise. -/
theorem fatalism_needs_about_past :
    ¬ ∀ (M : World) (B A : M.W → Prop), B M.actual → M.KeepPast →
      M.Nec (fun w => B w → A w) → M.N A := by
  intro h
  have hN := h soft (fun w => w = true) (fun w => w = true) rfl
    (fun _ _ _ => trivial) (fun _ hb => hb)
  exact fixed_no_leeway soft _ hN ockham_soft.2.2

/-! ## Hasker's argument against Molinism

Let C be "the true counterfactual of freedom, plus the situation the
creature is placed in". If C is wholly about what is prior to creation and
the past is kept, then by centering (a true counterfactual with a true
antecedent has a true consequent) no one could do otherwise. Molinists
reply that counterfactuals of freedom are soft facts: `ockham_soft`. -/

theorem hasker (M : World) (C A : M.W → Prop) (hC : C M.actual)
    (hard : M.AboutPast C) (kp : M.KeepPast)
    (centering : M.Nec (fun w => C w → A w)) : ¬ M.Leeway A :=
  fixed_no_leeway M A (fatalism_primitive M C A hC hard kp centering)
