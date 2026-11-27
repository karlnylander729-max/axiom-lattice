/-!
# Experience: qualia, perception, belief, machine minds, aesthetics,
# causal knowledge, levels, survival

Formula-checked proofs (see leancheck.py) for the C_Experience axioms.
Each namespace has `structure Model` (primitives), one `def` per atlas atom,
and one theorem per axiom, named by the axiom id.

Modal note: where an atom says "could" or "possible", the model's domain
is read as the possible items (states, systems). Actual and possible are
not split.

Check: `lean Experience.lean` (no output means every proof passed).
-/

/-! ## Qualia: phenomenal character, content, phenomenal consciousness -/

namespace Qualia

structure Model where
  State : Type                  -- mental states (experiences among them)
  Content : Type                -- what a state represents
  Char : Type                   -- phenomenal characters
  content : State → Content
  char : State → Option Char    -- `none`: the state has no phenomenal character
  inhabited : Nonempty State    -- postulate: there are mental states

/-- Q: phenomenal consciousness exists: some state has a phenomenal character. -/
def Q (m : Model) : Prop := ∃ s c, m.char s = some c

/-- Rh: phenomenal character is fixed by what a state represents: states with
the same content have the same character. -/
def Rh (m : Model) : Prop :=
  ∀ s t, m.content s = m.content t → m.char s = m.char t

/-- Iv: two states represent the same thing and have different phenomenal
characters (inverted spectrum). -/
def Iv (m : Model) : Prop :=
  ∃ s t c d, m.content s = m.content t ∧ m.char s = some c ∧ m.char t = some d ∧ c ≠ d

/-- Pg: the content of each state is fixed by phenomenal consciousness: each
state has a phenomenal character, and any state with that character has
the same content. -/
def Pg (m : Model) : Prop :=
  ∀ s, ∃ c, m.char s = some c ∧ ∀ t, m.char t = some c → m.content t = m.content s

theorem INVERTEDQUALIA (m : Model) : Iv m → ¬ Rh m := by
  intro ⟨s, t, c, d, hst, hs, ht, hne⟩ hr
  have h := hr s t hst
  rw [hs, ht] at h
  exact hne (Option.some.inj h)

/-- Two states with one content and two characters. -/
def invModel : Model where
  State := Bool
  Content := Unit
  Char := Bool
  content := fun _ => ()
  char := fun s => some s
  inhabited := ⟨true⟩

/-- One state with one character. -/
def oneModel : Model where
  State := Unit
  Content := Unit
  Char := Unit
  content := fun _ => ()
  char := fun _ => some ()
  inhabited := ⟨()⟩

theorem INVERTEDQUALIA_atoms : (∃ m : Model, Iv m) ∧ (∃ m : Model, Rh m) :=
  ⟨⟨invModel, true, false, true, false, rfl, rfl, rfl, Bool.noConfusion⟩,
   ⟨oneModel, fun _ _ _ => rfl⟩⟩

theorem INVERTEDNEEDSQ (m : Model) : Iv m → Q m := by
  intro ⟨s, _, c, _, _, hs, _, _⟩
  exact ⟨s, c, hs⟩

theorem PHENOMENALNEEDSQ (m : Model) : Pg m → Q m := by
  intro hp
  obtain ⟨s⟩ := m.inhabited
  obtain ⟨c, hc, _⟩ := hp s
  exact ⟨s, c, hc⟩

theorem PHENOMENALNEEDSQ_atoms : (∃ m : Model, Pg m) ∧ (∃ m : Model, Q m) :=
  ⟨⟨oneModel, fun _ => ⟨(), rfl, fun _ _ => rfl⟩⟩, ⟨oneModel, (), (), rfl⟩⟩

end Qualia

/-! ## Perception: naive realism and sense data -/

namespace Perception

structure Model where
  Exp : Type                    -- perceptual experiences
  Obj : Type                    -- objects of awareness
  veridical : Exp → Prop
  perceives : Exp → Obj → Prop  -- o is a perceived object of e
  partOf : Obj → Exp → Prop     -- o partly makes up e
  direct : Exp → Obj → Prop     -- in e we are directly conscious of o
  mindDep : Obj → Prop          -- o depends on a mind
  /-- Postulate: some veridical perception occurs, with a perceived object. -/
  someVeridical : ∃ e o, veridical e ∧ perceives e o
  /-- Postulate: what veridical perception perceives is mind-independent. -/
  perceivedIndep : ∀ e o, veridical e → perceives e o → ¬ mindDep o
  /-- Postulate: what partly makes up an experience is directly presented in it. -/
  partDirect : ∀ e o, partOf o e → direct e o

/-- Nk: in veridical perception, the perceived objects partly make up the experience. -/
def Nk (m : Model) : Prop :=
  ∀ e o, m.veridical e → m.perceives e o → m.partOf o e

/-- Sj: in every experience, what we are directly conscious of is mind-dependent. -/
def Sj (m : Model) : Prop := ∀ e o, m.direct e o → m.mindDep o

theorem NAIVENOSENSEDATA (m : Model) : Nk m → ¬ Sj m := by
  intro hn hs
  obtain ⟨e, o, hv, hp⟩ := m.someVeridical
  exact m.perceivedIndep e o hv hp (hs e o (m.partDirect e o (hn e o hv hp)))

/-- Veridical perception of a mind-independent object that is part of the experience. -/
def naiveModel : Model where
  Exp := Unit
  Obj := Unit
  veridical := fun _ => True
  perceives := fun _ _ => True
  partOf := fun _ _ => True
  direct := fun _ _ => True
  mindDep := fun _ => False
  someVeridical := ⟨(), (), trivial, trivial⟩
  perceivedIndep := fun _ _ _ _ h => h
  partDirect := fun _ _ _ => trivial

/-- Veridical perception with nothing directly presented. -/
def senseModel : Model where
  Exp := Unit
  Obj := Unit
  veridical := fun _ => True
  perceives := fun _ _ => True
  partOf := fun _ _ => False
  direct := fun _ _ => False
  mindDep := fun _ => False
  someVeridical := ⟨(), (), trivial, trivial⟩
  perceivedIndep := fun _ _ _ _ h => h
  partDirect := fun _ _ h => h

theorem NAIVENOSENSEDATA_atoms : (∃ m : Model, Nk m) ∧ (∃ m : Model, Sj m) :=
  ⟨⟨naiveModel, fun _ _ _ _ => trivial⟩, ⟨senseModel, fun _ _ h => h⟩⟩

end Perception

/-! ## Belief and stored representation -/

namespace Belief

structure Model where
  Sys : Type                    -- possible systems
  Content : Type
  believes : Sys → Content → Prop
  stores : Sys → Content → Prop -- s stores an internal representation with content c
  chess : Sys                   -- the chess program
  queenEarly : Content          -- "I ought to move my queen out early"

/-- Rk: to have a belief is to store a representation with that content. -/
def Rk (m : Model) : Prop := ∀ s c, m.believes s c ↔ m.stores s c

/-- Nx: the chess program believes it ought to move its queen out early, and
stores no representation with that content. -/
def Nx (m : Model) : Prop := m.believes m.chess m.queenEarly ∧ ¬ m.stores m.chess m.queenEarly

theorem CHESSREPRESENT (m : Model) : Nx m → ¬ Rk m :=
  fun ⟨hb, hs⟩ hr => hs ((hr _ _).1 hb)

/-- The chess program believes without storing. -/
def chessModel : Model where
  Sys := Unit
  Content := Unit
  believes := fun _ _ => True
  stores := fun _ _ => False
  chess := ()
  queenEarly := ()

/-- Nothing believes and nothing stores. -/
def emptyModel : Model where
  Sys := Unit
  Content := Unit
  believes := fun _ _ => False
  stores := fun _ _ => False
  chess := ()
  queenEarly := ()

theorem CHESSREPRESENT_atoms : (∃ m : Model, Nx m) ∧ (∃ m : Model, Rk m) :=
  ⟨⟨chessModel, trivial, fun h => h⟩, ⟨emptyModel, fun _ _ => Iff.rfl⟩⟩

end Belief

/-! ## Machine consciousness: functionalism, organizational invariance, IIT -/

namespace Machine

structure Model where
  Sys : Type                    -- (nomologically) possible systems
  MState : Type                 -- mental state types
  Role : Type                   -- functional roles
  Org : Type                    -- fine-grained functional organizations
  Prog : Type                   -- programs
  has : Sys → MState → Prop
  consciousness : MState        -- the mental state of being conscious
  plays : Sys → Role → Prop     -- s realizes role r
  org : Sys → Org
  computer : Sys → Prop         -- digital computer
  brain : Sys → Prop            -- human brain
  program : Sys → Prog
  integrated : Sys → Prop       -- has (more than almost no) integrated information
  /-- Postulate: fine-grained functional organization fixes which roles a system realizes. -/
  orgRoles : ∀ s t r, org s = org t → (plays s r ↔ plays t r)
  /-- Postulate: a digital computer's functional organization is fixed by its program. -/
  progOrg : ∀ s t, computer s → computer t → program s = program t → org s = org t
  /-- Postulate: human brains are conscious beings. -/
  brainConscious : ∀ b, brain b → has b consciousness

def conscious (m : Model) (s : m.Sys) : Prop := m.has s m.consciousness

/-- Fn: mental states are functional roles: each mental state is a role, and
to have the state is to realize the role. -/
def Fn (m : Model) : Prop :=
  ∃ roleOf : m.MState → m.Role, ∀ s M, m.has s M ↔ m.plays s (roleOf M)

/-- Og: any system with the same organization as a conscious being is conscious. -/
def Og (m : Model) : Prop :=
  ∀ s t, conscious m s → m.org t = m.org s → conscious m t

/-- Bs: some possible computer has the same organization as a human brain. -/
def Bs (m : Model) : Prop := ∃ c b, m.computer c ∧ m.brain b ∧ m.org c = m.org b

/-- Kd: some possible computer is conscious by running its program: it is
conscious, and every computer that runs the same program is conscious. -/
def Kd (m : Model) : Prop :=
  ∃ c, m.computer c ∧ conscious m c ∧
    ∀ t, m.computer t → m.program t = m.program c → conscious m t

/-- Iu: a system is conscious exactly when it has integrated information. -/
def Iu (m : Model) : Prop := ∀ s, conscious m s ↔ m.integrated s

/-- Di: a digital computer, running any program, has almost no integrated information. -/
def Di (m : Model) : Prop := ∀ s, m.computer s → ¬ m.integrated s

theorem FUNCTIONALORGANIZATION (m : Model) : Fn m → Og m := by
  intro ⟨roleOf, h⟩ s t hs hts
  exact (h t _).2 ((m.orgRoles t s _ hts).2 ((h s _).1 hs))

theorem ORGANIZEDCOMPUTER (m : Model) : Og m ∧ Bs m → Kd m := by
  intro ⟨hog, c, b, hc, hb, hcb⟩
  have hcc : conscious m c := hog b c (m.brainConscious b hb) hcb
  exact ⟨c, hc, hcc, fun t ht hp => hog c t hcc (m.progOrg t c ht hc hp)⟩

theorem IITCOMPUTER (m : Model) : Iu m ∧ Di m → ¬ Kd m := by
  intro ⟨hiu, hdi⟩ ⟨c, hc, hcc, _⟩
  exact hdi c hc ((hiu c).1 hcc)

/-- One system: a conscious computer with a brain's organization. -/
def consciousModel : Model where
  Sys := Unit
  MState := Unit
  Role := Unit
  Org := Unit
  Prog := Unit
  has := fun _ _ => True
  consciousness := ()
  plays := fun _ _ => True
  org := fun _ => ()
  computer := fun _ => True
  brain := fun _ => True
  program := fun _ => ()
  integrated := fun _ => True
  orgRoles := fun _ _ _ _ => Iff.rfl
  progOrg := fun _ _ _ _ _ => rfl
  brainConscious := fun _ _ => trivial

/-- One system: a computer with no integrated information. -/
def lowPhiModel : Model where
  Sys := Unit
  MState := Unit
  Role := Unit
  Org := Unit
  Prog := Unit
  has := fun _ _ => True
  consciousness := ()
  plays := fun _ _ => True
  org := fun _ => ()
  computer := fun _ => True
  brain := fun _ => True
  program := fun _ => ()
  integrated := fun _ => False
  orgRoles := fun _ _ _ _ => Iff.rfl
  progOrg := fun _ _ _ _ _ => rfl
  brainConscious := fun _ _ => trivial

theorem bs_consciousModel : Bs consciousModel := ⟨(), (), trivial, trivial, rfl⟩

theorem kd_consciousModel : Kd consciousModel := ⟨(), trivial, trivial, fun _ _ _ => trivial⟩

theorem og_consciousModel : Og consciousModel := fun _ _ _ _ => trivial

theorem ORGANIZEDCOMPUTER_atoms :
    (∃ m : Model, Bs m) ∧ (∃ m : Model, Kd m) ∧ (∃ m : Model, Og m) :=
  ⟨⟨_, bs_consciousModel⟩, ⟨_, kd_consciousModel⟩, ⟨_, og_consciousModel⟩⟩

theorem IITCOMPUTER_atoms :
    (∃ m : Model, Di m) ∧ (∃ m : Model, Iu m) ∧ (∃ m : Model, Kd m) :=
  ⟨⟨lowPhiModel, fun _ _ h => h⟩, ⟨consciousModel, fun _ => Iff.rfl⟩, ⟨_, kd_consciousModel⟩⟩

theorem FUNCTIONALORGANIZATION_atoms : (∃ m : Model, Fn m) ∧ (∃ m : Model, Og m) :=
  ⟨⟨consciousModel, fun _ => (), fun _ _ => Iff.rfl⟩, ⟨consciousModel, fun _ _ _ _ => trivial⟩⟩

end Machine

/-! ## Aesthetic experience -/

namespace Aesthetic

structure Model where
  Exp : Type
  aesthetic : Exp → Prop
  pleasant : Exp → Prop
  painful : Exp → Prop
  forOwnSake : Exp → Prop       -- attends to an object for its own sake
  toForm : Exp → Prop           -- attends to an object's form and sensible qualities
  perceivesSensible : Exp → Prop -- includes perception of sensible qualities

/-- Ae: aesthetic experience is pleasure taken in attending to an object for
its own sake: every aesthetic experience is pleasant and attends for its own sake. -/
def Ae (m : Model) : Prop := ∀ e, m.aesthetic e → m.pleasant e ∧ m.forOwnSake e

/-- Tb: some aesthetic experience is painful and not pleasant. -/
def Tb (m : Model) : Prop := ∃ e, m.aesthetic e ∧ m.painful e ∧ ¬ m.pleasant e

/-- Av: aesthetic experience is perceptual attention to form and sensible
qualities: it perceives sensible qualities and attends to form. -/
def Av (m : Model) : Prop := ∀ e, m.aesthetic e → m.perceivesSensible e ∧ m.toForm e

/-- Lj: some aesthetic experience includes no perception of sensible qualities. -/
def Lj (m : Model) : Prop := ∃ e, m.aesthetic e ∧ ¬ m.perceivesSensible e

theorem TRAGEDYPLEASURE (m : Model) : Ae m → ¬ Tb m :=
  fun ha ⟨e, he, _, hnp⟩ => hnp (ha e he).1

/-- One pleasant aesthetic experience of form, for its own sake. -/
def pleasantModel : Model where
  Exp := Unit
  aesthetic := fun _ => True
  pleasant := fun _ => True
  painful := fun _ => False
  forOwnSake := fun _ => True
  toForm := fun _ => True
  perceivesSensible := fun _ => True

/-- One painful aesthetic experience with no sensible perception. -/
def painfulModel : Model where
  Exp := Unit
  aesthetic := fun _ => True
  pleasant := fun _ => False
  painful := fun _ => True
  forOwnSake := fun _ => True
  toForm := fun _ => True
  perceivesSensible := fun _ => False

theorem TRAGEDYPLEASURE_atoms : (∃ m : Model, Ae m) ∧ (∃ m : Model, Tb m) :=
  ⟨⟨pleasantModel, fun _ _ => ⟨trivial, trivial⟩⟩, ⟨painfulModel, (), trivial, trivial, fun h => h⟩⟩

theorem LITERATUREPERCEPTION (m : Model) : Av m → ¬ Lj m :=
  fun ha ⟨e, he, hnp⟩ => hnp (ha e he).1

theorem LITERATUREPERCEPTION_atoms : (∃ m : Model, Av m) ∧ (∃ m : Model, Lj m) :=
  ⟨⟨pleasantModel, fun _ _ => ⟨trivial, trivial⟩⟩, ⟨painfulModel, (), trivial, fun h => h⟩⟩

end Aesthetic

/-! ## Knowledge of necessary connection -/

namespace Necessity

structure Model where
  Thought : Type                -- contents one may know
  Concept : Type
  knowable : Thought → Prop     -- we can know it
  involves : Thought → Concept → Prop
  haveIdea : Concept → Prop     -- we have an idea (concept) of it
  causesNecessitate : Thought   -- "causes necessitate their effects"
  necConnection : Concept       -- necessary connection as a feature of causes and effects
  /-- Postulate: to be able to know a content, one must have its concepts. -/
  knowNeedsConcepts : ∀ t c, knowable t → involves t c → haveIdea c
  /-- Postulate: "causes necessitate effects" involves necessary connection as
  a feature of causes and effects themselves. -/
  contentInvolves : involves causesNecessitate necConnection

/-- Kk: we can know that causes necessitate their effects. -/
def Kk (m : Model) : Prop := m.knowable m.causesNecessitate

/-- Id: we have an idea of necessary connection as a feature of causes and effects. -/
def Id (m : Model) : Prop := m.haveIdea m.necConnection

theorem KNOWNEEDSIDEA (m : Model) : Kk m → Id m :=
  fun hk => m.knowNeedsConcepts _ _ hk m.contentInvolves

/-- Everything is knowable, involved and conceived. -/
def fullModel : Model where
  Thought := Unit
  Concept := Unit
  knowable := fun _ => True
  involves := fun _ _ => True
  haveIdea := fun _ => True
  causesNecessitate := ()
  necConnection := ()
  knowNeedsConcepts := fun _ _ _ _ => trivial
  contentInvolves := trivial

theorem KNOWNEEDSIDEA_atoms : (∃ m : Model, Id m) ∧ (∃ m : Model, Kk m) :=
  ⟨⟨fullModel, trivial⟩, ⟨fullModel, trivial⟩⟩

end Necessity

/-! ## Levels: identity and multiple realization -/

namespace Levels

structure Model where
  Sys : Type
  Property : Type
  higher : Property → Prop
  lower : Property → Prop
  realizes : Sys → Property → Property → Prop  -- in s, L realizes H
  /-- Postulate: realization is an inter-level relation: what a lower-level
  property realizes is not itself a lower-level property. -/
  realizesUp : ∀ s L H, realizes s L H → lower L → ¬ lower H

/-- Vd: higher-level properties are lower-level properties (identity). -/
def Vd (m : Model) : Prop := ∀ H, m.higher H → ∃ L, m.lower L ∧ H = L

/-- Ms: some higher-level property is realized by different lower-level
properties in different systems. -/
def Ms (m : Model) : Prop :=
  ∃ H L₁ L₂ s₁ s₂, m.higher H ∧ m.lower L₁ ∧ m.lower L₂ ∧ L₁ ≠ L₂ ∧
    m.realizes s₁ L₁ H ∧ m.realizes s₂ L₂ H

theorem IDENTITYREDUCES (m : Model) : Vd m → ¬ Ms m := by
  intro hv ⟨H, L₁, _, s₁, _, hH, hL₁, _, _, hr₁, _⟩
  obtain ⟨L, hL, hHL⟩ := hv H hH
  exact m.realizesUp s₁ L₁ H hr₁ hL₁ (hHL ▸ hL)

end Levels

/-! ## Survival: the psychological criterion and teletransportation -/

namespace Survival

structure Model where
  Ent : Type                    -- persons and person-candidates at times
  samePerson : Ent → Ent → Prop -- y is (the survivor of) x
  contPsych : Ent → Ent → Prop  -- y is psychologically continuous with x
  scanned : Ent                 -- the person the teletransporter scans
  replica : Ent                 -- the replica it builds from new cells

/-- Ps: psychological continuity suffices for survival. -/
def Ps (m : Model) : Prop := ∀ x y, m.contPsych x y → m.samePerson x y

/-- Tu: the replica is psychologically continuous with the person scanned. -/
def Tu (m : Model) : Prop := m.contPsych m.scanned m.replica

/-- Tv: the person survives teletransportation: the replica is that person. -/
def Tv (m : Model) : Prop := m.samePerson m.scanned m.replica

theorem TELEPSYCH (m : Model) : Ps m ∧ Tu m → Tv m :=
  fun ⟨hp, ht⟩ => hp _ _ ht

/-- One entity: continuous with itself and the same person. -/
def survivesModel : Model where
  Ent := Unit
  samePerson := fun _ _ => True
  contPsych := fun _ _ => True
  scanned := ()
  replica := ()

theorem TELEPSYCH_atoms :
    (∃ m : Model, Ps m) ∧ (∃ m : Model, Tu m) ∧ (∃ m : Model, Tv m) :=
  ⟨⟨survivesModel, fun _ _ h => h⟩, ⟨survivesModel, trivial⟩, ⟨survivesModel, trivial⟩⟩

end Survival
