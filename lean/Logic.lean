/-!
# Logic, truth and paradox: atlas axioms, machine-checked

Formula-checked file (see `leancheck.py`). Each namespace has a `Model`
of primitives, one `def` per atlas atom, and one theorem per axiom id.

Namespaces:
- `Truth`: a language with a truth value bearer per sentence. Truth `Tr`
  and falsity `Fa` are independent (bilateral, FDE-style), so gaps and
  gluts are both possible and classical logic is not built in. Results:
  the liar, the strengthened liar (Tarski: no self-referential language
  says "is not true"), the liar glut under excluded middle, explosion,
  the sorites cutoff (a true instance, Cl, and the existential, Sh),
  bivalence for future contingents.
- `Math`: literal truth as correspondence (a statement is literally true
  iff something it is about is as it says). Formalism, logicism, factivity.
- `Revision`, `Fitch`, `Coarse`, `ActTypes`, `Dilemma`: one axiom each.

Check: `lean Logic.lean` (no output means every proof passed).
-/

namespace Truth

/-- A language: sentences, meaningfulness, truth and falsity, the
connectives, a truth predicate, a self-reference device, a consequence
relation and two families of sentences (future contingents, the sorites
series "a pile of k grains is a heap").

Self-reference: if the language can talk about its own sentences
(`selfRef`), then for each operator it expresses (`Expressible`) `diag f`
is a sentence that says f of itself. The liar operator "s is not true",
built from negation and the truth predicate, is expressible. Self-reference
for every function on sentences would force a one-sentence language (each
function would need a fixed point), so it is limited to expressible ones.
A language without self-reference (Tarski's object language) has no liar. -/
structure Model where
  Sent : Type
  Meaningful : Sent → Prop
  Tr : Sent → Prop             -- the sentence is true
  Fa : Sent → Prop             -- the sentence is false (not built to exclude Tr)
  neg : Sent → Sent
  conj : Sent → Sent → Sent
  disj : Sent → Sent → Sent
  trueOf : Sent → Sent         -- "s is true"
  bot : Sent                   -- the absurd sentence
  Expressible : (Sent → Sent) → Prop  -- the language has a predicate for f
  selfRef : Prop               -- the language can form sentences about themselves
  diag : (Sent → Sent) → Sent  -- the sentence that says f of itself
  Valid : Sent → Prop          -- a law of logic
  Entails : Sent → Sent → Prop -- logical consequence
  FutCont : Sent → Prop        -- a statement about a future contingent
  heap : Nat → Sent            -- "a pile of k grains is a heap"
  someCutoff : Sent            -- "for some k, k grains are no heap and k + 1 grains are"
  -- meaning postulates: standard clauses for the primitives
  tr_neg : ∀ s, Tr (neg s) ↔ Fa s
  fa_neg : ∀ s, Fa (neg s) ↔ Tr s
  tr_conj : ∀ a b, Tr (conj a b) ↔ Tr a ∧ Tr b
  tr_disj : ∀ a b, Tr (disj a b) ↔ Tr a ∨ Tr b
  tr_bot : ¬ Tr bot
  diag_eq : selfRef → ∀ f, Expressible f → diag f = f (diag f)
  expr_liar : Expressible (fun s => neg (trueOf s))
  valid_sound : ∀ s, Valid s → Tr s
  entails_sound : ∀ a b, Entails a b → Tr a → Tr b
  heap_zero : ¬ Tr (heap 0)
  heap_meaningful : ∀ k, Meaningful (heap k)
  -- a true instance makes the existential true (the converse can fail: on
  -- supervaluations "some k is the cutoff" is true while no instance is)
  cutoff_intro : ∀ k, Fa (heap k) → Tr (heap (k + 1)) → Tr someCutoff

/-- Classical bivalence for one sentence: exactly one of true, false. -/
def Bivalent (m : Model) (s : m.Sent) : Prop :=
  (m.Tr s ∨ m.Fa s) ∧ ¬ (m.Tr s ∧ m.Fa s)

/-- The liar: the sentence that says of itself that it is not true. -/
def liar (m : Model) : m.Sent :=
  m.diag (fun s => m.neg (m.trueOf s))

/-- Gb: every meaningful statement is true or false (exactly one). -/
def Gb (m : Model) : Prop :=
  ∀ s, m.Meaningful s → Bivalent m s

/-- Bi: statements about future contingents are true or false. -/
def Bi (m : Model) : Prop :=
  ∀ s, m.Meaningful s → m.FutCont s → Bivalent m s

/-- Lm: the liar sentence is meaningful: the language has self-reference
(so the liar exists) and the liar is meaningful. -/
def Lm (m : Model) : Prop :=
  m.selfRef ∧ m.Meaningful (liar m)

/-- Ts: "s is true" and s can replace each other (truth and falsity). -/
def Ts (m : Model) : Prop :=
  ∀ s, (m.Tr (m.trueOf s) ↔ m.Tr s) ∧ (m.Fa (m.trueOf s) ↔ m.Fa s)

/-- Rv: the language expresses "s is not true": a predicate true of s
exactly when s is not true (gappy s included). -/
def Rv (m : Model) : Prop :=
  ∃ notTrue : m.Sent → m.Sent, m.Expressible notTrue ∧ ∀ s, m.Tr (notTrue s) ↔ ¬ m.Tr s

/-- El: 'S or not S' is a law of logic for every statement S. -/
def El (m : Model) : Prop :=
  ∀ s, m.Meaningful s → m.Valid (m.disj s (m.neg s))

/-- Ec: from a contradiction, every statement follows. -/
def Ec (m : Model) : Prop :=
  ∀ a b, m.Entails (m.conj a (m.neg a)) b

/-- Xc: some contradiction is true. -/
def Xc (m : Model) : Prop :=
  ∃ s, m.Tr (m.conj s (m.neg s))

/-- Hp: some pile in the sorites series is a heap. -/
def Hp (m : Model) : Prop :=
  ∃ k, m.Tr (m.heap k)

/-- Cl: a true cutoff instance: for some k, "k grains are a heap" is false
and "k + 1 grains are a heap" is true. -/
def Cl (m : Model) : Prop :=
  ∃ k, m.Fa (m.heap k) ∧ m.Tr (m.heap (k + 1))

/-- Sh: 'heap' has a sharp cutoff: the existential sentence "for some k, k
grains are no heap and k + 1 grains are" is true (the negation of the
tolerance premise). It may be true with no true instance (Cl). -/
def Sh (m : Model) : Prop :=
  m.Tr m.someCutoff

/-- INSTANCECUTOFF: a true cutoff instance makes "there is a cutoff" true. -/
theorem INSTANCECUTOFF (m : Model) : Cl m → Sh m :=
  fun ⟨k, hf, ht⟩ => m.cutoff_intro k hf ht

theorem GENBIVFUT (m : Model) : Gb m → Bi m :=
  fun h s hm _ => h s hm

/-- With transparency, the liar is true iff it is false. -/
theorem liar_iff (m : Model) (hsr : m.selfRef) (hts : Ts m) :
    m.Tr (liar m) ↔ m.Fa (liar m) := by
  have h : liar m = m.neg (m.trueOf (liar m)) := m.diag_eq hsr _ m.expr_liar
  have e : m.Tr (liar m) ↔ m.Tr (m.neg (m.trueOf (liar m))) := iff_of_eq (congrArg m.Tr h)
  exact e.trans ((m.tr_neg _).trans (hts _).2)

theorem LIAR (m : Model) : ¬ (Gb m ∧ Lm m ∧ Ts m) := by
  intro ⟨hgb, hlm, hts⟩
  have ⟨hor, hnot⟩ := hgb _ hlm.2
  have e := liar_iff m hlm.1 hts
  cases hor with
  | inl t => exact hnot ⟨t, e.1 t⟩
  | inr f => exact hnot ⟨e.2 f, f⟩

/-- Tarski: a language with self-reference cannot express "is not true".
The strengthened liar `diag notTrue` would be true iff it is not true. -/
theorem no_Rv (m : Model) (hsr : m.selfRef) : ¬ Rv m := by
  intro ⟨nt, hex, hnt⟩
  have h : m.diag nt = nt (m.diag nt) := m.diag_eq hsr nt hex
  have e : m.Tr (m.diag nt) ↔ ¬ m.Tr (m.diag nt) :=
    (iff_of_eq (congrArg m.Tr h)).trans (hnt _)
  have hn : ¬ m.Tr (m.diag nt) := fun t => e.1 t t
  exact hn (e.2 hn)

theorem REVENGE (m : Model) : ¬ (¬ Gb m ∧ Lm m ∧ Ts m ∧ Rv m) :=
  fun ⟨_, hlm, _, hrv⟩ => no_Rv m hlm.1 hrv

theorem LIARCONTRADICTION (m : Model) : Lm m ∧ Ts m ∧ El m → Xc m := by
  intro ⟨hlm, hts, hel⟩
  have e := liar_iff m hlm.1 hts
  have hor := (m.tr_disj _ _).1 (m.valid_sound _ (hel _ hlm.2))
  have both : m.Tr (liar m) ∧ m.Fa (liar m) := by
    cases hor with
    | inl t => exact ⟨t, e.1 t⟩
    | inr n => have f := (m.tr_neg _).1 n; exact ⟨e.2 f, f⟩
  exact ⟨liar m, (m.tr_conj _ _).2 ⟨both.1, (m.tr_neg _).2 both.2⟩⟩

theorem NOTRIVIALITY (m : Model) : Ec m → ¬ Xc m :=
  fun hec ⟨s, hs⟩ => m.tr_bot (m.entails_sound _ _ (hec s m.bot) hs)

/-- Walking down the series from a heap: excluded middle at each step
finds the last non-heap. -/
theorem cutoff (m : Model) (hel : El m) :
    ∀ K, m.Tr (m.heap K) → Cl m
  | 0, h => absurd h m.heap_zero
  | K + 1, h => by
    have hor := (m.tr_disj _ _).1 (m.valid_sound _ (hel _ (m.heap_meaningful K)))
    cases hor with
    | inl t => exact cutoff m hel K t
    | inr n => exact ⟨K, (m.tr_neg _).1 n, h⟩

theorem SORITESLEM (m : Model) : El m ∧ Hp m → Sh m :=
  fun ⟨hel, K, h⟩ => INSTANCECUTOFF m (cutoff m hel K h)

/-- A one-sentence language with nothing true satisfies the postulates. -/
def trivialModel : Model where
  Sent := Unit
  Meaningful := fun _ => True
  Tr := fun _ => False
  Fa := fun _ => False
  neg := fun _ => ()
  conj := fun _ _ => ()
  disj := fun _ _ => ()
  trueOf := fun _ => ()
  bot := ()
  diag := fun _ => ()
  Valid := fun _ => False
  Entails := fun _ _ => False
  FutCont := fun _ => True
  heap := fun _ => ()
  someCutoff := ()
  Expressible := fun _ => True
  selfRef := True
  tr_neg := fun _ => Iff.rfl
  fa_neg := fun _ => Iff.rfl
  tr_conj := fun _ _ => ⟨False.elim, fun h => h.1⟩
  tr_disj := fun _ _ => ⟨False.elim, fun h => h.elim id id⟩
  tr_bot := id
  diag_eq := fun _ _ _ => rfl
  expr_liar := trivial
  valid_sound := fun _ => id
  entails_sound := fun _ _ h => h.elim
  heap_zero := id
  heap_meaningful := fun _ => trivial
  cutoff_intro := fun _ h _ => h.elim

/-- A four-valued (FDE) language: a sentence is a pair (told true, told
false). Negation swaps the pair; the truth predicate is transparent. The
liar is the glut (true, true); a sentence with neither value is
meaningless. Excluded middle holds, the liar is a true contradiction,
and the sorites series has a cutoff at 0. -/
def fde : Model where
  Sent := Bool × Bool
  Meaningful := fun s => (s.1 || s.2) = true
  Tr := fun s => s.1 = true
  Fa := fun s => s.2 = true
  neg := fun s => (s.2, s.1)
  conj := fun a b => (a.1 && b.1, a.2 || b.2)
  disj := fun a b => (a.1 || b.1, a.2 && b.2)
  trueOf := id
  bot := (false, true)
  Expressible := fun f => f (true, true) = (true, true)
  selfRef := True
  diag := fun _ => (true, true)
  Valid := fun s => s.1 = true
  Entails := fun a b => a.1 = true → b.1 = true
  FutCont := fun _ => True
  heap := fun k => (k != 0, k == 0)
  someCutoff := (true, false)
  tr_neg := fun _ => Iff.rfl
  fa_neg := fun _ => Iff.rfl
  tr_conj := fun a b => by cases a.1 <;> cases b.1 <;> simp
  tr_disj := fun a b => by cases a.1 <;> cases b.1 <;> simp
  tr_bot := Bool.false_ne_true
  diag_eq := fun _ _ h => h.symm
  expr_liar := rfl
  valid_sound := fun _ => id
  entails_sound := fun _ _ => id
  heap_zero := Bool.false_ne_true
  heap_meaningful := fun k => by cases k <;> rfl
  cutoff_intro := fun _ _ _ => rfl

/-- A classical two-valued language without self-reference (Tarski's
object language): every sentence is bivalent, truth is transparent,
explosion holds, and "is not true" (negation) is expressible. -/
def classical : Model where
  Sent := Bool
  Meaningful := fun _ => True
  Tr := fun s => s = true
  Fa := fun s => s = false
  neg := not
  conj := and
  disj := or
  trueOf := id
  bot := false
  Expressible := fun _ => True
  selfRef := False
  diag := fun _ => false
  Valid := fun s => s = true
  Entails := fun a b => a = true → b = true
  FutCont := fun _ => True
  heap := fun k => k != 0
  someCutoff := true
  tr_neg := fun s => by cases s <;> simp
  fa_neg := fun s => by cases s <;> simp
  tr_conj := fun a b => by cases a <;> cases b <;> simp
  tr_disj := fun a b => by cases a <;> cases b <;> simp
  tr_bot := Bool.false_ne_true
  diag_eq := False.elim
  expr_liar := trivial
  valid_sound := fun _ => id
  entails_sound := fun _ _ => id
  heap_zero := Bool.false_ne_true
  heap_meaningful := fun _ => trivial
  cutoff_intro := fun _ _ _ => rfl

theorem fde_El : El fde := fun _ h => h
theorem fde_Lm : Lm fde := ⟨trivial, rfl⟩
theorem fde_Ts : Ts fde := fun _ => ⟨Iff.rfl, Iff.rfl⟩
theorem fde_Xc : Xc fde := ⟨(true, true), rfl⟩
theorem fde_Hp : Hp fde := ⟨1, rfl⟩
theorem fde_Sh : Sh fde := rfl
theorem fde_Cl : Cl fde := ⟨0, rfl, rfl⟩
theorem classical_Gb : Gb classical := fun s _ => by cases s <;> simp [Bivalent, classical]
theorem classical_Bi : Bi classical := fun s h _ => classical_Gb s h
theorem classical_Ec : Ec classical := fun a _ h => by cases a <;> simp [classical] at h
theorem classical_Ts : Ts classical := fun _ => ⟨Iff.rfl, Iff.rfl⟩
theorem classical_Rv : Rv classical := ⟨not, trivial, fun s => by cases s <;> simp [classical]⟩

/-- The four-valued model is not degenerate: it has two distinct sentences. -/
theorem fde_nontrivial : (true, false) ≠ ((false, true) : fde.Sent) := by decide

theorem GENBIVFUT_atoms : (∃ m : Model, Bi m) ∧ (∃ m : Model, Gb m) :=
  ⟨⟨_, classical_Bi⟩, ⟨_, classical_Gb⟩⟩

theorem LIAR_atoms : (∃ m : Model, Gb m) ∧ (∃ m : Model, Lm m) ∧ (∃ m : Model, Ts m) :=
  ⟨⟨_, classical_Gb⟩, ⟨_, fde_Lm⟩, ⟨_, fde_Ts⟩⟩

/-- Rv needs a language without self-reference (Tarski's hierarchy); the
liar needs one with it. They are each satisfiable, not jointly. -/
theorem REVENGE_atoms : (∃ m : Model, Gb m) ∧ (∃ m : Model, Lm m) ∧ (∃ m : Model, Rv m) ∧
    (∃ m : Model, Ts m) :=
  ⟨⟨_, classical_Gb⟩, ⟨_, fde_Lm⟩, ⟨_, classical_Rv⟩, ⟨_, classical_Ts⟩⟩

theorem LIARCONTRADICTION_atoms : (∃ m : Model, El m) ∧ (∃ m : Model, Lm m) ∧
    (∃ m : Model, Ts m) ∧ (∃ m : Model, Xc m) :=
  ⟨⟨_, fde_El⟩, ⟨_, fde_Lm⟩, ⟨_, fde_Ts⟩, ⟨_, fde_Xc⟩⟩

theorem NOTRIVIALITY_atoms : (∃ m : Model, Ec m) ∧ (∃ m : Model, Xc m) :=
  ⟨⟨_, classical_Ec⟩, ⟨_, fde_Xc⟩⟩

theorem INSTANCECUTOFF_atoms : (∃ m : Model, Cl m) ∧ (∃ m : Model, Sh m) :=
  ⟨⟨_, fde_Cl⟩, ⟨_, fde_Sh⟩⟩

theorem SORITESLEM_atoms : (∃ m : Model, El m) ∧ (∃ m : Model, Hp m) ∧ (∃ m : Model, Sh m) :=
  ⟨⟨_, fde_El⟩, ⟨_, fde_Hp⟩, ⟨_, fde_Sh⟩⟩

end Truth

namespace Math

/-- Mathematical statements, the objects they may be about, and what each
statement says of what it is about. -/
structure Model where
  Stmt : Type
  Obj : Type
  about : Stmt → Obj → Prop     -- s is about o
  says : Stmt → Obj → Prop      -- o is as s says
  game : Prop                   -- mathematics is played with symbols by rules
  Arith : Stmt → Prop           -- a theorem of arithmetic
  FromLogic : Stmt → Prop       -- follows from laws of logic and definitions
  Knows : Stmt → Prop           -- we know s
  twoPlusTwo : Stmt             -- "2 + 2 = 4"
  -- meaning postulates
  twoPlusTwo_arith : Arith twoPlusTwo
  fromLogic_true : ∀ s, FromLogic s → ∃ o, about s o ∧ says s o
  factive : ∀ s, Knows s → ∃ o, about s o ∧ says s o

/-- Literal (face-value) truth: something s is about is as s says. -/
def LitTrue (m : Model) (s : m.Stmt) : Prop :=
  ∃ o, m.about s o ∧ m.says s o

/-- Tm: mathematical statements are literally true (some are). -/
def Tm (m : Model) : Prop :=
  ∃ s, LitTrue m s

/-- Fg: mathematics is a symbol game and its statements are about nothing. -/
def Fg (m : Model) : Prop :=
  m.game ∧ ∀ s o, ¬ m.about s o

/-- La: every theorem of arithmetic follows from logic and definitions. -/
def La (m : Model) : Prop :=
  ∀ s, m.Arith s → m.FromLogic s

/-- Km: we know some mathematical statement. -/
def Km (m : Model) : Prop :=
  ∃ s, m.Knows s

theorem FORMALISMNOTRUTH (m : Model) : Fg m → ¬ Tm m :=
  fun ⟨_, hno⟩ ⟨s, o, ha, _⟩ => hno s o ha

theorem LOGICNOTGAME (m : Model) : ¬ (La m ∧ Fg m) := by
  intro ⟨hla, _, hno⟩
  have ⟨o, ha, _⟩ := m.fromLogic_true _ (hla _ m.twoPlusTwo_arith)
  exact hno _ o ha

theorem FACTIVE (m : Model) : Km m → Tm m :=
  fun ⟨s, hk⟩ => ⟨s, m.factive s hk⟩

/-- A formalist model: a symbol game about nothing, with nothing known. -/
def formal : Model where
  Stmt := Unit
  Obj := Unit
  about := fun _ _ => False
  says := fun _ _ => False
  game := True
  Arith := fun _ => True
  FromLogic := fun _ => False
  Knows := fun _ => False
  twoPlusTwo := ()
  twoPlusTwo_arith := trivial
  fromLogic_true := fun _ h => h.elim
  factive := fun _ h => h.elim

/-- A platonist model: "2 + 2 = 4" is about a number that is as it says, and known. -/
def literal : Model where
  Stmt := Unit
  Obj := Unit
  about := fun _ _ => True
  says := fun _ _ => True
  game := False
  Arith := fun _ => True
  FromLogic := fun _ => True
  Knows := fun _ => True
  twoPlusTwo := ()
  twoPlusTwo_arith := trivial
  fromLogic_true := fun _ _ => ⟨(), trivial, trivial⟩
  factive := fun _ _ => ⟨(), trivial, trivial⟩

theorem FORMALISMNOTRUTH_atoms : (∃ m : Model, Fg m) ∧ (∃ m : Model, Tm m) :=
  ⟨⟨formal, trivial, fun _ _ h => h⟩, ⟨literal, (), (), trivial, trivial⟩⟩

theorem FACTIVE_atoms : (∃ m : Model, Km m) ∧ (∃ m : Model, Tm m) :=
  ⟨⟨literal, (), trivial⟩, ⟨literal, (), (), trivial, trivial⟩⟩

end Math

namespace Revision

/-- Statements, which of them are laws of logic, and experiences that could
make it rational to give a statement up. -/
structure Model where
  Stmt : Type
  Exp : Type
  LawOfLogic : Stmt → Prop
  rationalDrop : Exp → Stmt → Prop

/-- s could rationally be revised because of experience. -/
def Revisable (m : Model) (s : m.Stmt) : Prop :=
  ∃ e, m.rationalDrop e s

/-- Im: any statement could rationally be revised because of experience. -/
def Im (m : Model) : Prop :=
  ∀ s, Revisable m s

/-- Xl: the laws of logic could rationally be revised because of experience. -/
def Xl (m : Model) : Prop :=
  ∀ s, m.LawOfLogic s → Revisable m s

theorem REVISABLELOGIC (m : Model) : Im m → Xl m :=
  fun h s _ => h s

/-- One law of logic and one experience that makes dropping it rational. -/
def revisable : Model where
  Stmt := Unit
  Exp := Unit
  LawOfLogic := fun _ => True
  rationalDrop := fun _ _ => True

theorem REVISABLELOGIC_atoms : (∃ m : Model, Im m) ∧ (∃ m : Model, Xl m) :=
  ⟨⟨revisable, fun _ => ⟨(), trivial⟩⟩, ⟨revisable, fun _ _ => ⟨(), trivial⟩⟩⟩

end Revision

namespace Fitch

/-- Worlds and a knowledge operator: `K p w` means someone at some time
knows p in world w. Possibility is truth in some world. -/
structure Model where
  W : Type
  actual : W
  K : (W → Prop) → W → Prop
  -- meaning postulates: knowledge is factive and distributes over ∧
  factive : ∀ p w, K p w → p w
  dist : ∀ p q w, K (fun v => p v ∧ q v) w → K p w ∧ K q w

/-- Kb: every truth could be known by some finite knower (K: some finite knower knows). -/
def Kb (m : Model) : Prop :=
  ∀ p : m.W → Prop, p m.actual → ∃ w, m.K p w

/-- Uz: some truth is never known by any finite knower. -/
def Uz (m : Model) : Prop :=
  ∃ p : m.W → Prop, p m.actual ∧ ¬ m.K p m.actual

/-- Fitch: "p, and no finite knower knows p" is true but cannot be known. -/
theorem KNOWABILITY (m : Model) : Kb m → ¬ Uz m := by
  intro hkb ⟨p, hp, hnk⟩
  have ⟨w, hw⟩ := hkb (fun v => p v ∧ ¬ m.K p v) ⟨hp, hnk⟩
  have ⟨hkp, hknk⟩ := m.dist _ _ _ hw
  exact m.factive _ _ hknk hkp

/-- One world where every truth is known. -/
def omniscient : Model where
  W := Unit
  actual := ()
  K := fun p w => p w
  factive := fun _ _ h => h
  dist := fun _ _ _ h => h

/-- One world where nothing is known. -/
def ignorant : Model where
  W := Unit
  actual := ()
  K := fun _ _ => False
  factive := fun _ _ h => h.elim
  dist := fun _ _ _ h => h.elim

theorem KNOWABILITY_atoms : (∃ m : Model, Kb m) ∧ (∃ m : Model, Uz m) :=
  ⟨⟨omniscient, fun _ h => ⟨(), h⟩⟩, ⟨ignorant, fun _ => True, trivial, id⟩⟩

end Fitch

namespace Coarse

/-- Worlds, propositions with the worlds where they hold, and believers
(any possible believer) with what they believe. -/
structure Model where
  W : Type
  Pn : Type
  holds : Pn → W → Prop
  Agent : Type
  Bel : Agent → Pn → Prop

/-- p is a necessary truth: it holds in every world. -/
def Nec (m : Model) (p : m.Pn) : Prop :=
  ∀ w, m.holds p w

/-- Wz: a proposition is its set of worlds: same worlds, same proposition. -/
def Wz (m : Model) : Prop :=
  ∀ p q : m.Pn, (∀ w, m.holds p w ↔ m.holds q w) → p = q

/-- Hi: some believer believes one necessary truth but not another. -/
def Hi (m : Model) : Prop :=
  ∃ a p q, Nec m p ∧ Nec m q ∧ m.Bel a p ∧ ¬ m.Bel a q

theorem COARSEWORLDS (m : Model) : Wz m → ¬ Hi m := by
  intro hwz ⟨a, p, q, hp, hq, hb, hnb⟩
  have e : p = q := hwz p q (fun w => ⟨fun _ => hq w, fun _ => hp w⟩)
  exact hnb (e ▸ hb)

/-- One proposition only: same worlds, same proposition. -/
def coarse : Model where
  W := Unit
  Pn := Unit
  holds := fun _ _ => True
  Agent := Unit
  Bel := fun _ _ => True

/-- Two necessary propositions; the believer believes only the first. -/
def fine : Model where
  W := Unit
  Pn := Bool
  holds := fun _ _ => True
  Agent := Unit
  Bel := fun _ p => p = true

theorem COARSEWORLDS_atoms : (∃ m : Model, Hi m) ∧ (∃ m : Model, Wz m) :=
  ⟨⟨fine, (), true, false, fun _ => trivial, fun _ => trivial, rfl, Bool.false_ne_true⟩,
   ⟨coarse, fun _ _ _ => rfl⟩⟩

end Coarse

namespace ActTypes

/-- Things; propositions among them; acts and act types; truth-bearers. -/
structure Model where
  Thing : Type
  Pn : Type
  thing : Pn → Thing          -- propositions are things
  rose : Pn                   -- that the rose is red
  Act : Thing → Prop
  ActType : Thing → Prop
  Bearer : Thing → Prop       -- the kind of thing that is true or false
  -- meaning postulate: propositions are truth-bearers
  pn_bearer : ∀ p, Bearer (thing p)

/-- Aj: every proposition is a type of act (of predicating). -/
def Aj (m : Model) : Prop :=
  ∀ p, m.ActType (m.thing p)

/-- Ta: no act or act type is the kind of thing that is true or false. -/
def Ta (m : Model) : Prop :=
  ∀ x, (m.Act x ∨ m.ActType x) → ¬ m.Bearer x

theorem ACTTRUTH (m : Model) : Aj m → ¬ Ta m :=
  fun haj hta => hta _ (Or.inr (haj m.rose)) (m.pn_bearer m.rose)

/-- The proposition is an act type (and a truth-bearer). -/
def actType : Model where
  Thing := Unit
  Pn := Unit
  thing := id
  rose := ()
  Act := fun _ => False
  ActType := fun _ => True
  Bearer := fun _ => True
  pn_bearer := fun _ => trivial

/-- Nothing is an act or an act type. -/
def noActs : Model where
  Thing := Unit
  Pn := Unit
  thing := id
  rose := ()
  Act := fun _ => False
  ActType := fun _ => False
  Bearer := fun _ => True
  pn_bearer := fun _ => trivial

theorem ACTTRUTH_atoms : (∃ m : Model, Aj m) ∧ (∃ m : Model, Ta m) :=
  ⟨⟨actType, fun _ => trivial⟩, ⟨noActs, fun _ h => h.elim (fun a => a.elim) (fun a => a.elim)⟩⟩

end ActTypes

namespace Dilemma

/-- Worlds, the worlds open to the agent, and what the agent ought to do.
A thing to do is the set of worlds where it is done. -/
structure Model where
  W : Type
  open_ : W → Prop
  Ought : (W → Prop) → Prop

/-- The agent can do a: some open world is one where a is done. -/
def Can (m : Model) (a : m.W → Prop) : Prop :=
  ∃ w, m.open_ w ∧ a w

/-- Doing both a and b. -/
def both (m : Model) (a b : m.W → Prop) : m.W → Prop :=
  fun w => a w ∧ b w

/-- Oi: one ought to do something only if one can do it. -/
def Oi (m : Model) : Prop :=
  ∀ a, m.Ought a → Can m a

/-- Gm: if one ought to do each of two things, one ought to do both. -/
def Gm (m : Model) : Prop :=
  ∀ a b, m.Ought a → m.Ought b → m.Ought (both m a b)

/-- Dl: one ought to do each of two things but cannot do both. -/
def Dl (m : Model) : Prop :=
  ∃ a b, m.Ought a ∧ m.Ought b ∧ ¬ Can m (both m a b)

theorem OICDILEMMA (m : Model) : Oi m ∧ Gm m → ¬ Dl m :=
  fun ⟨hoi, hgm⟩ ⟨a, b, ha, hb, hn⟩ => hn (hoi _ (hgm a b ha hb))

/-- Nothing is obligatory. -/
def permissive : Model where
  W := Unit
  open_ := fun _ => True
  Ought := fun _ => False

/-- Everything is obligatory, the impossible included. -/
def demanding : Model where
  W := Unit
  open_ := fun _ => True
  Ought := fun _ => True

theorem OICDILEMMA_atoms : (∃ m : Model, Dl m) ∧ (∃ m : Model, Gm m) ∧ (∃ m : Model, Oi m) :=
  ⟨⟨demanding, fun _ => True, fun _ => False, trivial, trivial, fun ⟨_, _, _, h⟩ => h⟩,
   ⟨permissive, fun _ _ h _ => h⟩, ⟨permissive, fun _ h => h.elim⟩⟩

end Dilemma
