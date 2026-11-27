/-!
# Mind on primitives: supervenience

Primitives: worlds, the actual world, each world's physical state, and
whether consciousness is present. Physicalism is defined as supervenience:
worlds alike physically are alike mentally. "Non-physical" is failure of
supervenience. A zombie world is a physical duplicate without
consciousness.

Results:
1. A possible zombie world makes consciousness non-physical (the zombie
   argument's last step is definitional once these definitions are fixed).
2. Under supervenience, no zombie world exists.
3. Non-supervenience does not need zombies: an "inverted" world (same
   physics, consciousness present where it was absent) also breaks it.

The real dispute sits elsewhere: whether zombie worlds are possible
(Chalmers) or only conceivable (type-B physicalism). That step is not in
this model.

Check: `lean Mind.lean` (no output means every proof passed).
-/

structure Mental where
  W : Type
  P : Type            -- physical states
  actual : W
  phys : W → P
  conscious : W → Prop

namespace Mental

/-- Physicalism: worlds alike physically are alike in consciousness. -/
def Supervenes (M : Mental) : Prop :=
  ∀ w v, M.phys w = M.phys v → (M.conscious w ↔ M.conscious v)

/-- Non-physical: consciousness fails to supervene on the physical. -/
def NonPhysical (M : Mental) : Prop := ¬ M.Supervenes

/-- A zombie world: a physical duplicate of the actual world, without
consciousness, while the actual world has it. -/
def ZombiePossible (M : Mental) : Prop :=
  M.conscious M.actual ∧ ∃ w, M.phys w = M.phys M.actual ∧ ¬ M.conscious w

end Mental

/-- The zombie argument's last step. -/
theorem zombie_nonphysical (M : Mental) (h : M.ZombiePossible) : M.NonPhysical := by
  intro hs
  obtain ⟨hc, w, hw, hnc⟩ := h
  exact hnc ((hs w M.actual hw).2 hc)

/-- Physicalism rules out zombies. -/
theorem physicalism_no_zombies (M : Mental) (hs : M.Supervenes) : ¬ M.ZombiePossible :=
  fun hz => zombie_nonphysical M hz hs

/-- A world where consciousness is absent actually but present in a physical
duplicate: non-physical, yet no zombie world. -/
def inverted : Mental where
  W := Bool
  P := Unit
  actual := true
  phys := fun _ => ()
  conscious := fun w => w = false

theorem nonphysical_without_zombies :
    inverted.NonPhysical ∧ ¬ inverted.ZombiePossible := by
  refine ⟨fun hs => ?_, fun ⟨hc, _⟩ => Bool.noConfusion hc⟩
  have h := (hs true false rfl).2 rfl
  exact Bool.noConfusion h
