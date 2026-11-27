/-!
# McKinsey's paradox, machine-checked

Relational semantics for a priori knowledge: at the actual world, the
agent knows p a priori iff p holds in every world left open by reflection
alone (the a priori accessible worlds).

Results:
1. Closure: a priori knowledge is closed under a priori known entailment.
2. McKinsey's derivation is valid: if I know a priori that I think
   water-thoughts, and know a priori that such thoughts need water, I know
   a priori that water exists.
3. If the externalist conditional is merely true (not known a priori), the
   conclusion fails: the Dry Earth case (Boghossian 1997), where I have the
   thought but there is no water. This is the reply of McLaughlin & Tye
   and of Brown.

Check: `lean Apriori.lean` (no output means every proof passed).
-/

structure Frame where
  W : Type
  actual : W
  R : W → W → Prop  -- worlds left open by reflection alone

namespace Frame

/-- A priori knowledge at the actual world. -/
def K (F : Frame) (p : F.W → Prop) : Prop :=
  ∀ v, F.R F.actual v → p v

end Frame

/-- Closure under known entailment holds in relational semantics. -/
theorem closure (F : Frame) (p q : F.W → Prop)
    (hp : F.K p) (hpq : F.K (fun w => p w → q w)) : F.K q :=
  fun v hv => hpq v hv (hp v hv)

/-- McKinsey's derivation. -/
theorem mckinsey (F : Frame) (thinks water : F.W → Prop)
    (access : F.K thinks) (apriori_ext : F.K (fun w => thinks w → water w)) :
    F.K water :=
  closure F thinks water access apriori_ext

/-- Dry earth: two worlds, both open to reflection. I think the thought in
both; water exists only in the actual one. -/
def dryEarth : Frame where
  W := Bool
  actual := true
  R := fun _ _ => True

/-- A merely true externalist conditional does not give a priori knowledge
that water exists. -/
theorem mckinsey_needs_apriori_externalism :
    ¬ ∀ (F : Frame) (thinks water : F.W → Prop),
      F.K thinks → (thinks F.actual → water F.actual) → F.K water := by
  intro h
  have hk := h dryEarth (fun _ => True) (fun b => b = true)
    (fun _ _ => trivial) (fun _ => rfl)
  exact Bool.noConfusion (hk false trivial)
