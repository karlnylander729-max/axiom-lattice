/-!
# Kim's exclusion argument, machine-checked

Kim: every physical effect has a sufficient physical cause (closure). If a
distinct mental state also causes it, the effect is overdetermined. It is
not. So mental causes are physical (or epiphenomenal).

Two readings of "cause":
- Production (sufficiency; the exclusion principle's reading, atom Pr):
  a cause is an actual sufficient condition. Two distinct actual
  sufficient conditions of one effect overdetermine it. On this reading
  the exclusion step is valid (`exclusion_production`). This is not
  Hall's (2004) production concept, on which both overdeterminers are
  causes.
- Difference-making: x causes e iff e occurs, and in the closest world
  where x fails, e fails. A concrete multiple-realization model satisfies
  closure (a sufficient physical condition), mental causation and
  distinctness, with exactly one difference-maker, so no overdetermination
  (`exclusion_fails_difference_making`).

Modelling choice that carries the weight: the closest world without the
realizer p1 is one with another realizer p2 of the same mental state
(List & Menzies, Yablo: proportionality). If instead the closest world
lacked any realizer, p1 would make a difference too.

Check: `lean Exclusion.lean` (no output means every proof passed).
-/

/-! ## Production reading -/

/-- x produces e at world a: x holds, e holds, and x is sufficient for e. -/
def Produces {W : Type} (a : W) (x e : W → Prop) : Prop :=
  x a ∧ e a ∧ ∀ w, x w → e w

/-- Overdetermination: two distinct producers of one effect. -/
def Overdetermined {W : Type} (a : W) (e : W → Prop) : Prop :=
  ∃ x y : W → Prop, x ≠ y ∧ Produces a x e ∧ Produces a y e

/-- On the production reading, closure + a distinct mental producer give
overdetermination. -/
theorem exclusion_production {W : Type} (a : W) (m p e : W → Prop)
    (closure : Produces a p e) (mental : Produces a m e) (distinct : m ≠ p) :
    Overdetermined a e :=
  ⟨m, p, distinct, mental, closure⟩

/-! ## Difference-making reading: a multiple-realization model -/

/-- Which physical realizer of the mental state is present, if any. -/
inductive Realizer where
  | p1 | p2 | none

def actual : Realizer := .p1

/-- The mental state: present iff some realizer is present. -/
def mental : Realizer → Prop := fun w => w ≠ .none
/-- The physical state actually present. -/
def phys : Realizer → Prop := fun w => w = .p1
/-- The behaviour: it occurs iff the mental state does. -/
def behaviour : Realizer → Prop := mental

/-- x makes a difference to e, given the closest world `c` where x fails. -/
def MakesDifference (x e : Realizer → Prop) (c : Realizer) : Prop :=
  x actual ∧ e actual ∧ ¬ x c ∧ ¬ e c

/-- Closest worlds: without the mental state, no realizer; without p1,
the other realizer p2 (the modelling choice above). -/
def closestWithoutMental : Realizer := .none
def closestWithoutPhys : Realizer := .p2

theorem mental_makes_difference :
    MakesDifference mental behaviour closestWithoutMental :=
  ⟨fun h => Realizer.noConfusion h, fun h => Realizer.noConfusion h,
   fun h => h rfl, fun h => h rfl⟩

theorem phys_does_not_make_difference :
    ¬ MakesDifference phys behaviour closestWithoutPhys :=
  fun ⟨_, _, _, he⟩ => he (fun h => Realizer.noConfusion h)

/-- Closure still holds in the sufficiency sense: the physical state is
sufficient for the behaviour. -/
theorem phys_sufficient : ∀ w, phys w → behaviour w := by
  intro w hw h
  rw [hw] at h
  exact Realizer.noConfusion h

/-- The mental state is distinct from its realizer. -/
theorem mental_ne_phys : mental ≠ phys := by
  intro h
  have : mental .p2 := fun h2 => Realizer.noConfusion h2
  rw [h] at this
  exact Realizer.noConfusion this

/-- Summary: closure, mental causation and distinctness hold, and only one
of the two candidate causes makes a difference, so nothing is
overdetermined in the difference-making sense. -/
theorem exclusion_fails_difference_making :
    (∀ w, phys w → behaviour w) ∧
    MakesDifference mental behaviour closestWithoutMental ∧
    mental ≠ phys ∧
    ¬ MakesDifference phys behaviour closestWithoutPhys :=
  ⟨phys_sufficient, mental_makes_difference, mental_ne_phys,
   phys_does_not_make_difference⟩
