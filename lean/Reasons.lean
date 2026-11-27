/-!
# Reasons, akrasia, bank cases, Newcomb and quantifier steps on primitives

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and one theorem per atlas axiom.

Namespaces:
- `Deviant`: behaviour, reasons, "caused by", "acts for" (DEVIANTNOSUFF).
- `Akrasia`: Davidson's P1 and P2 over free choices (NOAKRASIAPRINC).
- `Bank`: the bank cases with shared evidence, belief and truth; only
  stakes, speaker context and assessor context vary (BANKSHIFT).
- `Hierarchy`: definitions of 'woman' as properties of persons (HIERARCHYSHARED).
- `APriori`: items of our knowledge (GEOMETRYAPRIORI, PHILAPRIORI; shared Ap).
- `Newcomb`: payoffs 1,000,000 / 1,000, predictor reliability in per mille,
  evidential expected value (EVIDENTIALONEBOX).
- `Values`: scientific hypotheses (EVERYSOME).
- `Skeptic`: our justifications for "not a brain in a vat" (TWOROUTES).
- `Evidentialism`: reasons and doxastic attitudes (EVIDENCENOTRUST).
- `Instrumentalism`: agents, desires, reasons to act (NOCATEGORICAL).

Check: `lean Reasons.lean` (no output means every proof passed).
-/

/-! ## Deviant causal chains -/

namespace Deviant

structure Model where
  Beh : Type
  Reason : Type
  causedBy : Beh → Reason → Prop   -- the reason causes the behaviour
  actsFor : Beh → Reason → Prop    -- the behaviour is done for the reason

/-- A deviant chain: a reason causes the behaviour, but the agent does not
act for that reason (the nervous climber). -/
def Dv (m : Model) : Prop := ∃ b r, m.causedBy b r ∧ ¬ m.actsFor b r

/-- The causal analysis: being caused by a reason suffices for acting for it. -/
def Sx (m : Model) : Prop := ∀ b r, m.causedBy b r → m.actsFor b r

theorem DEVIANTNOSUFF (m : Model) : Dv m → ¬ Sx m :=
  fun ⟨b, r, hc, hn⟩ hs => hn (hs b r hc)

/-- A nervous climber: the reason causes the behaviour, not acted for. -/
def climber : Model where
  Beh := Unit
  Reason := Unit
  causedBy := fun _ _ => True
  actsFor := fun _ _ => False

/-- Causing always comes with acting for. -/
def causal : Model where
  Beh := Unit
  Reason := Unit
  causedBy := fun _ _ => True
  actsFor := fun _ _ => True

theorem DEVIANTNOSUFF_atoms : (∃ m : Model, Dv m) ∧ (∃ m : Model, Sx m) :=
  ⟨⟨climber, (), (), trivial, id⟩, ⟨causal, fun _ _ _ => trivial⟩⟩

end Deviant

/-! ## Akrasia: Davidson's P1 and P2 -/

namespace Akrasia

structure Model where
  Sit : Type                         -- a choice situation of an agent
  Act : Type
  free : Sit → Prop                  -- the agent is free in the situation
  does : Sit → Act → Prop            -- the agent does the act
  desireMore : Sit → Act → Act → Prop  -- wants to do a more than b
  judgeBetter : Sit → Act → Act → Prop -- judges a better than b

/-- P1: when free, we never do an act while desiring another one more. -/
def Wn (m : Model) : Prop :=
  ∀ s a b, m.free s → m.desireMore s a b → ¬ m.does s b

/-- P2: judging a better than b is desiring a more than b. -/
def Jw (m : Model) : Prop :=
  ∀ s a b, m.judgeBetter s a b ↔ m.desireMore s a b

/-- Akrasia: someone freely does b while judging some a better. -/
def Ak (m : Model) : Prop :=
  ∃ s a b, m.free s ∧ m.judgeBetter s a b ∧ m.does s b

theorem NOAKRASIAPRINC (m : Model) : Wn m ∧ Jw m → ¬ Ak m :=
  fun ⟨p1, p2⟩ ⟨s, a, b, hf, hj, hd⟩ => p1 s a b hf ((p2 s a b).1 hj) hd

/-- The weak-willed agent: freely does b, judges a better, desires nothing more. -/
def weak : Model where
  Sit := Unit
  Act := Unit
  free := fun _ => True
  does := fun _ _ => True
  desireMore := fun _ _ _ => False
  judgeBetter := fun _ _ _ => True

/-- No desires and no judgements: P1 and P2 hold trivially. -/
def flat : Model where
  Sit := Unit
  Act := Unit
  free := fun _ => True
  does := fun _ _ => True
  desireMore := fun _ _ _ => False
  judgeBetter := fun _ _ _ => False

theorem NOAKRASIAPRINC_atoms :
    (∃ m : Model, Ak m) ∧ (∃ m : Model, Jw m) ∧ (∃ m : Model, Wn m) :=
  ⟨⟨weak, (), (), (), trivial, trivial, trivial⟩,
   ⟨flat, fun _ _ _ => Iff.rfl⟩,
   ⟨flat, fun _ _ _ _ h => h.elim⟩⟩

end Akrasia

/-! ## The bank cases

The two cases share one subject situation (evidence, belief, truth); only
the stakes and the contexts of speaker and assessor differ. `holds c a e b t s`
is the truth value of "S knows p", uttered in speaker context c and
assessed in context a, about a subject with evidence e, belief b, truth t
and stakes s. Content is modelled by truth conditions per speaker context. -/

namespace Bank

structure Model where
  Ev : Type
  Stakes : Type
  Ctx : Type
  ev : Ev                 -- shared evidence
  belief : Prop           -- shared: the speaker believes the bank is open
  truth : Prop            -- shared: the bank is open
  lowStakes : Stakes
  highStakes : Stakes
  lowSpeaker : Ctx
  highSpeaker : Ctx
  lowAssessor : Ctx
  highAssessor : Ctx
  holds : Ctx → Ctx → Ev → Prop → Prop → Stakes → Prop

/-- Low stakes: "I know the bank will be open" is true. -/
def Bl (m : Model) : Prop :=
  m.holds m.lowSpeaker m.lowAssessor m.ev m.belief m.truth m.lowStakes

/-- High stakes: "I do not know the bank will be open" is true. -/
def Bh (m : Model) : Prop :=
  ¬ m.holds m.highSpeaker m.highAssessor m.ev m.belief m.truth m.highStakes

/-- Purism: stakes make no difference to whether one knows. -/
def Ns (m : Model) : Prop :=
  ∀ c a e b t s s', m.holds c a e b t s ↔ m.holds c a e b t s'

/-- Contextualism: some change of speaker context changes the truth conditions. -/
def Cx (m : Model) : Prop :=
  ∃ c c' a e b t s, ¬ (m.holds c a e b t s ↔ m.holds c' a e b t s)

/-- Relativism: some change of assessor context changes the truth value. -/
def Rx (m : Model) : Prop :=
  ∃ c a a' e b t s, ¬ (m.holds c a e b t s ↔ m.holds c a' e b t s)

theorem BANKSHIFT (m : Model) : Ns m ∧ ¬ Cx m ∧ ¬ Rx m → ¬ (Bl m ∧ Bh m) := by
  intro ⟨hn, hc, hr⟩ ⟨hl, hh⟩
  have spk : ∀ c c' a e b t s, m.holds c a e b t s ↔ m.holds c' a e b t s :=
    fun c c' a e b t s => Classical.byContradiction fun h => hc ⟨c, c', a, e, b, t, s, h⟩
  have asr : ∀ c a a' e b t s, m.holds c a e b t s ↔ m.holds c a' e b t s :=
    fun c a a' e b t s => Classical.byContradiction fun h => hr ⟨c, a, a', e, b, t, s, h⟩
  apply hh
  have h1 := (spk _ m.highSpeaker _ _ _ _ _).1 hl
  have h2 := (asr _ _ m.highAssessor _ _ _ _).1 h1
  exact (hn _ _ _ _ _ _ m.highStakes).1 h2

/-- "Knows" is true just when speaker and assessor contexts are both low
(false); stakes make no difference. -/
def shifty : Model where
  Ev := Unit
  Stakes := Unit
  Ctx := Bool
  ev := ()
  belief := True
  truth := True
  lowStakes := ()
  highStakes := ()
  lowSpeaker := false
  highSpeaker := true
  lowAssessor := false
  highAssessor := true
  holds := fun c a _ _ _ _ => c = false ∧ a = false

theorem BANKSHIFT_atoms :
    (∃ m : Model, Bh m) ∧ (∃ m : Model, Bl m) ∧ (∃ m : Model, Cx m) ∧
    (∃ m : Model, Ns m) ∧ (∃ m : Model, Rx m) :=
  ⟨⟨shifty, fun h => Bool.noConfusion h.1⟩,
   ⟨shifty, rfl, rfl⟩,
   ⟨shifty, false, true, false, (), True, True, (),
     fun h => Bool.noConfusion (h.1 ⟨rfl, rfl⟩).1⟩,
   ⟨shifty, fun _ _ _ _ _ _ _ => Iff.rfl⟩,
   ⟨shifty, false, false, true, (), True, True, (),
     fun h => Bool.noConfusion (h.1 ⟨rfl, rfl⟩).2⟩⟩

end Bank

/-! ## The hierarchy analysis of 'woman' -/

namespace Hierarchy

structure Model where
  Person : Type
  Position : Type
  occupies : Person → Position → Prop
  subordFemale : Position  -- subordinated because of observed or imagined female bodily features
  best : Person → Prop     -- the property the best definition of 'woman' names

/-- The hierarchy analysis: to be a woman is to occupy the subordinated position. -/
def hierarchy (m : Model) : m.Person → Prop := fun p => m.occupies p m.subordFemale

/-- The best definition of 'woman' is the hierarchy analysis. -/
def Hg (m : Model) : Prop := m.best = hierarchy m

/-- One social position that all women (by the best definition) share and
that makes them women. -/
def Ws (m : Model) : Prop := ∃ pos, ∀ p, m.best p ↔ m.occupies p pos

theorem HIERARCHYSHARED (m : Model) : Hg m → Ws m := by
  intro h
  refine ⟨m.subordFemale, fun p => ?_⟩
  rw [h]
  rfl

/-- One person in the subordinated position, named by the best definition. -/
def single : Model where
  Person := Unit
  Position := Unit
  occupies := fun _ _ => True
  subordFemale := ()
  best := fun _ => True

theorem HIERARCHYSHARED_atoms : (∃ m : Model, Hg m) ∧ (∃ m : Model, Ws m) :=
  ⟨⟨single, rfl⟩, ⟨single, (), fun _ => Iff.rfl⟩⟩

end Hierarchy

/-! ## A priori knowledge (shared atom Ap) -/

namespace APriori

structure Model where
  K : Type                 -- items of our knowledge
  apriori : K → Prop
  geometry : K → Prop      -- about the geometry of space
  philosophical : K → Prop

def Ap (m : Model) : Prop := ∃ k, m.apriori k
def Gw (m : Model) : Prop := ∃ k, m.geometry k ∧ m.apriori k
def Py (m : Model) : Prop := ∃ k, m.philosophical k ∧ m.apriori k

theorem GEOMETRYAPRIORI (m : Model) : Gw m → Ap m :=
  fun ⟨k, _, h⟩ => ⟨k, h⟩

/-- One item, a priori, about geometry and philosophical. -/
def one : Model where
  K := Unit
  apriori := fun _ => True
  geometry := fun _ => True
  philosophical := fun _ => True

theorem GEOMETRYAPRIORI_atoms : (∃ m : Model, Ap m) ∧ (∃ m : Model, Gw m) :=
  ⟨⟨one, (), trivial⟩, ⟨one, (), trivial, trivial⟩⟩

theorem PHILAPRIORI (m : Model) : Py m → Ap m :=
  fun ⟨k, _, h⟩ => ⟨k, h⟩

theorem PHILAPRIORI_atoms : (∃ m : Model, Ap m) ∧ (∃ m : Model, Py m) :=
  ⟨⟨one, (), trivial⟩, ⟨one, (), trivial, trivial⟩⟩

end APriori

/-! ## Newcomb: evidential expected value

Payoffs in dollars. Probabilities are in per mille (out of 1000), so
expected values are 1000 times the dollar value. -/

namespace Newcomb

inductive Opt where
  | one | two
  deriving DecidableEq

inductive State where
  | predOne | predTwo

def payoff : Opt → State → Nat
  | .one, .predOne => 1000000
  | .one, .predTwo => 0
  | .two, .predOne => 1001000
  | .two, .predTwo => 1000

structure Model where
  rel : Nat                      -- predictor reliability, per mille
  rel_le : rel ≤ 1000            -- a probability
  cr : Opt → State → Nat         -- chooser's credence in a state given an option, per mille
  rational : Opt → Prop          -- the option is the rational choice

/-- Evidential expected value: states weighted by their probability given the option. -/
def ev (m : Model) (o : Opt) : Nat :=
  m.cr o .predOne * payoff o .predOne + m.cr o .predTwo * payoff o .predTwo

/-- Evidential theory: the rational choice is the option with the most expected value. -/
def Ew (m : Model) : Prop :=
  ∀ o, m.rational o ↔ ∀ o', o' ≠ o → ev m o' < ev m o

/-- The predictor is highly reliable (at least 90%), and the chooser's
credences match that reliability. -/
def Rj (m : Model) : Prop :=
  900 ≤ m.rel ∧
  m.cr .one .predOne = m.rel ∧ m.cr .one .predTwo = 1000 - m.rel ∧
  m.cr .two .predTwo = m.rel ∧ m.cr .two .predOne = 1000 - m.rel

def Oj (m : Model) : Prop := m.rational .one

theorem EVIDENTIALONEBOX (m : Model) : Ew m ∧ Rj m → Oj m := by
  intro ⟨hw, hr, h1, h2, h3, h4⟩
  apply (hw Opt.one).2
  intro o' ho
  cases o' with
  | one => exact absurd rfl ho
  | two =>
    simp only [ev, payoff, h1, h2, h3, h4]
    have := m.rel_le
    omega

/-- A perfect predictor; one-boxing is the rational choice. -/
def perfect : Model where
  rel := 1000
  rel_le := Nat.le_refl 1000
  cr := fun
    | .one, .predOne => 1000
    | .one, .predTwo => 0
    | .two, .predOne => 0
    | .two, .predTwo => 1000
  rational := fun o => o = .one

theorem EVIDENTIALONEBOX_atoms :
    (∃ m : Model, Ew m) ∧ (∃ m : Model, Oj m) ∧ (∃ m : Model, Rj m) := by
  have hlt : ev perfect .two < ev perfect .one := by decide
  refine ⟨⟨perfect, fun o => ?_⟩, ⟨perfect, rfl⟩,
    ⟨perfect, by decide, rfl, rfl, rfl, rfl⟩⟩
  cases o with
  | one =>
    refine ⟨fun _ o' ho => ?_, fun _ => rfl⟩
    cases o' with
    | one => exact absurd rfl ho
    | two => exact hlt
  | two =>
    exact ⟨fun h => Opt.noConfusion h,
      fun h => absurd (h .one (fun e => Opt.noConfusion e)) (Nat.lt_asymm hlt)⟩

end Newcomb

/-! ## Every and some -/

namespace Values

structure Model where
  Hyp : Type                  -- scientific hypotheses
  some : Hyp                  -- there is at least one
  affects : Hyp → Prop        -- non-epistemic values properly affect its acceptance

def Lv (m : Model) : Prop := ∀ h, m.affects h
def Vl (m : Model) : Prop := ∃ h, m.affects h

theorem EVERYSOME (m : Model) : Lv m → Vl m :=
  fun h => ⟨m.some, h m.some⟩

/-- One hypothesis, affected by non-epistemic values. -/
def laden : Model where
  Hyp := Unit
  some := ()
  affects := fun _ => True

theorem EVERYSOME_atoms : (∃ m : Model, Lv m) ∧ (∃ m : Model, Vl m) :=
  ⟨⟨laden, fun _ => trivial⟩, ⟨laden, (), trivial⟩⟩

end Values

/-! ## Justification that we are not brains in vats -/

namespace Skeptic

structure Model where
  Just : Type                 -- our justifications for "I am not a brain in a vat"
  restsOnPerc : Just → Prop   -- rests on perceptual beliefs about ordinary objects
  percJustified : Prop        -- those perceptual beliefs are justified
  basis : ∀ j, restsOnPerc j → percJustified

def Jn (m : Model) : Prop := Nonempty m.Just
def Xk (m : Model) : Prop := ∃ j, m.restsOnPerc j ∧ m.percJustified
def Xj (m : Model) : Prop := ∃ j, ¬ m.restsOnPerc j

theorem TWOROUTES (m : Model) : Jn m → Xk m ∨ Xj m := by
  intro ⟨j⟩
  cases Classical.em (m.restsOnPerc j) with
  | inl h => exact Or.inl ⟨j, h, m.basis j h⟩
  | inr h => exact Or.inr ⟨j, h⟩

/-- One justification, not resting on perception. -/
def apart : Model where
  Just := Unit
  restsOnPerc := fun _ => False
  percJustified := False
  basis := fun _ h => h

/-- One justification, resting on justified perception. -/
def perceptual : Model where
  Just := Unit
  restsOnPerc := fun _ => True
  percJustified := True
  basis := fun _ h => h

theorem TWOROUTES_atoms :
    (∃ m : Model, Jn m) ∧ (∃ m : Model, Xj m) ∧ (∃ m : Model, Xk m) :=
  ⟨⟨apart, ⟨()⟩⟩, ⟨apart, (), id⟩, ⟨perceptual, (), trivial, trivial⟩⟩

end Skeptic

/-! ## Evidentialism and trust -/

namespace Evidentialism

structure Model where
  Reason : Type
  Att : Type                           -- attitudes
  practical : Reason → Prop
  belief : Att → Prop                  -- the attitude is a belief
  makesRational : Reason → Att → Prop  -- in any way, epistemic or practical
  trustNotBiv : Att                    -- trusting, without evidence, that we are not BIVs
  trust_belief : belief trustNotBiv

def Ee (m : Model) : Prop :=
  ∀ r a, m.belief a → m.practical r → ¬ m.makesRational r a

def Xt (m : Model) : Prop :=
  ∃ r, m.practical r ∧ m.makesRational r m.trustNotBiv

theorem EVIDENCENOTRUST (m : Model) : Ee m → ¬ Xt m :=
  fun h ⟨r, hp, hm⟩ => h r m.trustNotBiv m.trust_belief hp hm

end Evidentialism

/-! ## Instrumentalism and categorical reasons -/

namespace Instrumentalism

structure Model where
  Agent : Type
  Desire : Type
  Act : Type
  Reason : Type
  hasReason : Agent → Reason → Prop
  act : Reason → Act              -- what the reason is a reason to do
  desires : Agent → Desire → Prop
  serves : Act → Desire → Prop
  moral : Act                     -- being moral

/-- Every reason to act depends on a desire of the agent that the act serves. -/
def Hm (m : Model) : Prop :=
  ∀ a r, m.hasReason a r → ∃ d, m.desires a d ∧ m.serves (m.act r) d

def Am (m : Model) : Prop := ∃ a, ∀ d, m.desires a d → ¬ m.serves m.moral d

def Kv (m : Model) : Prop := ∀ a, ∃ r, m.hasReason a r ∧ m.act r = m.moral

theorem NOCATEGORICAL (m : Model) : Hm m ∧ Am m → ¬ Kv m := by
  intro ⟨hm, a, ha⟩ hk
  obtain ⟨r, hr, hmor⟩ := hk a
  obtain ⟨d, hd, hs⟩ := hm a r hr
  rw [hmor] at hs
  exact ha d hd hs

/-- One agent with no desires and no reasons. -/
def empty : Model where
  Agent := Unit
  Desire := Unit
  Act := Unit
  Reason := Unit
  hasReason := fun _ _ => False
  act := fun _ => ()
  desires := fun _ _ => False
  serves := fun _ _ => False
  moral := ()

/-- One agent with a reason to be moral, served by its desire. -/
def moralist : Model where
  Agent := Unit
  Desire := Unit
  Act := Unit
  Reason := Unit
  hasReason := fun _ _ => True
  act := fun _ => ()
  desires := fun _ _ => True
  serves := fun _ _ => True
  moral := ()

theorem NOCATEGORICAL_atoms :
    (∃ m : Model, Am m) ∧ (∃ m : Model, Hm m) ∧ (∃ m : Model, Kv m) :=
  ⟨⟨empty, (), fun _ h => h.elim⟩, ⟨empty, fun _ _ h => h.elim⟩,
   ⟨moralist, fun _ => ⟨(), trivial, rfl⟩⟩⟩

end Instrumentalism
