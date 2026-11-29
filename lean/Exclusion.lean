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

Two notions of overdetermination (Bennett 2003): two distinct sufficient
causes (atom O, `Overdetermined`), and genuine overdetermination (atom Od):
each cause could also occur without the other, and would then still bring
the effect about, as in a firing squad. The link O → Od (GENUINEOVER) is
open: in a dualist model the two causes can come apart, so it holds; in the
realization model the physical cause cannot occur without the mental one,
so it fails (`OverAudit.GENUINEOVER_can`, `_cannot`).

Check: `lean Exclusion.lean` (no output means every proof passed).
-/

/-! ## Production reading -/

/-- x produces e at world a: x holds, e holds, and x is sufficient for e. -/
def Produces {W : Type} (a : W) (x e : W → Prop) : Prop :=
  x a ∧ e a ∧ ∀ w, x w → e w

/-- Two distinct producers of one effect (atom O: two distinct sufficient
causes). Genuine overdetermination asks more: see `OverAudit.Od`. -/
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

/-! ## Two notions of overdetermination (formula-checked, see `leancheck.py`) -/

namespace OverAudit

/-- Primitives: worlds, the actual world, and three conditions: the mental
cause, the physical cause and the behaviour. No meaning postulates. -/
structure Model where
  W : Type
  a : W
  mc : W → Prop
  pc : W → Prop
  eff : W → Prop

/-- Each of x, y can occur without the other. -/
def Independent {W : Type} (x y : W → Prop) : Prop :=
  (∃ w, x w ∧ ¬ y w) ∧ (∃ w, y w ∧ ¬ x w)

/-- O: the behaviour has two distinct sufficient causes, a mental and a physical one. -/
def O (m : Model) : Prop := m.mc ≠ m.pc ∧ Produces m.a m.mc m.eff ∧ Produces m.a m.pc m.eff
/-- Od: genuine overdetermination: two sufficient causes, each of which could
occur without the other (and, being sufficient, would then still bring the
behaviour about). -/
def Od (m : Model) : Prop := O m ∧ Independent m.mc m.pc

/-- Dualist model: mental and physical causes vary freely; either one brings
the behaviour about. -/
def twin : Model where
  W := Bool × Bool
  a := (true, true)
  mc w := w.1 = true
  pc w := w.2 = true
  eff w := w.1 = true ∨ w.2 = true

/-- Realization model (Bennett): the physical cause is the realizer p1, the
mental cause is having some realizer, so the physical cause never occurs
without the mental one. -/
def bennett : Model where
  W := Realizer
  a := actual
  mc := mental
  pc := phys
  eff := behaviour

theorem twin_O : O twin := by
  refine ⟨fun h => ?_, ⟨rfl, Or.inl rfl, fun _ h => Or.inl h⟩, ⟨rfl, Or.inr rfl, fun _ h => Or.inr h⟩⟩
  have h2 := congrFun h (true, false)
  simp [twin] at h2

theorem twin_independent : Independent twin.mc twin.pc :=
  ⟨⟨(true, false), rfl, Bool.false_ne_true⟩, ⟨(false, true), rfl, Bool.false_ne_true⟩⟩

theorem bennett_O : O bennett :=
  ⟨mental_ne_phys, ⟨fun h => Realizer.noConfusion h, fun h => Realizer.noConfusion h, fun _ h => h⟩,
   ⟨rfl, fun h => Realizer.noConfusion h, phys_sufficient⟩⟩

theorem bennett_not_independent : ¬ Independent bennett.mc bennett.pc := by
  intro ⟨_, w, hp, hm⟩
  have hw : w = Realizer.p1 := hp
  subst hw
  exact hm (fun h => Realizer.noConfusion h)

theorem GENUINEOVER_can : ∃ m : Model, O m → Od m := ⟨twin, fun h => ⟨h, twin_independent⟩⟩
theorem GENUINEOVER_cannot : ∃ m : Model, ¬ (O m → Od m) :=
  ⟨bennett, fun h => bennett_not_independent (h bennett_O).2⟩

end OverAudit
