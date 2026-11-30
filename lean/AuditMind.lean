import Experience

/-!
# Premise audit: mind

Each premise is a bridge between atoms. The atoms get definitions here; each
premise is then classified:
- proven (`theorem ID (m : Model)`): the definitions settle it;
- independent (`ID_can`, `ID_cannot`): two concrete models show that the
  definitions leave it open, so it is a genuine premise.

Three namespaces, one per group of premises that share atoms:
- `MindAudit`: mind and body, agency, formal systems, content, belief,
  the hard problem, extended mind, and which beings are conscious;
- `PerceptAudit`: hallucination and the common factor;
- `TranspAudit`: transparency and representationalism.

Meaning postulates (Model fields that are not bare primitives):
- `MPart.dupOrg`: physical duplicates have the same functional organization;
- `AgPart.choiceMental`: a conscious choice is a mental state;
- `AgPart.actBehaviour`: an act is behaviour;
- `AgPart.startsCauses`: to start an act is to cause it;
- `AgPart.someAct`: we act ("our acts" has a referent);
- `MathPart.godelUnprovable`: a consistent system does not prove its Gödel sentence;
- `MathPart.godelTrue`: the Gödel sentence of a consistent system is true.
The postulates of the imported `Qualia`, `Belief`, `Machine` and
`Perception` models also apply.
-/

/-! ## Mind and body, agency, content, belief, consciousness of beings -/

namespace MindAudit

/-- Kinds of being in the toy models: an animal, a plant, two computers. -/
inductive Being where
  | ani | pla | com | com2
  deriving DecidableEq

/-- Phenomenal states and their content. -/
structure QPart where
  q : Qualia.Model
  ownContent : q.State → Prop   -- the state has content of its own, not derived

/-- Believers, beliefs and the candidate natures of belief. -/
structure BPart where
  b : Belief.Model
  desires : b.Sys → b.Content → Prop
  dispPattern : b.Sys → b.Content → Prop  -- s has the dispositions (behave, feel, think) proper to believing c
  phenBelief : b.Sys → b.Content → Prop   -- s is in the phenomenal state proper to believing c
  behDisp : b.Sys → Prop                  -- s has some disposition to behave

/-- Systems (beings, computers), their organization and their physical duplicates. -/
structure MPart where
  mach : Machine.Model
  understanding : mach.MState             -- the mental state of genuine understanding
  physDup : mach.Sys → mach.Sys → Prop    -- t is a (possible) physical duplicate of s
  /-- Postulate: physical duplicates have the same functional organization. -/
  dupOrg : ∀ s t, physDup s t → mach.org s = mach.org t
  animal : mach.Sys → Prop
  cortexLike : mach.Sys → Prop            -- has a cortex like ours
  hot : mach.Sys → Prop                   -- has thoughts about its own mental states
  nowProgram : mach.Sys → Prop            -- runs a computer program that exists now
  fish : mach.Sys
  insect : mach.Sys
  plant : mach.Sys
  cat : mach.Sys
  newborn : mach.Sys

/-- Mental events, acts and their causes. -/
structure AgPart where
  Event : Type
  mental : Event → Prop
  behaviour : Event → Prop
  choice : Event → Prop                   -- a conscious choice
  act : Event → Prop                      -- one of our acts
  causes : Event → Event → Prop
  starts : Event → Event → Prop           -- e starts act a
  rpOnset : Nat                           -- onset time of the readiness potential
  choiceTime : Nat                        -- reported time of conscious choice
  /-- Postulate: a conscious choice is a mental state. -/
  choiceMental : ∀ e, choice e → mental e
  /-- Postulate: an act is behaviour. -/
  actBehaviour : ∀ a, act a → behaviour a
  /-- Postulate: to start an act is to cause it. -/
  startsCauses : ∀ e a, starts e a → causes e a
  /-- Postulate: we act. -/
  someAct : ∃ a, act a

/-- Mathematical sentences and the formal system that would be our reasoning. -/
structure MathPart where
  Sentence : Type
  proves : Sentence → Prop                -- that system proves s
  knowable : Sentence → Prop              -- we can know s
  isTrue : Sentence → Prop
  consistent : Prop                       -- that system is consistent
  godel : Sentence                        -- its Gödel sentence
  /-- Postulate (Gödel): a consistent system does not prove its Gödel sentence. -/
  godelUnprovable : consistent → ¬ proves godel
  /-- Postulate (Gödel): the Gödel sentence of a consistent system is true. -/
  godelTrue : consistent → isTrue godel

structure Model where
  qp : QPart
  bp : BPart
  mp : MPart
  ag : AgPart
  mt : MathPart
  G : Prop    -- irreducible agent causation exists (owned by AuditMetaphysics)
  S : Prop    -- source freedom (owned by AuditMetaphysics)
  Vt : Prop   -- conscious will can veto an act that brain activity has started
  Fr : Prop   -- fish respond to injury as we do in pain
  Bx : Prop   -- insect brains lack enough neurons to support consciousness
  Tl : Prop   -- teleosemantics
  Il : Prop   -- inferential-role semantics
  Ii : Prop   -- interpretationism
  Pt : Prop   -- content is primitive
  Hw : Prop   -- Swampman has thoughts with content
  Sq : Prop   -- thinkers with different beliefs can share content
  Dy : Prop   -- meaning and aboutness are determinate
  Z : Prop    -- non-natural facts exist
  Fy : Prop   -- folk psychology is false
  Ny : Prop   -- no radical emergence of consciousness
  Ph : Prop   -- fundamental physical things have experience
  Kj : Prop   -- our experiences combine those of our parts
  Sz : Prop   -- physical truths are only structure and dynamics
  Xh : Prop   -- a zombie is ideally conceivable
  Mm : Prop   -- consciousness rests on intrinsic natures physics leaves out
  Qx : Prop   -- phenomenal concepts explain the gap, physically
  Qm : Prop   -- our problem judgments have a consciousness-free explanation
  Qj : Prop   -- our judgments give reason to believe in consciousness
  Om : Prop   -- Otto's notebook plays the role of memory
  Kq : Prop   -- Otto's notebook is reliably coupled with his brain
  Xm : Prop   -- Otto's notebook entries are part of his beliefs
  Ng : Prop   -- every cognitive state has non-derived content
  Nn : Prop   -- notebook marks have only derived content

/-! ### Atoms -/

/-- Q: phenomenal consciousness exists. -/
def Q (m : Model) : Prop := Qualia.Q m.qp.q

/-- Pg: content is fixed by phenomenal consciousness. -/
def Pg (m : Model) : Prop := Qualia.Pg m.qp.q

/-- Uc: some state with no phenomenal character has content of its own. -/
def Uc (m : Model) : Prop := ∃ s, m.qp.q.char s = none ∧ m.qp.ownContent s

/-- N: the mental does not supervene on the physical: some physical duplicates
differ in a mental state. -/
def N (m : Model) : Prop :=
  ∃ s t M, m.mp.physDup s t ∧ m.mp.mach.has s M ∧ ¬ m.mp.mach.has t M

/-- Aq: a zombie is possible: a physical duplicate of a conscious being that
is not conscious. -/
def Aq (m : Model) : Prop :=
  ∃ s z, Machine.conscious m.mp.mach s ∧ m.mp.physDup s z ∧ ¬ Machine.conscious m.mp.mach z

/-- Fn: mental states are functional roles. -/
def Fn (m : Model) : Prop := Machine.Fn m.mp.mach

/-- Kd: some possible digital computer is conscious by running its program. -/
def Kd (m : Model) : Prop := Machine.Kd m.mp.mach

/-- Ai: some computer, running its program, has genuine understanding. -/
def Ai (m : Model) : Prop := ∃ c, m.mp.mach.computer c ∧ m.mp.mach.has c m.mp.understanding

/-- Aa: some computer running a program that exists now is conscious. -/
def Aa (m : Model) : Prop :=
  ∃ s, m.mp.nowProgram s ∧ m.mp.mach.computer s ∧ Machine.conscious m.mp.mach s

/-- Ce: only animals with a cortex like ours are conscious. -/
def Ce (m : Model) : Prop :=
  ∀ s, Machine.conscious m.mp.mach s → m.mp.animal s ∧ m.mp.cortexLike s

/-- Bu: insects are conscious. -/
def Bu (m : Model) : Prop := Machine.conscious m.mp.mach m.mp.insect

/-- Vp: plants are conscious. -/
def Vp (m : Model) : Prop := Machine.conscious m.mp.mach m.mp.plant

/-- Fu: fish are conscious. -/
def Fu (m : Model) : Prop := Machine.conscious m.mp.mach m.mp.fish

/-- Ke: cats are conscious. -/
def Ke (m : Model) : Prop := Machine.conscious m.mp.mach m.mp.cat

/-- Nw: newborn infants are conscious. -/
def Nw (m : Model) : Prop := Machine.conscious m.mp.mach m.mp.newborn

/-- Hf: a being is conscious only if it has thoughts about its own mental states. -/
def Hf (m : Model) : Prop := ∀ s, Machine.conscious m.mp.mach s → m.mp.hot s

/-- Fr: fish respond to injury as we do in pain. -/
def Fr (m : Model) : Prop := m.Fr

/-- Bx: insect brains lack enough neurons to support consciousness. -/
def Bx (m : Model) : Prop := m.Bx

/-- C: some mental state causes some behaviour. -/
def C (m : Model) : Prop := ∃ e f, m.ag.mental e ∧ m.ag.behaviour f ∧ m.ag.causes e f

/-- Cw: each of our acts is started by a conscious choice. -/
def Cw (m : Model) : Prop := ∀ a, m.ag.act a → ∃ e, m.ag.choice e ∧ m.ag.starts e a

/-- Lb: the readiness potential starts before the reported time of choice. -/
def Lb (m : Model) : Prop := m.ag.rpOnset < m.ag.choiceTime

def Vt (m : Model) : Prop := m.Vt
def G (m : Model) : Prop := m.G
def S (m : Model) : Prop := m.S

/-- Mc: our mathematical reasoning is the output of a consistent formal system:
the system is consistent, and we can know exactly what it proves. -/
def Mc (m : Model) : Prop := m.mt.consistent ∧ ∀ s, m.mt.knowable s ↔ m.mt.proves s

/-- Oa: our mathematical reasoning is the output of some formal system, consistent or
not: we can know exactly what that system proves. -/
def Oa (m : Model) : Prop := ∀ s, m.mt.knowable s ↔ m.mt.proves s

/-- Gs: we can know that our own Gödel sentence is true. -/
def Gs (m : Model) : Prop := m.mt.knowable m.mt.godel

/-- Ud: some mathematical truth is one we cannot know. -/
def Ud (m : Model) : Prop := ∃ s, m.mt.isTrue s ∧ ¬ m.mt.knowable s

def Tl (m : Model) : Prop := m.Tl
def Il (m : Model) : Prop := m.Il
def Ii (m : Model) : Prop := m.Ii
def Pt (m : Model) : Prop := m.Pt
def Hw (m : Model) : Prop := m.Hw
def Sq (m : Model) : Prop := m.Sq
def Dy (m : Model) : Prop := m.Dy
def Z (m : Model) : Prop := m.Z
def Fy (m : Model) : Prop := m.Fy

/-- Ba: beliefs and desires exist. -/
def Ba (m : Model) : Prop :=
  (∃ s c, m.bp.b.believes s c) ∧ ∃ s c, m.bp.desires s c

/-- Rk: to believe is to store a representation with that content. -/
def Rk (m : Model) : Prop := Belief.Rk m.bp.b

/-- Dj: to believe is to have the pattern of dispositions proper to that belief. -/
def Dj (m : Model) : Prop := ∀ s c, m.bp.b.believes s c ↔ m.bp.dispPattern s c

/-- Hj: to believe is to be in the phenomenal state proper to that belief. -/
def Hj (m : Model) : Prop := ∀ s c, m.bp.b.believes s c ↔ m.bp.phenBelief s c

/-- Bz: someone with no disposition to behave has a belief. -/
def Bz (m : Model) : Prop := ∃ s c, ¬ m.bp.behDisp s ∧ m.bp.b.believes s c

def Ny (m : Model) : Prop := m.Ny
def Ph (m : Model) : Prop := m.Ph
def Kj (m : Model) : Prop := m.Kj
def Sz (m : Model) : Prop := m.Sz
def Xh (m : Model) : Prop := m.Xh
def Mm (m : Model) : Prop := m.Mm
def Qx (m : Model) : Prop := m.Qx
def Qm (m : Model) : Prop := m.Qm
def Qj (m : Model) : Prop := m.Qj
def Om (m : Model) : Prop := m.Om
def Kq (m : Model) : Prop := m.Kq
def Xm (m : Model) : Prop := m.Xm
def Ng (m : Model) : Prop := m.Ng
def Nn (m : Model) : Prop := m.Nn

/-! ### Proven premises -/

theorem AQNOTFN (m : Model) : Aq m → ¬ Fn m := by
  intro ⟨s, z, hs, hd, hz⟩ hf
  exact hz (Machine.FUNCTIONALORGANIZATION m.mp.mach hf s z hs (m.mp.dupOrg s z hd).symm)

theorem WILLCAUSE (m : Model) : Cw m → C m := by
  intro hc
  obtain ⟨a, ha⟩ := m.ag.someAct
  obtain ⟨e, he, hst⟩ := hc a ha
  exact ⟨e, a, m.ag.choiceMental e he, m.ag.actBehaviour a ha, m.ag.startsCauses e a hst⟩

theorem SYSTEMNOGODEL (m : Model) : Mc m → ¬ Gs m :=
  fun ⟨hc, h⟩ hg => m.mt.godelUnprovable hc ((h _).1 hg)

theorem UNDECIDABLEIFSYS (m : Model) : Mc m → Ud m :=
  fun ⟨hc, h⟩ => ⟨m.mt.godel, m.mt.godelTrue hc, fun hk => m.mt.godelUnprovable hc ((h _).1 hk)⟩

theorem PHENOMENALUNCONSCIOUS (m : Model) : Pg m → ¬ Uc m := by
  intro hp ⟨s, hn, _⟩
  obtain ⟨c, hc, _⟩ := hp s
  rw [hn] at hc
  cases hc

/-! ### Toy models -/

/-- Fine-grained systems: each system its own organization and program; to
have a state is to realize its role, so functionalism holds. -/
def fineMach (has : Being → Bool → Prop) : Machine.Model where
  Sys := Being
  MState := Bool
  Role := Bool
  Org := Being
  Prog := Being
  has := has
  consciousness := false
  plays := has
  org := fun s => s
  computer := fun s => s = Being.com ∨ s = Being.com2
  brain := fun _ => False
  program := fun s => s
  integrated := fun _ => True
  orgRoles := by intro s t r h; cases h; exact Iff.rfl
  progOrg := fun _ _ _ _ h => h
  brainConscious := fun _ h => h.elim

/-- Coarse systems: one organization and one program for all, and no roles
that tell systems apart. -/
def coarseMach (has : Being → Bool → Prop) : Machine.Model where
  Sys := Being
  MState := Bool
  Role := Unit
  Org := Unit
  Prog := Unit
  has := has
  consciousness := false
  plays := fun _ _ => True
  org := fun _ => ()
  computer := fun s => s = Being.com ∨ s = Being.com2
  brain := fun _ => False
  program := fun _ => ()
  integrated := fun _ => True
  orgRoles := fun _ _ _ _ => Iff.rfl
  progOrg := fun _ _ _ _ _ => rfl
  brainConscious := fun _ h => h.elim

/-- Only the animal has mental states; functionalism holds; no zombies. -/
def mpA : MPart where
  mach := fineMach (fun s _ => s = Being.ani)
  understanding := true
  physDup := fun s t => s = t
  dupOrg := by intro s t h; cases h; rfl
  animal := fun s => s = Being.ani
  cortexLike := fun _ => True
  hot := fun _ => True
  nowProgram := fun s => s = Being.com
  fish := Being.ani
  insect := Being.ani
  plant := Being.pla
  cat := Being.ani
  newborn := Being.ani

/-- The plant and one computer are conscious, the animal and the other
computer are not; all are physical duplicates; functionalism fails. -/
def mpB : MPart where
  mach := coarseMach (fun s _ => s = Being.com ∨ s = Being.pla)
  understanding := true
  physDup := fun _ _ => True
  dupOrg := fun _ _ _ => rfl
  animal := fun s => s = Being.ani
  cortexLike := fun _ => True
  hot := fun _ => False
  nowProgram := fun s => s = Being.com
  fish := Being.ani
  insect := Being.ani
  plant := Being.pla
  cat := Being.ani
  newborn := Being.ani

def qYes : QPart where
  q := { State := Unit, Content := Unit, Char := Unit, content := fun _ => (),
         char := fun _ => some (), inhabited := ⟨()⟩ }
  ownContent := fun _ => True

def qNo : QPart where
  q := { State := Unit, Content := Unit, Char := Unit, content := fun _ => (),
         char := fun _ => none, inhabited := ⟨()⟩ }
  ownContent := fun _ => True

def bModel (believes stores : Prop) : Belief.Model :=
  { Sys := Unit, Content := Unit, believes := fun _ _ => believes,
    stores := fun _ _ => stores, chess := (), queenEarly := () }

/-- Everyone believes everything, in every sense. -/
def bAll : BPart where
  b := bModel True True
  desires := fun _ _ => True
  dispPattern := fun _ _ => True
  phenBelief := fun _ _ => True
  behDisp := fun _ => True

/-- Beliefs exist, but none of the three candidate natures fits them. -/
def bBare : BPart where
  b := bModel True False
  desires := fun _ _ => True
  dispPattern := fun _ _ => False
  phenBelief := fun _ _ => False
  behDisp := fun _ => True

/-- A believer with no disposition to behave, whose beliefs match its
dispositions to feel and think. -/
def bPar : BPart where
  b := bModel True True
  desires := fun _ _ => True
  dispPattern := fun _ _ => True
  phenBelief := fun _ _ => True
  behDisp := fun _ => False

/-- One event: a conscious choice that starts and causes itself as an act;
the readiness potential comes first. -/
def agYes : AgPart where
  Event := Unit
  mental := fun _ => True
  behaviour := fun _ => True
  choice := fun _ => True
  act := fun _ => True
  causes := fun _ _ => True
  starts := fun _ _ => True
  rpOnset := 0
  choiceTime := 1
  choiceMental := fun _ _ => trivial
  actBehaviour := fun _ _ => trivial
  startsCauses := fun _ _ _ => trivial
  someAct := ⟨(), trivial⟩

/-- An act with no mental event and no conscious choice. -/
def agNo : AgPart where
  Event := Unit
  mental := fun _ => False
  behaviour := fun _ => True
  choice := fun _ => False
  act := fun _ => True
  causes := fun _ _ => True
  starts := fun _ _ => True
  rpOnset := 0
  choiceTime := 1
  choiceMental := fun _ h => h
  actBehaviour := fun _ _ => trivial
  startsCauses := fun _ _ _ => trivial
  someAct := ⟨(), trivial⟩

/-- A consistent system that proves nothing; we know nothing. -/
def mathYes : MathPart where
  Sentence := Unit
  proves := fun _ => False
  knowable := fun _ => False
  isTrue := fun _ => True
  consistent := True
  godel := ()
  godelUnprovable := fun _ h => h
  godelTrue := fun _ => trivial

/-- As `mathYes`, but we can know everything: we are not that system. -/
def mathNo : MathPart := { mathYes with knowable := fun _ => True }

/-- An inconsistent system that proves everything, and we know exactly what it proves. -/
def mathIncons : MathPart where
  Sentence := Unit
  proves := fun _ => True
  knowable := fun _ => True
  isTrue := fun _ => True
  consistent := False
  godel := ()
  godelUnprovable := fun h => h.elim
  godelTrue := fun h => h.elim

def base : Model where
  qp := qYes
  bp := bAll
  mp := mpA
  ag := agYes
  mt := mathYes
  G := True
  S := True
  Vt := True
  Fr := True
  Bx := True
  Tl := True
  Il := True
  Ii := True
  Pt := True
  Hw := True
  Sq := True
  Dy := True
  Z := True
  Fy := True
  Ny := True
  Ph := True
  Kj := True
  Sz := True
  Xh := True
  Mm := True
  Qx := True
  Qm := True
  Qj := True
  Om := True
  Kq := True
  Xm := True
  Ng := True
  Nn := True

/-! ### Facts about the toy models -/

theorem q_base : Q base := ⟨(), (), rfl⟩
theorem notQ_qNo : ¬ Q { base with qp := qNo } := fun ⟨_, _, h⟩ => nomatch h
theorem notPg_qNo : ¬ Pg { base with qp := qNo } := fun h => by
  obtain ⟨_, h, _⟩ := h (); cases h
theorem uc_qNo : Uc { base with qp := qNo } := ⟨(), rfl, trivial⟩
theorem notUc_base : ¬ Uc base := fun ⟨_, h, _⟩ => nomatch h

theorem notN_base : ¬ N base := by
  intro ⟨s, t, _, hd, hs, ht⟩
  cases hd
  exact ht hs

theorem n_mpB : N { base with mp := mpB } :=
  ⟨Being.com, Being.ani, false, trivial, Or.inl rfl, by simp [mpB, coarseMach]⟩

theorem notAq_base : ¬ Aq base := by
  intro ⟨s, z, hs, hd, hz⟩
  cases hd
  exact hz hs

theorem aq_mpB : Aq { base with mp := mpB } :=
  ⟨Being.com, Being.ani, Or.inl rfl, trivial, by simp [mpB, coarseMach, Machine.conscious]⟩

theorem fn_base : Fn base := ⟨id, fun _ _ => Iff.rfl⟩

theorem notFn_mpB : ¬ Fn { base with mp := mpB } := by
  intro ⟨_, h⟩
  have := (h Being.ani false).2 trivial
  simp [mpB, coarseMach] at this

theorem notAi_base : ¬ Ai base := by
  intro ⟨c, hc, ha⟩
  cases ha
  rcases hc with h | h <;> cases h

theorem notAa_base : ¬ Aa base := by
  intro ⟨s, hs, _, hc⟩
  cases hs
  cases hc

theorem aa_mpB : Aa { base with mp := mpB } := ⟨Being.com, rfl, Or.inl rfl, Or.inl rfl⟩

theorem notKd_mpB : ¬ Kd { base with mp := mpB } := by
  intro ⟨_, _, _, h⟩
  have := h Being.com2 (Or.inr rfl) rfl
  simp [mpB, coarseMach, Machine.conscious] at this

theorem ce_base : Ce base := by
  intro s hs
  cases hs
  exact ⟨rfl, trivial⟩

theorem notCe_mpB : ¬ Ce { base with mp := mpB } := by
  intro h
  have := (h Being.com (Or.inl rfl)).1
  simp [mpB] at this

theorem conscious_ani : Machine.conscious base.mp.mach Being.ani := rfl

theorem notConscious_ani_mpB : ¬ Machine.conscious { base with mp := mpB }.mp.mach Being.ani := by
  simp [mpB, coarseMach, Machine.conscious]

theorem notVp_base : ¬ Vp base := by
  intro h
  simp [Vp, mpA, fineMach, Machine.conscious, base] at h

theorem notHf_mpB : ¬ Hf { base with mp := mpB } := fun h => h Being.com (Or.inl rfl)

/-! ### Independent premises -/

theorem GAP_can : ∃ m : Model, Q m → N m := ⟨{ base with mp := mpB }, fun _ => n_mpB⟩
theorem GAP_cannot : ∃ m : Model, ¬(Q m → N m) := ⟨base, fun h => notN_base (h q_base)⟩

theorem BRIDGE_can : ∃ m : Model, N m ∧ C m → G m := ⟨base, fun _ => trivial⟩
theorem BRIDGE_cannot : ∃ m : Model, ¬(N m ∧ C m → G m) :=
  ⟨{ base with mp := mpB, G := False }, fun h => h ⟨n_mpB, (), (), trivial, trivial, trivial⟩⟩

theorem PHYSAGENT_can : ∃ m : Model, ¬N m → ¬G m := ⟨{ base with G := False }, fun _ h => h⟩
theorem PHYSAGENT_cannot : ∃ m : Model, ¬(¬N m → ¬G m) := ⟨base, fun h => h notN_base trivial⟩

theorem MINDNAT_can : ∃ m : Model, N m → Z m := ⟨base, fun _ => trivial⟩
theorem MINDNAT_cannot : ∃ m : Model, ¬(N m → Z m) :=
  ⟨{ base with mp := mpB, Z := False }, fun h => h n_mpB⟩

theorem FUNCAI_can : ∃ m : Model, Fn m → Ai m :=
  ⟨{ base with mp := mpB }, fun h => (notFn_mpB h).elim⟩
theorem FUNCAI_cannot : ∃ m : Model, ¬(Fn m → Ai m) := ⟨base, fun h => notAi_base (h fn_base)⟩

theorem RPINITIATES_can : ∃ m : Model, Lb m → ¬Cw m :=
  ⟨{ base with ag := agNo }, fun _ h => by obtain ⟨_, he, _⟩ := h () trivial; exact he⟩
theorem RPINITIATES_cannot : ∃ m : Model, ¬(Lb m → ¬Cw m) :=
  ⟨base, fun h => h Nat.zero_lt_one fun _ _ => ⟨(), trivial, trivial⟩⟩

theorem SOURCEWILL_can : ∃ m : Model, S m → Cw m ∨ Vt m := ⟨base, fun _ => Or.inr trivial⟩
theorem SOURCEWILL_cannot : ∃ m : Model, ¬(S m → Cw m ∨ Vt m) :=
  ⟨{ base with ag := agNo, Vt := False }, fun h => by
    rcases h trivial with hc | hv
    · obtain ⟨_, he, _⟩ := hc () trivial; exact he
    · exact hv⟩

theorem FUNCCOMP_can : ∃ m : Model, Fn m → Oa m :=
  ⟨base, fun _ _ => Iff.rfl⟩
theorem FUNCCOMP_cannot : ∃ m : Model, ¬(Fn m → Oa m) :=
  ⟨{ base with mt := mathNo }, fun h => (h fn_base () |>.1 trivial)⟩

theorem CONSISTENTREASON_can : ∃ m : Model, Oa m → Mc m :=
  ⟨base, fun h => ⟨trivial, h⟩⟩
theorem CONSISTENTREASON_cannot : ∃ m : Model, ¬(Oa m → Mc m) :=
  ⟨{ base with mt := mathIncons }, fun h => (h fun _ => Iff.rfl).1⟩

theorem INTENTIONALITY_can : ∃ m : Model, Tl m ∨ Il m ∨ Ii m ∨ Pg m ∨ Pt m :=
  ⟨base, Or.inl trivial⟩
theorem INTENTIONALITY_cannot : ∃ m : Model, ¬(Tl m ∨ Il m ∨ Ii m ∨ Pg m ∨ Pt m) :=
  ⟨{ base with qp := qNo, Tl := False, Il := False, Ii := False, Pt := False }, fun h => by
    rcases h with h | h | h | h | h
    · exact h
    · exact h
    · exact h
    · exact notPg_qNo h
    · exact h⟩

theorem TELEOHISTORY_can : ∃ m : Model, Tl m → ¬Hw m := ⟨{ base with Tl := False }, fun h => h.elim⟩
theorem TELEOHISTORY_cannot : ∃ m : Model, ¬(Tl m → ¬Hw m) := ⟨base, fun h => h trivial trivial⟩

theorem ROLEHOLISM_can : ∃ m : Model, Il m → ¬Sq m := ⟨{ base with Il := False }, fun h => h.elim⟩
theorem ROLEHOLISM_cannot : ∃ m : Model, ¬(Il m → ¬Sq m) := ⟨base, fun h => h trivial trivial⟩

theorem INTERPRETINDETERMINACY_can : ∃ m : Model, Ii m → ¬Dy m :=
  ⟨{ base with Ii := False }, fun h => h.elim⟩
theorem INTERPRETINDETERMINACY_cannot : ∃ m : Model, ¬(Ii m → ¬Dy m) :=
  ⟨base, fun h => h trivial trivial⟩

theorem PRIMITIVENONNATURAL_can : ∃ m : Model, Pt m → Z m := ⟨base, fun _ => trivial⟩
theorem PRIMITIVENONNATURAL_cannot : ∃ m : Model, ¬(Pt m → Z m) :=
  ⟨{ base with Z := False }, fun h => h trivial⟩

theorem ELIMINATION_can : ∃ m : Model, Fy m → ¬Ba m := ⟨{ base with Fy := False }, fun h => h.elim⟩
theorem ELIMINATION_cannot : ∃ m : Model, ¬(Fy m → ¬Ba m) :=
  ⟨base, fun h => h trivial ⟨⟨(), (), trivial⟩, (), (), trivial⟩⟩

theorem BELIEFNATURE_can : ∃ m : Model, Ba m → Rk m ∨ Dj m ∨ Hj m :=
  ⟨base, fun _ => Or.inr (Or.inl fun _ _ => Iff.rfl)⟩
theorem BELIEFNATURE_cannot : ∃ m : Model, ¬(Ba m → Rk m ∨ Dj m ∨ Hj m) :=
  ⟨{ base with bp := bBare }, fun h => by
    rcases h ⟨⟨(), (), trivial⟩, (), (), trivial⟩ with h | h | h
    · exact ((h () ()).1 trivial)
    · exact ((h () ()).1 trivial)
    · exact ((h () ()).1 trivial)⟩

theorem PARALYSISDISPOSITION_can : ∃ m : Model, Bz m → ¬Dj m :=
  ⟨base, fun ⟨_, _, h, _⟩ => (h trivial).elim⟩
theorem PARALYSISDISPOSITION_cannot : ∃ m : Model, ¬(Bz m → ¬Dj m) :=
  ⟨{ base with bp := bPar }, fun h => h ⟨(), (), id, trivial⟩ fun _ _ => Iff.rfl⟩

theorem SLEEPBELIEF_can : ∃ m : Model, Uc m → ¬Hj m := ⟨base, fun h => (notUc_base h).elim⟩
theorem SLEEPBELIEF_cannot : ∃ m : Model, ¬(Uc m → ¬Hj m) :=
  ⟨{ base with qp := qNo }, fun h => h uc_qNo fun _ _ => Iff.rfl⟩

theorem FUNCTIONALPARITY_can : ∃ m : Model, Fn m ∧ Om m → Xm m := ⟨base, fun _ => trivial⟩
theorem FUNCTIONALPARITY_cannot : ∃ m : Model, ¬(Fn m ∧ Om m → Xm m) :=
  ⟨{ base with Xm := False }, fun h => h ⟨fn_base, trivial⟩⟩

theorem COUPLINGCONSTITUTES_can : ∃ m : Model, Kq m → Xm m := ⟨base, fun _ => trivial⟩
theorem COUPLINGCONSTITUTES_cannot : ∃ m : Model, ¬(Kq m → Xm m) :=
  ⟨{ base with Xm := False }, fun h => h trivial⟩

theorem MARKOFCOGNITIVE_can : ∃ m : Model, Ng m ∧ Nn m → ¬Xm m :=
  ⟨{ base with Xm := False }, fun _ h => h⟩
theorem MARKOFCOGNITIVE_cannot : ∃ m : Model, ¬(Ng m ∧ Nn m → ¬Xm m) :=
  ⟨base, fun h => h ⟨trivial, trivial⟩ trivial⟩

theorem ANALOGY_can : ∃ m : Model, Fr m → Fu m := ⟨base, fun _ => conscious_ani⟩
theorem ANALOGY_cannot : ∃ m : Model, ¬(Fr m → Fu m) :=
  ⟨{ base with mp := mpB }, fun h => notConscious_ani_mpB (h trivial)⟩

theorem CORTEXFISH_can : ∃ m : Model, Ce m → ¬Fu m :=
  ⟨{ base with mp := mpB }, fun h => (notCe_mpB h).elim⟩
theorem CORTEXFISH_cannot : ∃ m : Model, ¬(Ce m → ¬Fu m) :=
  ⟨base, fun h => h ce_base conscious_ani⟩

theorem PANPSYCHISMARGUMENT_can : ∃ m : Model, Q m ∧ Ny m → Ph m := ⟨base, fun _ => trivial⟩
theorem PANPSYCHISMARGUMENT_cannot : ∃ m : Model, ¬(Q m ∧ Ny m → Ph m) :=
  ⟨{ base with Ph := False }, fun h => h ⟨q_base, trivial⟩⟩

theorem MICROCOMBINATION_can : ∃ m : Model, Ph m → Kj m := ⟨base, fun _ => trivial⟩
theorem MICROCOMBINATION_cannot : ∃ m : Model, ¬(Ph m → Kj m) :=
  ⟨{ base with Kj := False }, fun h => h trivial⟩

theorem PHENOMENALCONCEPTS_can : ∃ m : Model, Q m ∧ ¬N m ∧ Xh m → Qx m := ⟨base, fun _ => trivial⟩
theorem PHENOMENALCONCEPTS_cannot : ∃ m : Model, ¬(Q m ∧ ¬N m ∧ Xh m → Qx m) :=
  ⟨{ base with Qx := False }, fun h => h ⟨q_base, notN_base, trivial⟩⟩

theorem GAPARGUMENT_can : ∃ m : Model, Q m ∧ Sz m → Xh m := ⟨base, fun _ => trivial⟩
theorem GAPARGUMENT_cannot : ∃ m : Model, ¬(Q m ∧ Sz m → Xh m) :=
  ⟨{ base with Xh := False }, fun h => h ⟨q_base, trivial⟩⟩

theorem CONCEIVEPOSSIBLE_can : ∃ m : Model, Xh m → Aq m ∨ Mm m :=
  ⟨{ base with mp := mpB }, fun _ => Or.inl aq_mpB⟩
theorem CONCEIVEPOSSIBLE_cannot : ∃ m : Model, ¬(Xh m → Aq m ∨ Mm m) :=
  ⟨{ base with Mm := False }, fun h => by
    rcases h trivial with h | h
    · exact notAq_base h
    · exact h⟩

theorem DEBUNKING_can : ∃ m : Model, Qm m → ¬Qj m := ⟨{ base with Qm := False }, fun h => h.elim⟩
theorem DEBUNKING_cannot : ∃ m : Model, ¬(Qm m → ¬Qj m) := ⟨base, fun h => h trivial trivial⟩

theorem NOREASONNOQ_can : ∃ m : Model, ¬Qj m → ¬Q m := ⟨base, fun h => (h trivial).elim⟩
theorem NOREASONNOQ_cannot : ∃ m : Model, ¬(¬Qj m → ¬Q m) :=
  ⟨{ base with Qj := False }, fun h => h id q_base⟩

theorem PROGRAMDIGITAL_can : ∃ m : Model, Aa m → Kd m := ⟨base, fun h => (notAa_base h).elim⟩
theorem PROGRAMDIGITAL_cannot : ∃ m : Model, ¬(Aa m → Kd m) :=
  ⟨{ base with mp := mpB }, fun h => notKd_mpB (h aa_mpB)⟩

theorem CORTEXEXCLUDES_can : ∃ m : Model, Ce m → ¬Bu m ∧ ¬Vp m ∧ ¬Aa m :=
  ⟨{ base with mp := mpB }, fun h => (notCe_mpB h).elim⟩
theorem CORTEXEXCLUDES_cannot : ∃ m : Model, ¬(Ce m → ¬Bu m ∧ ¬Vp m ∧ ¬Aa m) :=
  ⟨base, fun h => (h ce_base).1 conscious_ani⟩

theorem HOTEXCLUDES_can : ∃ m : Model, Hf m → ¬Nw m ∧ ¬Ke m :=
  ⟨{ base with mp := mpB }, fun h => (notHf_mpB h).elim⟩
theorem HOTEXCLUDES_cannot : ∃ m : Model, ¬(Hf m → ¬Nw m ∧ ¬Ke m) :=
  ⟨base, fun h => (h fun _ _ => trivial).1 conscious_ani⟩

theorem SMALLNOTCONSCIOUS_can : ∃ m : Model, Bx m → ¬Bu m := ⟨{ base with Bx := False }, fun h => h.elim⟩
theorem SMALLNOTCONSCIOUS_cannot : ∃ m : Model, ¬(Bx m → ¬Bu m) :=
  ⟨base, fun h => h trivial conscious_ani⟩

theorem NERVOUSSYSTEM_can : ∃ m : Model, ¬Vp m := ⟨base, notVp_base⟩
/-- In mpB the plant is conscious. -/
theorem NERVOUSSYSTEM_cannot : ∃ m : Model, ¬(¬Vp m) :=
  ⟨{ base with mp := mpB }, fun h => h (by simp [Vp, mpB, coarseMach, Machine.conscious])⟩

/-! ### Non-vacuity of the proven premises -/

theorem AQNOTFN_atoms : (∃ m : Model, Aq m) ∧ (∃ m : Model, Fn m) :=
  ⟨⟨_, aq_mpB⟩, ⟨_, fn_base⟩⟩

theorem WILLCAUSE_atoms : (∃ m : Model, C m) ∧ (∃ m : Model, Cw m) :=
  ⟨⟨base, (), (), trivial, trivial, trivial⟩, ⟨base, fun _ _ => ⟨(), trivial, trivial⟩⟩⟩

theorem mc_base : Mc base := ⟨trivial, fun _ => Iff.rfl⟩

theorem SYSTEMNOGODEL_atoms : (∃ m : Model, Gs m) ∧ (∃ m : Model, Mc m) :=
  ⟨⟨{ base with mt := mathNo }, trivial⟩, ⟨base, mc_base⟩⟩

theorem UNDECIDABLEIFSYS_atoms : (∃ m : Model, Mc m) ∧ (∃ m : Model, Ud m) :=
  ⟨⟨base, mc_base⟩, ⟨base, (), trivial, id⟩⟩

end MindAudit

/-! ## Perception: hallucination and the common factor -/

namespace PerceptAudit

/-- Experiences `true` (veridical) and `false`; objects `true` (ordinary) and
`false`. The veridical experience perceives, is made up of, and directly
presents the ordinary object. -/
def pToy : Perception.Model where
  Exp := Bool
  Obj := Bool
  veridical := fun e => e = true
  perceives := fun e o => e = true ∧ o = true
  partOf := fun o e => e = true ∧ o = true
  direct := fun e o => e = true ∧ o = true
  mindDep := fun o => o = false
  someVeridical := ⟨true, true, rfl, rfl, rfl⟩
  perceivedIndep := fun _ _ _ ⟨_, ho⟩ h => by rw [ho] at h; cases h
  partDirect := fun _ _ h => h

structure Model where
  p : Perception.Model
  Kind : Type                            -- fundamental kinds of experience
  kind : p.Exp → Kind
  halluc : p.Exp → Prop
  indist : p.Exp → p.Exp → Prop          -- h is, for its subject, indistinguishable from v
  Pm : Prop                              -- phenomenal principle

/-- Hn: some hallucination is indistinguishable from a veridical perception. -/
def Hn (m : Model) : Prop := ∃ h v, m.halluc h ∧ m.p.veridical v ∧ m.indist h v

/-- Ck: a veridical perception and a hallucination indistinguishable from it
are of the same fundamental kind. -/
def Ck (m : Model) : Prop :=
  ∀ h v, m.halluc h → m.p.veridical v → m.indist h v → m.kind h = m.kind v

def Nk (m : Model) : Prop := Perception.Nk m.p
def Sj (m : Model) : Prop := Perception.Sj m.p
def Pm (m : Model) : Prop := m.Pm

/-- A hallucination indistinguishable from the veridical experience; one kind. -/
def base : Model where
  p := pToy
  Kind := Unit
  kind := fun _ => ()
  halluc := fun e => e = false
  indist := fun _ _ => True
  Pm := True

/-- As `base`, but each experience is its own kind. -/
def split : Model := { base with Kind := Bool, kind := fun e => e }

theorem hn_base : Hn base := ⟨false, true, rfl, rfl, trivial⟩
theorem hn_split : Hn split := ⟨false, true, rfl, rfl, trivial⟩
theorem ck_base : Ck base := fun _ _ _ _ _ => rfl
theorem notCk_split : ¬ Ck split := fun h => nomatch h false true rfl rfl trivial
theorem nk_base : Nk base := fun _ _ _ h => h
theorem notSj_base : ¬ Sj base := fun h => nomatch h true true ⟨rfl, rfl⟩

theorem COMMONFACTOR_can : ∃ m : Model, Hn m → Ck m := ⟨base, fun _ => ck_base⟩
theorem COMMONFACTOR_cannot : ∃ m : Model, ¬(Hn m → Ck m) :=
  ⟨split, fun h => notCk_split (h hn_split)⟩

theorem NAIVEDISJUNCTION_can : ∃ m : Model, Nk m → ¬Ck m := ⟨split, fun _ => notCk_split⟩
theorem NAIVEDISJUNCTION_cannot : ∃ m : Model, ¬(Nk m → ¬Ck m) :=
  ⟨base, fun h => h nk_base ck_base⟩

theorem FROMHALLUCINATION_can : ∃ m : Model, Pm m ∧ Hn m ∧ Ck m → Sj m :=
  ⟨{ base with Pm := False }, fun ⟨h, _⟩ => h.elim⟩
theorem FROMHALLUCINATION_cannot : ∃ m : Model, ¬(Pm m ∧ Hn m ∧ Ck m → Sj m) :=
  ⟨base, fun h => notSj_base (h ⟨trivial, hn_base, ck_base⟩)⟩

end PerceptAudit

/-! ## Transparency and representationalism -/

namespace TranspAudit

structure Model where
  q : Qualia.Model
  Tx : Prop                              -- transparency of experience

def Tx (m : Model) : Prop := m.Tx
def Rh (m : Model) : Prop := Qualia.Rh m.q

/-- Two states with one content and different phenomenal characters. -/
def qSplit : Qualia.Model where
  State := Bool
  Content := Unit
  Char := Bool
  content := fun _ => ()
  char := fun s => some s
  inhabited := ⟨true⟩

theorem TRANSPARENTCONTENT_can : ∃ m : Model, Tx m → Rh m :=
  ⟨⟨qSplit, False⟩, fun h => h.elim⟩
theorem TRANSPARENTCONTENT_cannot : ∃ m : Model, ¬(Tx m → Rh m) :=
  ⟨⟨qSplit, True⟩, fun h => nomatch h trivial true false rfl⟩

end TranspAudit
