/-!
# Metaphysics axioms, machine-checked (group D1)

Each namespace gives primitives (`Model`), the atlas atoms as definitions,
and one theorem per axiom whose statement is the axiom's formula.

Meaning postulates (hypothesis fields) are facts about the meaning of a
primitive, never the axiom itself. Each one has a comment.

Check: `lean Metaphysics.lean` (no output means every proof passed).
-/

/-! ## Fission and identity (ONEONE) -/

namespace Fission

/-- A fission case: an original person, two later people, and the people who
exist before the fission (multiple occupancy: more than one). -/
structure Model where
  Person : Type
  original : Person
  left : Person
  right : Person
  before : Person → Prop
  /-- Meaning postulate: fission produces two distinct later people. -/
  two : left ≠ right

/-- To survive as a later person, on the multiple-survival reading, is to be
identical with that person. -/
def SurvivesAs (m : Model) (x y : m.Person) : Prop := x = y

/-- On: in fission, exactly one person exists before the fission: the original. -/
def On (m : Model) : Prop := ∀ x, m.before x → x = m.original

/-- Ib: in fission, the original is identical to both later people. -/
def Ib (m : Model) : Prop :=
  SurvivesAs m m.original m.left ∧ SurvivesAs m m.original m.right

/-- Identity is symmetric and transitive, so the two later people would be one. -/
theorem ONEONE (m : Model) : ¬ Ib m :=
  fun ⟨hl, hr⟩ => m.two (hl.symm.trans hr)

end Fission

/-! ## What we are, and composition (ONEKIND, ANIMALCOMP, STATUECOMPOSITE)

The domain `Thing` is what exists, so "some X exists" is `∃ x, X x`. -/

namespace Mereology

structure Model where
  Thing : Type
  part : Thing → Thing → Prop      -- part y x: y is a part of x
  we : Thing                       -- what we are (we exist)
  human : Thing → Prop
  animal : Thing → Prop
  cell : Thing → Prop
  material : Thing → Prop
  thinks : Thing → Prop
  statue : Thing → Prop
  lump : Thing → Prop              -- a lump of clay
  /-- Meaning postulate: an animal is a material organism. -/
  animal_material : ∀ x, animal x → material x
  /-- Meaning postulate: an animal is many-celled (two distinct cells are parts). -/
  animal_cells : ∀ x, animal x →
    ∃ a b, cell a ∧ cell b ∧ a ≠ b ∧ part a x ∧ part b x
  /-- Meaning postulate: a lump of clay is made of at least two distinct bits. -/
  lump_bits : ∀ x, lump x → ∃ a b, a ≠ b ∧ part a x ∧ part b x

/-- y is a proper part of x: a part that is not the whole. -/
def ProperPart (m : Model) (y x : m.Thing) : Prop := m.part y x ∧ y ≠ x

/-- A composite object: an object with a proper part. -/
def Composite (m : Model) (x : m.Thing) : Prop := ∃ y, ProperPart m y x

/-- Oc: some composite objects exist. -/
def Oc (m : Model) : Prop := ∃ x, Composite m x

/-- Ab: we are human animals. -/
def Ab (m : Model) : Prop := m.human m.we ∧ m.animal m.we

/-- An immaterial soul: a thinking thing that is not material. -/
def Soul (m : Model) (x : m.Thing) : Prop := m.thinks x ∧ ¬ m.material x

/-- So: we are immaterial souls. -/
def So (m : Model) : Prop := Soul m m.we

/-- Se: the statue and the lump of clay both exist. -/
def Se (m : Model) : Prop := (∃ s, m.statue s) ∧ (∃ l, m.lump l)

theorem ONEKIND (m : Model) : ¬ (Ab m ∧ So m) :=
  fun ⟨⟨_, ha⟩, ⟨_, himm⟩⟩ => himm (m.animal_material _ ha)

/-- Two distinct parts: at most one of them is the whole, so the other is a
proper part. -/
theorem composite_of_two (m : Model) (x a b : m.Thing) (hab : a ≠ b)
    (ha : m.part a x) (hb : m.part b x) : Composite m x :=
  (Classical.em (a = x)).elim
    (fun hx => ⟨b, hb, fun hbx => hab (hx.trans hbx.symm)⟩)
    (fun hx => ⟨a, ha, hx⟩)

theorem ANIMALCOMP (m : Model) : Ab m → Oc m := fun ⟨_, ha⟩ =>
  let ⟨a, b, _, _, hab, hpa, hpb⟩ := m.animal_cells _ ha
  ⟨m.we, composite_of_two m _ a b hab hpa hpb⟩

theorem STATUECOMPOSITE (m : Model) : Se m → Oc m := fun ⟨_, ⟨l, hl⟩⟩ =>
  let ⟨a, b, hab, hpa, hpb⟩ := m.lump_bits l hl
  ⟨l, composite_of_two m l a b hab hpa hpb⟩

/-- Natural numbers: every thing is a part of every thing; 0 is we, a
material human animal. -/
def animalModel : Model where
  Thing := Nat
  part := fun _ _ => True
  we := 0
  human := fun _ => True
  animal := fun _ => True
  cell := fun _ => True
  material := fun _ => True
  thinks := fun _ => True
  statue := fun _ => True
  lump := fun _ => True
  animal_material := fun _ _ => trivial
  animal_cells := fun _ _ => ⟨0, 1, trivial, trivial, Nat.zero_ne_one, trivial, trivial⟩
  lump_bits := fun _ _ => ⟨0, 1, Nat.zero_ne_one, trivial, trivial⟩

/-- One immaterial thinking thing, no animals and no lumps. -/
def soulModel : Model where
  Thing := Unit
  part := fun _ _ => True
  we := ()
  human := fun _ => False
  animal := fun _ => False
  cell := fun _ => False
  material := fun _ => False
  thinks := fun _ => True
  statue := fun _ => False
  lump := fun _ => False
  animal_material := fun _ h => h
  animal_cells := fun _ h => h.elim
  lump_bits := fun _ h => h.elim

theorem oc_animalModel : Oc animalModel := ⟨(0 : Nat), (1 : Nat), trivial, Nat.one_ne_zero⟩

theorem ab_animalModel : Ab animalModel := ⟨trivial, trivial⟩

theorem ONEKIND_atoms : (∃ m : Model, Ab m) ∧ (∃ m : Model, So m) :=
  ⟨⟨_, ab_animalModel⟩, ⟨soulModel, trivial, fun h => h⟩⟩

theorem ANIMALCOMP_atoms : (∃ m : Model, Ab m) ∧ (∃ m : Model, Oc m) :=
  ⟨⟨_, ab_animalModel⟩, ⟨_, oc_animalModel⟩⟩

theorem STATUECOMPOSITE_atoms : (∃ m : Model, Oc m) ∧ (∃ m : Model, Se m) :=
  ⟨⟨_, oc_animalModel⟩, ⟨animalModel, ⟨(0 : Nat), trivial⟩, ⟨(0 : Nat), trivial⟩⟩⟩

end Mereology

/-! ## Laws of nature (RIVALS) -/

namespace Laws

/-- Two bare primitives about the laws of nature. -/
structure Model where
  summarize : Prop   -- the laws summarize what happens
  govern : Prop      -- the laws govern what happens

/-- Hl: laws only summarize what happens and do not govern it. -/
def Hl (m : Model) : Prop := m.summarize ∧ ¬ m.govern

/-- Gv: laws govern what happens. -/
def Gv (m : Model) : Prop := m.govern

theorem RIVALS (m : Model) : ¬ (Hl m ∧ Gv m) := fun ⟨⟨_, hng⟩, hg⟩ => hng hg

theorem RIVALS_atoms : (∃ m : Model, Gv m) ∧ (∃ m : Model, Hl m) :=
  ⟨⟨⟨False, True⟩, trivial⟩, ⟨⟨True, False⟩, trivial, fun h => h⟩⟩

end Laws

/-! ## Causation (PREEMPTFAIL) -/

namespace Causation

structure Model where
  World : Type
  Event : Type
  occurs : Event → World → Prop
  causes : Event → Event → Prop
  preemption : Event → Event → Prop  -- c, e form a preemption case
  /-- The closest world in which the event does not occur. -/
  without : Event → World
  /-- e depends on c in the wide sense: on c's occurring or how, in some cases
  with some other facts kept the same. -/
  differsUnder : Event → Event → Prop
  /-- Meaning postulate: simple dependence (no fact kept the same) is a case of
  dependence in the wide sense. -/
  simple_under : ∀ c e, ¬ occurs e (without c) → differsUnder c e

/-- c makes a counterfactual difference to e: had c not occurred, e would
not have occurred. -/
def MakesDifference (m : Model) (c e : m.Event) : Prop :=
  ¬ m.occurs e (m.without c)

/-- Cf: causation is simple counterfactual dependence. -/
def Cf (m : Model) : Prop := ∀ c e, m.causes c e ↔ MakesDifference m c e

/-- Pe: in preemption cases, causes need not make a difference. -/
def Pe (m : Model) : Prop :=
  ∃ c e, m.preemption c e ∧ m.causes c e ∧ ¬ MakesDifference m c e

/-- Ww: causation is difference-making: every cause makes a difference to its
effect in the wide sense. -/
def Ww (m : Model) : Prop := ∀ c e, m.causes c e → m.differsUnder c e

theorem SIMPLEISDIFF (m : Model) : Cf m → Ww m :=
  fun h c e hc => m.simple_under c e ((h c e).1 hc)

theorem PREEMPTFAIL (m : Model) : Pe m → ¬ Cf m :=
  fun ⟨c, e, _, hc, hnd⟩ hcf => hnd ((hcf c e).1 hc)

/-- One event that causes itself and still occurs without itself. -/
def preemptModel : Model where
  World := Unit
  Event := Unit
  occurs := fun _ _ => True
  causes := fun _ _ => True
  preemption := fun _ _ => True
  without := fun _ => ()
  differsUnder := fun _ _ => True
  simple_under := fun _ _ _ => trivial

/-- One event that causes itself and does not occur without itself. -/
def differenceModel : Model where
  World := Unit
  Event := Unit
  occurs := fun _ _ => False
  causes := fun _ _ => True
  preemption := fun _ _ => False
  without := fun _ => ()
  differsUnder := fun _ _ => True
  simple_under := fun _ _ _ => trivial

theorem PREEMPTFAIL_atoms : (∃ m : Model, Cf m) ∧ (∃ m : Model, Pe m) :=
  ⟨⟨differenceModel, fun _ _ => ⟨fun _ h => h, fun _ => trivial⟩⟩,
   ⟨preemptModel, (), (), trivial, trivial, fun h => h trivial⟩⟩

theorem SIMPLEISDIFF_atoms : (∃ m : Model, Cf m) ∧ (∃ m : Model, Ww m) :=
  ⟨⟨differenceModel, fun _ _ => ⟨fun _ h => h, fun _ => trivial⟩⟩,
   ⟨differenceModel, fun _ _ _ => trivial⟩⟩

end Causation

/-! ## Time (PRESENTNOTETERNAL)

The domain `Thing` is everything there is, in the widest sense; `exists_`
says which things exist simpliciter (presentists and eternalists disagree). -/

namespace Time

structure Model where
  Thing : Type
  Time : Type
  before : Time → Time → Prop
  now : Time
  when : Thing → Time          -- the time a thing is located at
  exists_ : Thing → Prop
  /-- Meaning postulate: no time is before itself. -/
  irrefl : ∀ t, ¬ before t t

def Present (m : Model) (x : m.Thing) : Prop := m.when x = m.now

def Future (m : Model) (x : m.Thing) : Prop := m.before m.now (m.when x)

/-- Pz: only the present exists (presentism). -/
def Pz (m : Model) : Prop := ∀ x, m.exists_ x → Present m x

/-- Et: the future is as real as the present: future things exist. -/
def Et (m : Model) : Prop := ∃ x, Future m x ∧ m.exists_ x

theorem PRESENTNOTETERNAL (m : Model) : Pz m → ¬ Et m :=
  fun hp ⟨x, hf, he⟩ => m.irrefl m.now (by
    have h : m.when x = m.now := hp x he
    unfold Future at hf
    rw [h] at hf
    exact hf)

/-- Times are naturals; the one thing is at time 1 and exists. -/
def eternalModel : Model where
  Thing := Unit
  Time := Nat
  before := fun a b => a < b
  now := 0
  when := fun _ => 1
  exists_ := fun _ => True
  irrefl := Nat.lt_irrefl

/-- One time, one present thing that exists. -/
def presentModel : Model where
  Thing := Unit
  Time := Unit
  before := fun _ _ => False
  now := ()
  when := fun _ => ()
  exists_ := fun _ => True
  irrefl := fun _ h => h

theorem PRESENTNOTETERNAL_atoms : (∃ m : Model, Et m) ∧ (∃ m : Model, Pz m) :=
  ⟨⟨eternalModel, (), Nat.zero_lt_one, trivial⟩, ⟨presentModel, fun _ _ => rfl⟩⟩

end Time

/-! ## Universals (NOWHERE) -/

namespace Universals

structure Model where
  Entity : Type                         -- everything that exists
  Place : Type                          -- places-at-times
  universal : Entity → Prop
  instantiates : Entity → Entity → Prop -- instantiates x u
  at_ : Entity → Place → Prop           -- a particular is at a place-time

/-- A universal is located only where and when its instances are: it has no
location of its own. -/
def LocatedU (m : Model) (u : m.Entity) (p : m.Place) : Prop :=
  ∃ x, m.instantiates x u ∧ m.at_ x p

/-- Transcendent: a universal in no place and at no time. -/
def Transcendent (m : Model) (u : m.Entity) : Prop :=
  m.universal u ∧ ∀ p, ¬ LocatedU m u p

/-- Uu: some universals have no instances. -/
def Uu (m : Model) : Prop := ∃ u, m.universal u ∧ ∀ x, ¬ m.instantiates x u

/-- Ub: transcendent universals exist. -/
def Ub (m : Model) : Prop := ∃ u, Transcendent m u

theorem NOWHERE (m : Model) : Uu m → Ub m :=
  fun ⟨u, hu, hn⟩ => ⟨u, hu, fun _ ⟨x, hx, _⟩ => hn x hx⟩

/-- One universal that nothing instantiates. -/
def bareModel : Model where
  Entity := Unit
  Place := Unit
  universal := fun _ => True
  instantiates := fun _ _ => False
  at_ := fun _ _ => True

theorem NOWHERE_atoms : (∃ m : Model, Ub m) ∧ (∃ m : Model, Uu m) :=
  ⟨⟨bareModel, (), trivial, fun _ ⟨_, hx, _⟩ => hx⟩, ⟨bareModel, (), trivial, fun _ h => h⟩⟩

end Universals

/-! ## Quantum measurement (MEASUREMENTPROBLEM)

Minimal linear model. A joint state of system and device is a vector of
amplitudes indexed by outcomes (`Nat → Nat`, a toy with natural-number
amplitudes; sums are pointwise). `pointer o` is the basis state in which
the device shows outcome o. The measurement starts in the superposition
`up + down` of two system states that the device registers. -/

namespace Quantum

def State := Nat → Nat

def add (a b : State) : State := fun i => a i + b i

/-- The basis state in which the device shows outcome o. -/
def pointer (o : Nat) : State := fun i => if i = o then 1 else 0

structure Model where
  evolve : State → State        -- the dynamics over the measurement
  up : State
  down : State
  oUp : Nat
  oDown : Nat
  shows : Nat → Prop            -- after the measurement the device shows o
  /-- Meaning postulate: a measurement registers up as oUp and down as oDown. -/
  registers : evolve up = pointer oUp ∧ evolve down = pointer oDown

/-- Lq: the wave function always changes by the linear dynamics. -/
def Lq (m : Model) : Prop := ∀ a b, m.evolve (add a b) = add (m.evolve a) (m.evolve b)

/-- Wq: the wave function describes all physical properties: the device shows
o exactly when its final state is the o pointer state. -/
def Wq (m : Model) : Prop := ∀ o, m.shows o ↔ m.evolve (add m.up m.down) = pointer o

/-- Dq: the measurement has a single determinate outcome. -/
def Dq (m : Model) : Prop := ∃ o, m.shows o ∧ ∀ o', m.shows o' → o' = o

/-- A sum of two pointer states is not a pointer state. -/
theorem sum_not_pointer (a b c : Nat) : add (pointer a) (pointer b) ≠ pointer c := by
  intro h
  have hc := congrFun h c
  have ha := congrFun h a
  have hb := congrFun h b
  simp only [add, pointer] at hc ha hb
  by_cases hac : a = c <;> by_cases hbc : b = c <;> simp_all

theorem MEASUREMENTPROBLEM (m : Model) : ¬ (Wq m ∧ Lq m ∧ Dq m) :=
  fun ⟨hw, hl, ⟨o, hs, _⟩⟩ => by
    have h := (hw o).1 hs
    rw [hl, m.registers.1, m.registers.2] at h
    exact sum_not_pointer _ _ _ h

/-- Identity dynamics; the device shows outcome 0. -/
def linearModel : Model where
  evolve := fun s => s
  up := pointer 0
  down := pointer 1
  oUp := 0
  oDown := 1
  shows := fun o => o = 0
  registers := ⟨rfl, rfl⟩

/-- Identity dynamics; the device shows what the final state is a pointer to. -/
def waveModel : Model where
  evolve := fun s => s
  up := pointer 0
  down := pointer 1
  oUp := 0
  oDown := 1
  shows := fun o => add (pointer 0) (pointer 1) = pointer o
  registers := ⟨rfl, rfl⟩

theorem MEASUREMENTPROBLEM_atoms :
    (∃ m : Model, Dq m) ∧ (∃ m : Model, Lq m) ∧ (∃ m : Model, Wq m) :=
  ⟨⟨linearModel, 0, rfl, fun _ h => h⟩, ⟨linearModel, fun _ _ => rfl⟩,
   ⟨waveModel, fun _ => Iff.rfl⟩⟩

end Quantum

/-! ## Set-theoretic universes (UNIVERSEDETERMINATE) -/

namespace Sets

structure Model where
  Universe : Type               -- candidate universes of sets
  exists_ : Universe → Prop     -- which universes of sets exist
  ch : Universe → Prop          -- the continuum hypothesis holds in it

/-- Uw: exactly one universe of sets exists. -/
def Uw (m : Model) : Prop := ∃ v, m.exists_ v ∧ ∀ w, m.exists_ w → w = v

/-- Determinately true: true in every universe of sets that exists. -/
def Determinately (m : Model) (p : m.Universe → Prop) : Prop :=
  ∀ v, m.exists_ v → p v

/-- Cz: CH is either determinately true or determinately false. -/
def Cz (m : Model) : Prop :=
  Determinately m m.ch ∨ Determinately m (fun v => ¬ m.ch v)

theorem UNIVERSEDETERMINATE (m : Model) : Uw m → Cz m := fun ⟨v, _, huniq⟩ =>
  (Classical.em (m.ch v)).elim
    (fun h => Or.inl fun w hw => huniq w hw ▸ h)
    (fun h => Or.inr fun w hw => huniq w hw ▸ h)

/-- One universe of sets, in which CH holds. -/
def oneUniverse : Model where
  Universe := Unit
  exists_ := fun _ => True
  ch := fun _ => True

theorem UNIVERSEDETERMINATE_atoms : (∃ m : Model, Cz m) ∧ (∃ m : Model, Uw m) :=
  ⟨⟨oneUniverse, Or.inl fun _ _ => trivial⟩, ⟨oneUniverse, (), trivial, fun _ _ => rfl⟩⟩

end Sets
