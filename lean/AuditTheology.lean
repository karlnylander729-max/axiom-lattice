import Theology
import Reasons

/-!
# Premise audit: theology

Formula-checked file (see `leancheck.py`). Every premise here comes out
independent: the atom definitions leave it open, so each is a genuine premise.

Namespaces:
- `TheoGod`: God, creation, evil, hiddenness, design, moral grounds.
- `TheoWager`: the wager and the will to believe.
- `TheoAnselm`: Anselm's argument and Gaunilo's island.
- `TheoGrounding`: the grounding objection to middle knowledge.

Delegated atoms: `Y`, `Ne`, `Gr` (`Theism`), `Mb` (`Theism`), `Cc`
(`MiddleKnowledge`), `Ee` (`Evidentialism`). Atoms owned by other audits
(`S`, `D`, `Z`, `T`) are bare primitive fields.
-/

/-- A Theism model on two worlds (`true` is actual); all worlds see each other
(S5). `god`: the one being is God everywhere; `natEv`: one natural evil occurs
in the actual world. -/
def theoBase (god natEv : Prop) (feasible : Bool → Prop) (better : Bool → Bool → Prop) :
    Theism.Model where
  C := { W := Bool, actual := true, better, evil := fun w => w = true ∧ natEv, feasible }
  Ev := Unit
  occurs := fun _ w => w = true ∧ natEv
  natural := fun _ => True
  evil_iff := fun _ => ⟨fun h => ⟨(), h⟩, fun ⟨_, h⟩ => h⟩
  Being := Unit
  exists_ := fun _ _ => god
  omnipotent := fun _ _ => god
  omniscient := fun _ _ => god
  good := fun _ _ => god
  R := fun _ _ => True
  refl := fun _ => trivial
  symm := fun _ _ _ => trivial
  trans := fun _ _ _ _ _ => trivial
  Act := Empty
  obligatory := fun _ _ => False
  commands := fun _ _ _ => False

namespace TheoGod

structure Model where
  th : Theism.Model
  s : Prop                          -- S (AuditMetaphysics)
  d : Prop                          -- D (AuditMetaphysics)
  z : Prop                          -- Z (AuditMind)
  tm : Prop                         -- T (AuditEthics)
  Creature : Type                   -- possible free agents
  human : Creature → Prop
  freelyCauses : Creature → th.Ev → Prop   -- c's free choice causes e
  Person : Type
  believesGod : Person → Prop
  resists : Person → Prop           -- p resists God (closes off belief)
  designs : th.Being → Prop         -- b designed the universe
  ft : Prop                         -- the constants are fine-tuned for life
  Universe : Type
  Ground : Type                     -- things outside the moral facts
  makesHold : Ground → Prop         -- g makes the robust moral facts hold
  moralNecessary : Prop             -- the robust moral facts hold necessarily
  Good : Type                       -- goods that could justify God in allowing an evil
  known : Good → Prop               -- we know of g
  justifies : Good → th.Ev → Prop   -- g would justify God in allowing e

def Y (m : Model) : Prop := Theism.Y m.th
def Ne (m : Model) : Prop := Theism.Ne m.th
def Gr (m : Model) : Prop := Theism.Gr m.th
def S (m : Model) : Prop := m.s
def D (m : Model) : Prop := m.d
def Z (m : Model) : Prop := m.z
def T (m : Model) : Prop := m.tm

/-- God creates a world that no feasible world beats (the existing
`Creation.Perfect`: the actual world is feasible and unbeaten). -/
def Bc (m : Model) : Prop := Creation.Perfect m.th.C

/-- Every possible world is feasible for God. -/
def Fe (m : Model) : Prop := Creation.AllFeasible m.th.C

/-- Every actual natural evil is caused by a free choice of a non-human creature. -/
def Fa (m : Model) : Prop :=
  ∀ e, m.th.occurs e m.th.C.actual → m.th.natural e →
    ∃ c, ¬ m.human c ∧ m.freelyCauses c e

/-- Some person neither believes in God nor resists God. -/
def Nr (m : Model) : Prop := ∃ p, ¬ m.believesGod p ∧ ¬ m.resists p

/-- Some being designed the universe. -/
def Dg (m : Model) : Prop := ∃ b, m.designs b

def Ft (m : Model) : Prop := m.ft

/-- There is more than one universe. -/
def Mv (m : Model) : Prop := ∃ u v : m.Universe, u ≠ v

/-- The robust moral facts hold necessarily and nothing outside them makes them hold. -/
def Bm (m : Model) : Prop := m.moralNecessary ∧ ∀ g, ¬ m.makesHold g

/-- For some actual evil, we know of no good that would justify God in allowing it. -/
def Uv (m : Model) : Prop :=
  ∃ e, m.th.occurs e m.th.C.actual ∧ ∀ g, m.known g → ¬ m.justifies g e

/-- Defaults: every extra primitive false or empty. -/
def base (th : Theism.Model) : Model where
  th := th
  s := False
  d := False
  z := False
  tm := False
  Creature := Empty
  human := fun _ => False
  freelyCauses := fun _ _ => False
  Person := Empty
  believesGod := fun _ => False
  resists := fun _ => False
  designs := fun _ => False
  ft := False
  Universe := Unit
  Ground := Empty
  makesHold := fun _ => False
  moralNecessary := False
  Good := Empty
  known := fun _ => False
  justifies := fun _ _ => False

/-- No god, one feasible world beating the actual one. -/
def godless : Theism.Model := theoBase False False (fun _ => True) (fun v w => v = false ∧ w = true)
/-- God, no evil, both worlds feasible, `false` beats the actual world. -/
def beaten : Theism.Model := theoBase True False (fun _ => True) (fun v w => v = false ∧ w = true)
/-- God, natural evil, only the actual world feasible, nothing beats anything. -/
def godEvil : Theism.Model := theoBase True True (fun w => w = true) (fun _ _ => False)

theorem god_beaten : Theism.Y beaten := ⟨(), trivial, trivial, trivial, trivial⟩
theorem god_godEvil : Theism.Y godEvil := ⟨(), trivial, trivial, trivial, trivial⟩
theorem no_god : ¬ Theism.Y godless := fun ⟨_, h, _⟩ => h

theorem BESTCREATION_can : ∃ m : Model, Y m → Bc m :=
  ⟨base godless, fun h => (no_god h).elim⟩
theorem BESTCREATION_cannot : ∃ m : Model, ¬(Y m → Bc m) :=
  ⟨base beaten, fun h => (h god_beaten).2 false trivial ⟨rfl, rfl⟩⟩

theorem INFEASIBLEFREE_can : ∃ m : Model, ¬Fe m → S m ∧ ¬D m :=
  ⟨base beaten, fun h => (h fun _ => trivial).elim⟩
theorem INFEASIBLEFREE_cannot : ∃ m : Model, ¬(¬Fe m → S m ∧ ¬D m) :=
  ⟨base godEvil, fun h => (h fun hf => Bool.noConfusion (hf false)).1⟩

theorem GODNONNAT_can : ∃ m : Model, Y m → Z m :=
  ⟨base godless, fun h => (no_god h).elim⟩
theorem GODNONNAT_cannot : ∃ m : Model, ¬(Y m → Z m) :=
  ⟨base beaten, fun h => h god_beaten⟩

theorem NATFREE_can : ∃ m : Model, Y m ∧ Ne m → Fa m :=
  ⟨base godless, fun h => (no_god h.1).elim⟩
theorem NATFREE_cannot : ∃ m : Model, ¬(Y m ∧ Ne m → Fa m) :=
  ⟨base godEvil, fun h => by
    obtain ⟨c, _⟩ := h ⟨god_godEvil, (), ⟨rfl, trivial⟩, trivial⟩ () ⟨rfl, trivial⟩ trivial
    exact c.elim⟩

/-- One person who neither believes nor resists. -/
def hidden (th : Theism.Model) : Model := { base th with Person := Unit, believesGod := fun _ => False, resists := fun _ => False }

theorem LOVENOHIDING_can : ∃ m : Model, Y m → ¬Nr m :=
  ⟨base godless, fun h => (no_god h).elim⟩
theorem LOVENOHIDING_cannot : ∃ m : Model, ¬(Y m → ¬Nr m) :=
  ⟨hidden beaten, fun h => h god_beaten ⟨(), id, id⟩⟩

/-- Rowe's noseeum step is open: with no evil there is nothing inscrutable; in `godEvil`
the one natural evil is inscrutable (no good is known), yet no feasible world beats the
actual one, so it is not gratuitous (the skeptical theist's case). -/
theorem NOSEEUM_can : ∃ m : Model, Uv m → Gr m :=
  ⟨base godless, fun ⟨_, h, _⟩ => h.2.elim⟩
theorem NOSEEUM_cannot : ∃ m : Model, ¬(Uv m → Gr m) :=
  ⟨base godEvil, fun h => by
    obtain ⟨_, _, _, hb, _⟩ := h ⟨(), ⟨rfl, trivial⟩, fun g _ => g.elim⟩
    exact hb⟩

theorem EXPLAIN_can : ∃ m : Model, Ft m → Dg m ∨ Mv m :=
  ⟨base godless, fun h => h.elim⟩
theorem EXPLAIN_cannot : ∃ m : Model, ¬(Ft m → Dg m ∨ Mv m) :=
  ⟨{ base godless with ft := True }, fun h => by
    cases h trivial with
    | inl hd => exact hd.elim fun _ hb => hb
    | inr hv => exact hv.elim fun _ ⟨_, hne⟩ => hne rfl⟩

/-- The one being designed the universe. -/
def designed (th : Theism.Model) : Model := { base th with designs := fun _ => True }

theorem DESIGNGOD_can : ∃ m : Model, Dg m → Y m :=
  ⟨base beaten, fun _ => god_beaten⟩
theorem DESIGNGOD_cannot : ∃ m : Model, ¬(Dg m → Y m) :=
  ⟨designed godless, fun h => no_god (h ⟨(), trivial⟩)⟩

/-- Robust moral facts with one ground outside them (say, natural facts). -/
def grounded (th : Theism.Model) : Model :=
  { base th with tm := True, Ground := Unit, makesHold := fun _ => True }

theorem MORALGROUND_can : ∃ m : Model, T m → Y m ∨ Bm m :=
  ⟨base godless, fun h => h.elim⟩
theorem MORALGROUND_cannot : ∃ m : Model, ¬(T m → Y m ∨ Bm m) :=
  ⟨grounded godless, fun h => by
    cases h trivial with
    | inl hy => exact no_god hy
    | inr hb => exact hb.2 () trivial⟩

end TheoGod

namespace TheoWager

structure Model where
  e : Evidentialism.Model
  beliefGod : e.Att                 -- believing in God
  beliefGod_belief : e.belief beliefGod   -- meaning postulate: it is a belief
  evFor : Prop                      -- the evidence favours God's existence
  evAgainst : Prop                  -- the evidence favours God's nonexistence
  evBelieve : Nat                   -- expected value of believing
  evNot : Nat                       -- expected value of not believing

def Ee (m : Model) : Prop := Evidentialism.Ee m.e

/-- The evidence settles neither way whether God exists. -/
def Es (m : Model) : Prop := ¬ m.evFor ∧ ¬ m.evAgainst

/-- Believing has the larger expected value. -/
def Wa (m : Model) : Prop := m.evNot < m.evBelieve

/-- Some reason, epistemic or practical, makes believing in God rational. -/
def Bg (m : Model) : Prop := ∃ r, m.e.makesRational r m.beliefGod

/-- Reasons are `true` (practical) or `false` (epistemic); `rat r` says
whether r makes the one belief rational. -/
def ev (rat : Bool → Prop) : Evidentialism.Model where
  Reason := Bool
  Att := Unit
  practical := fun r => r = true
  belief := fun _ => True
  makesRational := fun r _ => rat r
  trustNotBiv := ()
  trust_belief := trivial

/-- The evidence leaves it open; expected values `b` (believe) and `n` (not). -/
def mk (rat : Bool → Prop) (b n : Nat) : Model where
  e := ev rat
  beliefGod := ()
  beliefGod_belief := trivial
  evFor := False
  evAgainst := False
  evBelieve := b
  evNot := n

theorem open_ (rat : Bool → Prop) (b n : Nat) : Es (mk rat b n) := ⟨id, id⟩

theorem WAGERVALUE_can : ∃ m : Model, Es m → Wa m :=
  ⟨mk (fun _ => False) 1 0, fun _ => Nat.zero_lt_one⟩
theorem WAGERVALUE_cannot : ∃ m : Model, ¬(Es m → Wa m) :=
  ⟨mk (fun _ => False) 0 0, fun h => Nat.lt_irrefl 0 (h (open_ _ _ _))⟩

theorem VALUERATIONAL_can : ∃ m : Model, Wa m → Bg m ∧ ¬Ee m :=
  ⟨mk (fun _ => True) 1 0, fun _ =>
    ⟨⟨true, trivial⟩, fun h => h true () trivial rfl trivial⟩⟩
theorem VALUERATIONAL_cannot : ∃ m : Model, ¬(Wa m → Bg m ∧ ¬Ee m) :=
  ⟨mk (fun _ => False) 1 0, fun h => (h Nat.zero_lt_one).1.elim fun _ hr => hr⟩

theorem WILLTOBELIEVE_can : ∃ m : Model, Es m → Bg m :=
  ⟨mk (fun _ => True) 0 0, fun _ => ⟨true, trivial⟩⟩
theorem WILLTOBELIEVE_cannot : ∃ m : Model, ¬(Es m → Bg m) :=
  ⟨mk (fun _ => False) 0 0, fun h => (h (open_ _ _ _)).elim fun _ hr => hr⟩

theorem EVIDENCEONLY_can : ∃ m : Model, Ee m ∧ Es m → ¬Bg m :=
  ⟨mk (fun _ => False) 0 0, fun _ ⟨_, hr⟩ => hr⟩
/-- Reformed epistemology: an epistemic reason that is not evidence about God
(proper basicality) makes the belief rational. -/
theorem EVIDENCEONLY_cannot : ∃ m : Model, ¬(Ee m ∧ Es m → ¬Bg m) :=
  ⟨mk (fun r => r = false) 0 0, fun h =>
    h ⟨fun _ _ _ hp hr => Bool.noConfusion (hp.symm.trans hr), open_ _ _ _⟩ ⟨false, rfl⟩⟩

end TheoWager

namespace TheoAnselm

structure Model where
  th : Theism.Model
  Thing : Type                      -- things that can be thought of
  greater : Thing → Thing → Prop    -- `greater x y`: x is greater than y
  inReality : Thing → Prop          -- x exists in reality, not only in thought
  understood : Thing → Prop         -- x exists in our understanding
  island : Thing → Prop

def Mb (m : Model) : Prop := Theism.Mb m.th

/-- We understand something than which nothing greater can be thought. -/
def Gg (m : Model) : Prop := ∃ g, m.understood g ∧ ∀ x, ¬ m.greater x g

/-- Whatever exists only in the understanding is surpassed by something
thinkable (its counterpart that also exists in reality). -/
def Eo (m : Model) : Prop := ∀ x, m.understood x ∧ ¬ m.inReality x → ∃ y, m.greater y x

/-- Some island exists in reality and no island is greater. -/
def Xi (m : Model) : Prop :=
  ∃ i, m.island i ∧ m.inReality i ∧ ∀ j, m.island j → ¬ m.greater j i

/-- Anselm's first step is valid on these definitions: something than which
nothing greater can be thought exists in reality. The contested step is the
bridge to maximal greatness (ANSELM). -/
theorem anselm_core (m : Model) (hg : Gg m) (he : Eo m) :
    ∃ g, m.inReality g ∧ ∀ x, ¬ m.greater x g := by
  obtain ⟨g, hu, hmax⟩ := hg
  refine ⟨g, Classical.byContradiction fun hr => ?_, hmax⟩
  obtain ⟨y, hy⟩ := he g ⟨hu, hr⟩
  exact hmax y hy

/-- One thing, understood and real, nothing greater; `isl`: it is an island;
`god`: Theism's being is God. -/
def one (god isl : Prop) : Model where
  th := theoBase god False (fun _ => True) (fun _ _ => False)
  Thing := Unit
  greater := fun _ _ => False
  inReality := fun _ => True
  understood := fun _ => True
  island := fun _ => isl

theorem gg_one (god isl : Prop) : Gg (one god isl) := ⟨(), trivial, fun _ h => h⟩
theorem eo_one (god isl : Prop) : Eo (one god isl) := fun _ ⟨_, h⟩ => (h trivial).elim

theorem ANSELM_can : ∃ m : Model, Gg m ∧ Eo m → Mb m :=
  ⟨one True False, fun _ => ⟨(), fun _ _ => ⟨trivial, trivial, trivial, trivial⟩⟩⟩
theorem ANSELM_cannot : ∃ m : Model, ¬(Gg m ∧ Eo m → Mb m) :=
  ⟨one False False, fun h => (h ⟨gg_one _ _, eo_one _ _⟩).elim fun _ hb =>
    (hb true trivial).1⟩

theorem ISLANDPARODY_can : ∃ m : Model, Gg m ∧ Eo m → Xi m :=
  ⟨one False True, fun _ => ⟨(), trivial, trivial, fun _ _ h => h⟩⟩
theorem ISLANDPARODY_cannot : ∃ m : Model, ¬(Gg m ∧ Eo m → Xi m) :=
  ⟨one False False, fun h => (h ⟨gg_one _ _, eo_one _ _⟩).elim fun _ ⟨hi, _⟩ => hi⟩

end TheoAnselm

namespace TheoGrounding

structure Model where
  mm : MiddleKnowledge.Model
  Ground : Type                     -- candidate grounds (wills, natures, laws, ...)
  grounds : Ground → Prop           -- g grounds the truth of the true counterfactuals

def Cc (m : Model) : Prop := MiddleKnowledge.Cc m.mm

/-- Something grounds the truth of the true counterfactuals of freedom. -/
def Gd (m : Model) : Prop := ∃ g, m.grounds g

/-- Two worlds, the right-doing one feasible; `c`: placed there, the creature
would do right; God knows nothing. -/
def mkm (c : Prop) : MiddleKnowledge.Model where
  C := MiddleKnowledge.two fun w => w = true
  freeRight := fun w => w = true
  freeWrong := fun w => w = false
  ccfRight := c
  ccfWrong := False
  knows := fun _ => False
  factive := fun _ h => h.elim
  right_binds := fun _ _ h => h
  wrong_binds := fun h => h.elim
  free_both := ⟨⟨true, rfl⟩, ⟨false, Bool.noConfusion⟩⟩

theorem GROUNDING_can : ∃ m : Model, Cc m → Gd m :=
  ⟨{ mm := mkm True, Ground := Unit, grounds := fun _ => True }, fun _ => ⟨(), trivial⟩⟩
/-- Molinism with brute counterfactuals: true, with no ground. -/
theorem GROUNDING_cannot : ∃ m : Model, ¬(Cc m → Gd m) :=
  ⟨{ mm := mkm True, Ground := Empty, grounds := fun _ => False }, fun h =>
    (h (.inl trivial)).elim fun g _ => g.elim⟩

end TheoGrounding
