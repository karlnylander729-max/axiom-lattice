/-!
# Theology on primitives: creation, feasibility, evil

Primitives: worlds, the actual world, a "strictly better" relation, which
worlds contain evil, and which worlds are feasible for God to create.

`Perfect` says that God creates a feasible world that no feasible world
beats. It is the formal content of the premise BESTCREATION (a perfect God
creates an unbeaten world), not a definition of God: "God" means
omnipotent, omniscient and wholly good.

Results:
1. Mackie's logical problem: if the creation is unbeaten, every possible
   world is feasible and some evil-free world beats every world with evil,
   the actual world has no evil.
2. Plantinga's free will defense: a countermodel where that better world
   is possible but not feasible (transworld depravity), so an unbeaten
   creation and evil coexist.
3. An unbeaten creation permits no gratuitous evil, by definition (evil is
   gratuitous if a better feasible world without evil exists).
4. If every feasible world is beaten by another feasible world (no best:
   van Inwagen, Adams), no creation is unbeaten, so the dispute
   moves to whether perfect goodness requires creating an unbeaten world.

Check: `lean Theology.lean` (no output means every proof passed).
-/

structure Creation where
  W : Type
  actual : W
  better : W → W → Prop   -- `better v w`: v is strictly better than w
  evil : W → Prop
  feasible : W → Prop     -- God can bring this world about

namespace Creation

/-- God creates a feasible world that no feasible world beats. -/
def Perfect (C : Creation) : Prop :=
  C.feasible C.actual ∧ ∀ v, C.feasible v → ¬ C.better v C.actual

/-- Every possible world is feasible for God. -/
def AllFeasible (C : Creation) : Prop := ∀ w, C.feasible w

/-- Some evil-free world beats every world with evil (Mackie). -/
def BetterNoEvil (C : Creation) : Prop :=
  ∃ v, ¬ C.evil v ∧ ∀ w, C.evil w → C.better v w

/-- The actual evil is gratuitous: a better feasible world lacks the evil. -/
def Gratuitous (C : Creation) : Prop :=
  C.evil C.actual ∧ ∃ v, C.feasible v ∧ C.better v C.actual ∧ ¬ C.evil v

/-- No best feasible world: every feasible world is beaten by a feasible one. -/
def NoBest (C : Creation) : Prop :=
  ∀ w, C.feasible w → ∃ v, C.feasible v ∧ C.better v w

end Creation

/-- Mackie's logical problem of evil. -/
theorem mackie (C : Creation) (hp : C.Perfect) (hf : C.AllFeasible)
    (hb : C.BetterNoEvil) : ¬ C.evil C.actual := by
  intro he
  obtain ⟨v, _, hv⟩ := hb
  exact hp.2 v (hf v) (hv _ he)

/-- Transworld depravity: the evil-free world is possible but not feasible. -/
def depravity : Creation where
  W := Bool
  actual := true
  better := fun v w => v = false ∧ w = true
  evil := fun w => w = true
  feasible := fun w => w = true

/-- Plantinga's free will defense: an unbeaten creation and evil, with Mackie's
better world possible but not feasible. -/
theorem plantinga :
    depravity.Perfect ∧ depravity.BetterNoEvil ∧ depravity.evil depravity.actual ∧
    ¬ depravity.AllFeasible := by
  refine ⟨⟨rfl, fun v hv hb => ?_⟩, ⟨false, fun h => Bool.noConfusion h,
    fun w hw => ⟨rfl, hw⟩⟩, rfl, fun hf => Bool.noConfusion (hf false)⟩
  have : v = true := hv
  rw [this] at hb
  exact Bool.noConfusion hb.1

/-- An unbeaten creation permits no gratuitous evil, by definition. -/
theorem perfect_no_gratuitous (C : Creation) (hp : C.Perfect) : ¬ C.Gratuitous :=
  fun ⟨_, v, hf, hb, _⟩ => hp.2 v hf hb

/-- With no best feasible world, no creation is unbeaten. -/
theorem no_best_no_perfect (C : Creation) (h : C.NoBest) : ¬ C.Perfect := by
  intro hp
  obtain ⟨v, hf, hb⟩ := h C.actual hp.1
  exact hp.2 v hf hb

/-! ## Molinism: middle knowledge and feasibility

Middle knowledge: before creating, God knows the counterfactuals of
creaturely freedom, i.e. what a creature would freely do in a given
situation. A world is then feasible only if the creature's free choice in it
agrees with the true counterfactual. So if the creature would go wrong, a
world where it freely goes right is possible but not feasible: this is the
positive account behind Plantinga's defense (transworld depravity). -/

structure Molinist extends Creation where
  freeRight : W → Prop  -- in w, the creature freely does right
  ccfRight : Prop       -- the true counterfactual: placed there, it would do right
  feasible_iff : ∀ w, feasible w ↔ (freeRight w ↔ ccfRight)

/-- If the creature would go wrong, no world where it freely does right is
feasible. -/
theorem ccf_infeasible (M : Molinist) (h : ¬ M.ccfRight) (w : M.W)
    (hw : M.freeRight w) : ¬ M.feasible w :=
  fun hf => h (((M.feasible_iff w).1 hf).1 hw)

/-- So, given such a world is possible, not every world is feasible. -/
theorem ccf_not_all_feasible (M : Molinist) (h : ¬ M.ccfRight) (w : M.W)
    (hw : M.freeRight w) : ¬ M.toCreation.AllFeasible :=
  fun hall => ccf_infeasible M h w hw (hall w)

/-! ## Theism: God, evil, divine commands and the modal ontological argument

One namespace for the atoms shared by several axioms (V, Y, Mb).

Primitives: a `Creation` (worlds, the actual world, evil in a world), evil
occurrences and which of them are natural, possible beings with existence
and the three divine properties at each world, an accessibility relation
between worlds (S5: an equivalence), and which acts are obligatory and which
acts a being commands.

Maximal greatness (Plantinga): maximal excellence (existence, omnipotence,
omniscience, perfect goodness) in every accessible world. So it includes
necessary existence. In S5, "possibly maximally great" gives "maximally
great" (MODALONTOLOGICAL), and "possibly not maximally great" gives "not
maximally great" (MODALSYMMETRY), the parody. -/

namespace Theism

structure Model where
  C : Creation
  Ev : Type                       -- evil occurrences (suffering, wrongdoing)
  occurs : Ev → C.W → Prop        -- `occurs e w`: e happens in w
  natural : Ev → Prop             -- e is not caused by a human free choice (it may be caused by non-human free creatures)
  evil_iff : ∀ w, C.evil w ↔ ∃ e, occurs e w   -- a world has evil iff some evil occurs in it
  Being : Type                    -- possible beings
  exists_ : Being → C.W → Prop    -- `exists_ b w`: b exists in w
  omnipotent : Being → C.W → Prop
  omniscient : Being → C.W → Prop
  good : Being → C.W → Prop       -- wholly good
  R : C.W → C.W → Prop            -- accessibility (possibility) between worlds
  refl : ∀ w, R w w               -- S5
  symm : ∀ w v, R w v → R v w     -- S5
  trans : ∀ w v u, R w v → R v u → R w u   -- S5
  Act : Type
  obligatory : Act → C.W → Prop
  commands : Being → Act → C.W → Prop

/-- b is God in w: exists there, omnipotent, omniscient and wholly good. -/
def IsGod (m : Model) (b : m.Being) (w : m.C.W) : Prop :=
  m.exists_ b w ∧ m.omnipotent b w ∧ m.omniscient b w ∧ m.good b w

/-- Maximal greatness in w: maximally excellent (God-like) in every world
possible from w, so it includes necessary existence. -/
def MaxGreat (m : Model) (b : m.Being) (w : m.C.W) : Prop :=
  ∀ v, m.R w v → IsGod m b v

/-- Evil exists: the actual world has evil. -/
def V (m : Model) : Prop := m.C.evil m.C.actual

/-- Natural evil exists: some naturally caused evil occurs in the actual world. -/
def Ne (m : Model) : Prop := ∃ e, m.occurs e m.C.actual ∧ m.natural e

/-- Gratuitous evil exists (the existing definition). -/
def Gr (m : Model) : Prop := Creation.Gratuitous m.C

/-- God exists: some being is actually omnipotent, omniscient and wholly good. -/
def Y (m : Model) : Prop := ∃ b, IsGod m b m.C.actual

/-- Divine command theory: obligations are constituted by God's commands,
i.e. there is a God, and an act is obligatory just when God commands it. -/
def Dc (m : Model) : Prop :=
  ∃ g, IsGod m g m.C.actual ∧ ∀ a, m.obligatory a m.C.actual ↔ m.commands g a m.C.actual

/-- A maximally great being exists. -/
def Mb (m : Model) : Prop := ∃ b, MaxGreat m b m.C.actual

/-- Possibly a maximally great being exists. -/
def Go (m : Model) : Prop := ∃ w, m.R m.C.actual w ∧ ∃ b, MaxGreat m b w

/-- Possibly no maximally great being exists. -/
def Gz (m : Model) : Prop := ∃ w, m.R m.C.actual w ∧ ¬ ∃ b, MaxGreat m b w

theorem NATURALISEVIL (m : Model) : Ne m → V m :=
  fun ⟨e, he, _⟩ => (m.evil_iff _).2 ⟨e, he⟩

/-- Two worlds; the actual one (true) has a natural evil and a better
evil-free world is feasible; one being is God everywhere and commands
exactly what is obligatory. -/
def full : Model where
  C := { W := Bool, actual := true, better := fun v w => v = false ∧ w = true,
         evil := fun w => w = true, feasible := fun _ => True }
  Ev := Unit
  occurs := fun _ w => w = true
  natural := fun _ => True
  evil_iff := fun _ => ⟨fun h => ⟨(), h⟩, fun ⟨_, h⟩ => h⟩
  Being := Unit
  exists_ := fun _ _ => True
  omnipotent := fun _ _ => True
  omniscient := fun _ _ => True
  good := fun _ _ => True
  R := fun _ _ => True
  refl := fun _ => trivial
  symm := fun _ _ _ => trivial
  trans := fun _ _ _ _ _ => trivial
  Act := Unit
  obligatory := fun _ _ => True
  commands := fun _ _ _ => True

theorem fullGod : ∀ w, IsGod full () w :=
  fun _ => ⟨trivial, trivial, trivial, trivial⟩

theorem NATURALISEVIL_atoms : (∃ m : Model, Ne m) ∧ (∃ m : Model, V m) :=
  ⟨⟨full, (), rfl, trivial⟩, ⟨full, rfl⟩⟩

theorem GRATUITOUSISEVIL (m : Model) : Gr m → V m :=
  fun h => h.1

theorem GRATUITOUSISEVIL_atoms : (∃ m : Model, Gr m) ∧ (∃ m : Model, V m) :=
  ⟨⟨full, rfl, false, trivial, ⟨rfl, rfl⟩, fun h => Bool.noConfusion h⟩, ⟨full, rfl⟩⟩

theorem DCTGOD (m : Model) : Dc m → Y m :=
  fun ⟨g, hg, _⟩ => ⟨g, hg⟩

theorem DCTGOD_atoms : (∃ m : Model, Dc m) ∧ (∃ m : Model, Y m) :=
  ⟨⟨full, (), fullGod _, fun _ => Iff.rfl⟩, ⟨full, (), fullGod _⟩⟩

theorem GREATISGOD (m : Model) : Mb m → Y m :=
  fun ⟨b, hb⟩ => ⟨b, hb _ (m.refl _)⟩

theorem GREATISGOD_atoms : (∃ m : Model, Mb m) ∧ (∃ m : Model, Y m) :=
  ⟨⟨full, (), fun v _ => fullGod v⟩, ⟨full, (), fullGod _⟩⟩

/-- The modal ontological argument: possibly necessary gives necessary (S5). -/
theorem MODALONTOLOGICAL (m : Model) : Go m → Mb m :=
  fun ⟨_, hw, b, hb⟩ => ⟨b, fun v hv => hb v (m.trans _ _ _ (m.symm _ _ hw) hv)⟩

theorem MODALONTOLOGICAL_atoms : (∃ m : Model, Go m) ∧ (∃ m : Model, Mb m) :=
  ⟨⟨full, true, trivial, (), fun v _ => fullGod v⟩, ⟨full, (), fun v _ => fullGod v⟩⟩

/-- The parody: possibly not maximally great gives not maximally great. -/
theorem MODALSYMMETRY (m : Model) : Gz m → ¬ Mb m :=
  fun ⟨_, hw, hn⟩ ⟨b, hb⟩ => hn ⟨b, fun v hv => hb v (m.trans _ _ _ hw hv)⟩

/-- One world, no evil, and no being exists: nothing is maximally great. -/
def godless : Model where
  C := { W := Unit, actual := (), better := fun _ _ => False,
         evil := fun _ => False, feasible := fun _ => True }
  Ev := Unit
  occurs := fun _ _ => False
  natural := fun _ => True
  evil_iff := fun _ => ⟨False.elim, fun ⟨_, h⟩ => h⟩
  Being := Unit
  exists_ := fun _ _ => False
  omnipotent := fun _ _ => False
  omniscient := fun _ _ => False
  good := fun _ _ => False
  R := fun _ _ => True
  refl := fun _ => trivial
  symm := fun _ _ _ => trivial
  trans := fun _ _ _ _ _ => trivial
  Act := Unit
  obligatory := fun _ _ => False
  commands := fun _ _ _ => False

theorem MODALSYMMETRY_atoms : (∃ m : Model, Gz m) ∧ (∃ m : Model, Mb m) :=
  ⟨⟨godless, (), trivial, fun ⟨_, h⟩ => (h () trivial).1⟩,
   ⟨full, (), fun v _ => fullGod v⟩⟩

end Theism

/-! ## Middle knowledge, feasibility and transworld depravity

The counterfactuals of creaturely freedom for the Molinist situation: "placed
there, the creature would freely do right" (`ccfRight`) and "... would freely
do wrong" (`ccfWrong`). The anti-Molinist says neither is true, so the two
are separate primitives. Middle knowledge is God's knowledge of which one
holds, and knowledge is factive.

Feasibility: a true counterfactual binds what God can bring about. If the
creature would do right, no feasible world has it freely doing otherwise; if
it would do wrong, no feasible world has it freely doing right. The creature
is free in the libertarian sense: both choices occur in some possible world
(`free_both`). So any true counterfactual makes some world infeasible
(CCFINFEAS); transworld depravity is not needed for that. Transworld
depravity does a different job: every feasible world holds moral evil
(`Tw`), so no feasible world has moral good without moral evil (TWDNOGOOD). -/

namespace MiddleKnowledge

structure Model where
  C : Creation
  freeRight : C.W → Prop           -- in w, the creature freely does right (moral good)
  freeWrong : C.W → Prop           -- in w, some creature freely does wrong (moral evil)
  ccfRight : Prop                  -- placed there, the creature would freely do right
  ccfWrong : Prop                  -- placed there, the creature would freely do wrong
  knows : Prop → Prop              -- God knows p (before creating)
  factive : ∀ p, knows p → p       -- knowledge is factive
  right_binds : ccfRight → ∀ w, C.feasible w → freeRight w
  wrong_binds : ccfWrong → ∀ w, C.feasible w → ¬ freeRight w
  free_both : (∃ w, freeRight w) ∧ (∃ w, ¬ freeRight w)

/-- God has middle knowledge: God knows which counterfactual of freedom holds. -/
def Mk (m : Model) : Prop := m.knows m.ccfRight ∨ m.knows m.ccfWrong

/-- True counterfactuals of creaturely freedom exist. -/
def Cc (m : Model) : Prop := m.ccfRight ∨ m.ccfWrong

/-- Every possible world is feasible for God. -/
def Fe (m : Model) : Prop := m.C.AllFeasible

/-- Transworld depravity, in the form the defense uses: every feasible world
holds moral evil. -/
def Tw (m : Model) : Prop := ∀ w, m.C.feasible w → m.freeWrong w

/-- Some feasible world has moral good and no moral evil. -/
def Fw (m : Model) : Prop := ∃ w, m.C.feasible w ∧ m.freeRight w ∧ ¬ m.freeWrong w

theorem MKCCF (m : Model) : Mk m → Cc m
  | .inl h => .inl (m.factive _ h)
  | .inr h => .inr (m.factive _ h)

/-- Any true counterfactual of freedom makes some world infeasible. -/
theorem CCFINFEAS (m : Model) : Cc m → ¬ Fe m
  | .inl h, hall => by
    obtain ⟨w, hw⟩ := m.free_both.2
    exact hw (m.right_binds h w (hall w))
  | .inr h, hall => by
    obtain ⟨w, hw⟩ := m.free_both.1
    exact m.wrong_binds h w (hall w) hw

theorem TWDNOGOOD (m : Model) : Tw m → ¬ Fw m :=
  fun h ⟨w, hf, _, hn⟩ => hn (h w hf)

/-- Two worlds: in `true` the creature freely does right, in `false` it
freely does wrong. -/
def two (feasible : Bool → Prop) : Creation :=
  { W := Bool, actual := true, better := fun _ _ => False, evil := fun w => w = false, feasible }

/-- The creature would do right, God knows it, and only the right-doing world
is feasible. -/
def molinist : Model where
  C := two fun w => w = true
  freeRight := fun w => w = true
  freeWrong := fun w => w = false
  ccfRight := True
  ccfWrong := False
  knows := id
  factive := fun _ h => h
  right_binds := fun _ _ h => h
  wrong_binds := fun h => h.elim
  free_both := ⟨⟨true, rfl⟩, ⟨false, Bool.noConfusion⟩⟩

/-- No true counterfactuals of freedom; every world is feasible. -/
def openModel : Model where
  C := two fun _ => True
  freeRight := fun w => w = true
  freeWrong := fun w => w = false
  ccfRight := False
  ccfWrong := False
  knows := fun _ => False
  factive := fun _ h => h.elim
  right_binds := fun h => h.elim
  wrong_binds := fun h => h.elim
  free_both := ⟨⟨true, rfl⟩, ⟨false, Bool.noConfusion⟩⟩

/-- The creature would do wrong; only the wrong-doing world is feasible. -/
def depraved : Model where
  C := two fun w => w = false
  freeRight := fun w => w = true
  freeWrong := fun w => w = false
  ccfRight := False
  ccfWrong := True
  knows := id
  factive := fun _ h => h
  right_binds := fun h => h.elim
  wrong_binds := fun _ _ h hr => Bool.noConfusion (h.symm.trans hr)
  free_both := ⟨⟨true, rfl⟩, ⟨false, Bool.noConfusion⟩⟩

theorem MKCCF_atoms : (∃ m : Model, Cc m) ∧ (∃ m : Model, Mk m) :=
  ⟨⟨molinist, .inl trivial⟩, ⟨molinist, .inl trivial⟩⟩

theorem CCFINFEAS_atoms : (∃ m : Model, Cc m) ∧ (∃ m : Model, Fe m) :=
  ⟨⟨molinist, .inl trivial⟩, ⟨openModel, fun _ => trivial⟩⟩

theorem TWDNOGOOD_atoms : (∃ m : Model, Fw m) ∧ (∃ m : Model, Tw m) :=
  ⟨⟨molinist, true, rfl, rfl, Bool.noConfusion⟩, ⟨depraved, fun _ h => h⟩⟩

/-- Only the wrong-doing world is feasible, but no counterfactual of freedom is
true: Tw here is only its upshot, so the model leaves Tw → Cc open. -/
def depravedNoCcf : Model where
  C := two fun w => w = false
  freeRight := fun w => w = true
  freeWrong := fun w => w = false
  ccfRight := False
  ccfWrong := False
  knows := fun _ => False
  factive := fun _ h => h.elim
  right_binds := fun h => h.elim
  wrong_binds := fun h => h.elim
  free_both := ⟨⟨true, rfl⟩, ⟨false, Bool.noConfusion⟩⟩

/-- TWCCF (Tw → Cc): a premise. Transworld depravity is stated with
counterfactuals of freedom; Lean's Tw keeps only its upshot, so it is independent. -/
theorem TWCCF_can : ∃ m : Model, Tw m → Cc m := ⟨molinist, fun _ => .inl trivial⟩
theorem TWCCF_cannot : ∃ m : Model, ¬(Tw m → Cc m) :=
  ⟨depravedNoCcf, fun h => (h fun _ (hw : _ = false) => hw).elim id id⟩

end MiddleKnowledge
