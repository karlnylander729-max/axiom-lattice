import Reasons
import Logic
import Experience
import Theology

/-!
# Premise audit: epistemology

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and per premise either a theorem
(`ID`: the definitions prove it) or two models (`ID_can`, `ID_cannot`:
the definitions leave it open, so it is a genuine premise).

Namespaces:
- `AEKnow`: knowledge, justification, regress, scepticism, contextualism,
  idealism (one shared namespace, since these atoms overlap).
- `AEParity`: epistemic reasons, moral facts, non-natural facts.
- `AEApriori`: mathematical and a priori knowledge, analyticity, revision.
- `AEConcepts`: concept learning and innateness.
- `AELottery`: belief, credence and the lottery.
- `AEDisagree`: uniqueness, luck and peer disagreement.
- `AEBeauty`: Sleeping Beauty credences.
- `AEKant`: transcendental idealism.
-/

/-! ## Knowledge and justification -/

namespace AEKnow

/-- `Bel` are our possible beliefs. Meaning postulates (the last four fields):
the demon victim's counterpart belief has the same reflectively accessible
state as ours and comes from an unreliable process; the clairvoyant's belief
comes from a reliable process; no belief is a reason for itself. -/
structure Model where
  Bel : Type
  knows : Bel → Prop
  justified : Bel → Prop
  tru : Bel → Prop
  reliable : Bel → Prop          -- produced by a reliable process
  undefeated : Bel → Prop        -- no defeater undercuts it
  lucky : Bel → Prop             -- true only by luck
  inferredFrom : Bel → Bel → Prop  -- `inferredFrom b l`: b is inferred from lemma l
  ordinary : Bel → Prop          -- about an ordinary external-world fact
  notBiv : Bel → Prop            -- the belief that we are not brains in vats
  inductiveB : Bel → Prop        -- formed by inductive inference
  unreflective : Bel → Prop      -- held by a being unable to reflect
  favoured : Bel → Prop          -- our evidence favours its content
  sameRefl : Bel → Bel → Prop    -- same facts knowable by reflection
  victim : Bel → Bel             -- the demon victim's counterpart belief
  norman : Bel                   -- the reliable clairvoyant's belief
  Reason : Type
  asBel : Bel → Reason           -- a belief taken as a reason
  reasonFor : Reason → Bel → Prop
  Cond : Type                    -- admissible further conditions (no circular use of 'knows')
  holds : Cond → Bel → Prop
  mental : (Bel → Prop) → Prop   -- the state is a mental state
  coherenceAlone : Prop          -- coherence alone can justify a belief
  infiniteChain : Prop           -- an infinite non-repeating chain can justify a belief
  JInd : Type                    -- available justifications of induction
  circular : JInd → Prop         -- it uses induction
  mindIndep : Prop               -- ordinary objects exist independently of minds
  Obj : Type                     -- physical objects
  unperceived : Obj → Prop       -- no human or animal perceives it
  persists : Obj → Prop          -- it goes on existing
  th : Theism.Model
  perceives : th.Being → Obj → Prop
  creature : th.Being → Prop     -- the being is a creature
  ie : Prop                      -- Ie, owned by AuditScience
  qc : Prop                      -- passing hard tests gives a reason to prefer a theory
  xe : Prop                     -- our experiences alone favour not-BIV over BIV
  dr : Prop                      -- the speakers in different contexts disagree
  xo : Prop                      -- 'we know we are not BIVs' is true in an ordinary context
  bank : Bank.Model
  perc : Perception.Model
  sk : Skeptic.Model
  ev : Evidentialism.Model
  victim_same : ∀ b, sameRefl b (victim b)
  victim_unrel : ∀ b, ¬ reliable (victim b)
  norman_rel : reliable norman
  reason_irrefl : ∀ b, ¬ reasonFor (asBel b) b

def Kw (m : Model) : Prop := ∃ b, m.ordinary b ∧ m.knows b
def X (m : Model) : Prop := ∃ b, m.notBiv b ∧ m.knows b
def Js (m : Model) : Prop := ∃ b, m.justified b
def Fj (m : Model) : Prop := ∃ b, m.justified b ∧ ¬ m.tru b

/-- Every lemma the belief is inferred from is true. -/
def NoFalseLemma (m : Model) (b : m.Bel) : Prop := ∀ l, m.inferredFrom b l → m.tru l

def Gl (m : Model) : Prop :=
  ∃ b, m.justified b ∧ m.tru b ∧ m.lucky b ∧
    ∃ l, m.inferredFrom b l ∧ m.justified l ∧ ¬ m.tru l
def Br (m : Model) : Prop :=
  ∃ b, m.justified b ∧ m.tru b ∧ m.lucky b ∧ NoFalseLemma m b
def Jk (m : Model) : Prop := ∀ b, m.knows b ↔ m.justified b ∧ m.tru b
def Nl (m : Model) : Prop := ∀ b, m.knows b ↔ m.justified b ∧ m.tru b ∧ NoFalseLemma m b
def An (m : Model) : Prop := ∃ c, ∀ b, m.knows b ↔ m.tru b ∧ m.holds c b
def Ks (m : Model) : Prop := m.mental m.knows
def Ji (m : Model) : Prop := ∀ b b', m.sameRefl b b' → (m.justified b ↔ m.justified b')
def Rl (m : Model) : Prop := ∀ b, m.justified b ↔ m.reliable b ∧ m.undefeated b
def Nd (m : Model) : Prop := ∀ b, m.justified (m.victim b) ↔ m.justified b
def Cv (m : Model) : Prop := ¬ m.justified m.norman
def Yc (m : Model) : Prop := ∃ b, m.unreflective b ∧ m.justified b
def Hr (m : Model) : Prop := ∀ b, m.justified b → ∃ r, m.reasonFor r b
def Ob (m : Model) : Prop := ∀ r b, m.reasonFor r b → ∃ b', r = m.asBel b'
def Fo (m : Model) : Prop :=
  ∃ b, m.justified b ∧ ¬ ∃ b', b' ≠ b ∧ m.reasonFor (m.asBel b') b
def Cr (m : Model) : Prop := m.coherenceAlone
def Iy (m : Model) : Prop := m.infiniteChain
def Ij (m : Model) : Prop := ∀ b, m.inductiveB b → m.justified b
def Nj (m : Model) : Prop := ∃ j, ¬ m.circular j
def Ie (m : Model) : Prop := m.ie
/-- Qc: passing hard tests gives a reason to prefer a theory to its rivals (bare primitive). -/
def Qc (m : Model) : Prop := m.qc
def Xe (m : Model) : Prop := m.xe
def Xr (m : Model) : Prop := ∃ b, m.notBiv b ∧ m.reliable b ∧ m.justified b ∧ ¬ m.favoured b
def Dr (m : Model) : Prop := m.dr
def Xo (m : Model) : Prop := m.xo
def Oo (m : Model) : Prop := m.mindIndep
def Up (m : Model) : Prop := ∃ o, m.unperceived o ∧ m.persists o
/-- Some mind that is not a creature perceives every object that no creature perceives. -/
def Yp (m : Model) : Prop :=
  ∃ g, ¬ m.creature g ∧ ∀ o, m.unperceived o → m.perceives g o

def Y (m : Model) : Prop := Theism.Y m.th
def Jn (m : Model) : Prop := Skeptic.Jn m.sk
def Xj (m : Model) : Prop := Skeptic.Xj m.sk
def Xt (m : Model) : Prop := Evidentialism.Xt m.ev
def Ee (m : Model) : Prop := Evidentialism.Ee m.ev
def Cx (m : Model) : Prop := Bank.Cx m.bank
def Bl (m : Model) : Prop := Bank.Bl m.bank
def Rx (m : Model) : Prop := Bank.Rx m.bank
def Sj (m : Model) : Prop := Perception.Sj m.perc

/-! ### Proven -/

/-- A belief whose reason is another belief is supported by that belief. -/
theorem NOBASIC (m : Model) : Hr m ∧ Ob m → ¬ Fo m := by
  intro ⟨hr, ob⟩ ⟨b, hj, hn⟩
  obtain ⟨r, hrb⟩ := hr b hj
  obtain ⟨b', rfl⟩ := ob r b hrb
  refine hn ⟨b', fun e => ?_, hrb⟩
  subst e
  exact m.reason_irrefl b' hrb

theorem EVIDENCENOTRUST (m : Model) : Ee m → ¬ Xt m :=
  Evidentialism.EVIDENCENOTRUST m.ev

/-! ### Concrete sub-models -/

def th0 : Theism.Model where
  C := { W := Unit, actual := (), better := fun _ _ => False,
         evil := fun _ => False, feasible := fun _ => True }
  Ev := Empty
  occurs := fun e _ => e.elim
  natural := fun _ => False
  evil_iff := fun _ => ⟨False.elim, fun ⟨e, _⟩ => e.elim⟩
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

/-- Invariant bank model: every knowledge sentence true everywhere. -/
def bank0 : Bank.Model where
  Ev := Unit
  Stakes := Unit
  Ctx := Unit
  ev := ()
  belief := True
  truth := True
  lowStakes := ()
  highStakes := ()
  lowSpeaker := ()
  highSpeaker := ()
  lowAssessor := ()
  highAssessor := ()
  holds := fun _ _ _ _ _ _ => True

/-- Contextualist bank model: truth depends on the speaker context. -/
def bankCx : Bank.Model where
  Ev := Unit
  Stakes := Unit
  Ctx := Bool
  ev := ()
  belief := True
  truth := True
  lowStakes := ()
  highStakes := ()
  lowSpeaker := true
  highSpeaker := false
  lowAssessor := true
  highAssessor := true
  holds := fun c _ _ _ _ _ => c = true

def perc0 : Perception.Model where
  Exp := Unit
  Obj := Unit
  veridical := fun _ => True
  perceives := fun _ _ => True
  partOf := fun _ _ => False
  direct := fun _ _ => False
  mindDep := fun _ => False
  someVeridical := ⟨(), (), trivial, trivial⟩
  perceivedIndep := fun _ _ _ _ h => h
  partDirect := fun _ _ h => h.elim

def sk0 : Skeptic.Model where
  Just := Empty
  restsOnPerc := fun _ => False
  percJustified := True
  basis := fun j => j.elim

def sk1 : Skeptic.Model where
  Just := Unit
  restsOnPerc := fun _ => False
  percJustified := True
  basis := fun _ h => h.elim

def ev0 : Evidentialism.Model where
  Reason := Unit
  Att := Unit
  practical := fun _ => False
  belief := fun _ => True
  makesRational := fun _ _ => False
  trustNotBiv := ()
  trust_belief := trivial

/-- Base model: nothing known or justified; only `true` is reliable. -/
def base : Model where
  Bel := Bool
  knows := fun _ => False
  justified := fun _ => False
  tru := fun _ => False
  reliable := fun b => b = true
  undefeated := fun _ => False
  lucky := fun _ => False
  inferredFrom := fun _ _ => False
  ordinary := fun _ => True
  notBiv := fun _ => True
  inductiveB := fun _ => True
  unreflective := fun _ => True
  favoured := fun _ => False
  sameRefl := fun _ _ => True
  victim := fun _ => false
  norman := true
  Reason := Bool
  asBel := id
  reasonFor := fun _ _ => False
  Cond := Unit
  holds := fun _ _ => False
  mental := fun _ => False
  coherenceAlone := False
  infiniteChain := False
  JInd := Unit
  circular := fun _ => True
  mindIndep := False
  Obj := Unit
  unperceived := fun _ => True
  persists := fun _ => False
  th := th0
  perceives := fun _ _ => False
  creature := fun _ => False
  ie := False
  qc := False
  xe := False
  dr := False
  xo := False
  bank := bank0
  perc := perc0
  sk := sk0
  ev := ev0
  victim_same := fun _ => trivial
  victim_unrel := fun _ h => Bool.noConfusion h
  norman_rel := rfl
  reason_irrefl := fun _ h => h

/-- Everything is known (justification untouched). -/
def mK : Model := { base with knows := fun _ => True }
/-- Everything is justified. -/
def mJ : Model := { base with justified := fun _ => True }
/-- Justified true belief is knowledge, and an admissible condition is met. -/
def mT : Model :=
  { base with knows := fun _ => True, justified := fun _ => True,
              tru := fun _ => True, holds := fun _ _ => True }

theorem rlBase : Rl base := fun _ => ⟨False.elim, fun ⟨_, h⟩ => h⟩

theorem NOBASIC_atoms : (∃ m : Model, Fo m) ∧ (∃ m : Model, Hr m) ∧ (∃ m : Model, Ob m) :=
  ⟨⟨mJ, true, trivial, fun ⟨_, _, h⟩ => h⟩, ⟨base, fun _ h => h.elim⟩, ⟨base, fun _ _ h => h.elim⟩⟩

theorem notRlJ : ¬ Rl mJ := fun hr => ((hr true).1 trivial).2

/-! ### Independent -/

theorem KCLOSURE_can : ∃ m : Model, Kw m → X m :=
  ⟨base, fun ⟨_, _, h⟩ => h.elim⟩
theorem KCLOSURE_cannot : ∃ m : Model, ¬(Kw m → X m) :=
  ⟨{ base with knows := fun b => b = true, notBiv := fun b => b = false },
   fun h => by
     obtain ⟨b, h1, h2⟩ := h ⟨true, trivial, rfl⟩
     subst h1
     exact Bool.noConfusion h2⟩

theorem INFALLSKEP_can : ∃ m : Model, Fj m ∨ ¬Kw m :=
  ⟨base, Or.inr fun ⟨_, _, h⟩ => h⟩
theorem INFALLSKEP_cannot : ∃ m : Model, ¬(Fj m ∨ ¬Kw m) :=
  ⟨mK, fun h => h.elim (fun ⟨_, hj, _⟩ => hj) (fun hk => hk ⟨true, trivial, trivial⟩)⟩

theorem GETTIERCASE_can : ∃ m : Model, Fj m → Gl m :=
  ⟨base, fun ⟨_, h, _⟩ => h.elim⟩
theorem GETTIERCASE_cannot : ∃ m : Model, ¬(Fj m → Gl m) :=
  ⟨mJ, fun h => let ⟨_, _, ht, _⟩ := h ⟨true, trivial, id⟩; ht⟩

theorem BARNCASE_can : ∃ m : Model, Fj m → Br m :=
  ⟨base, fun ⟨_, h, _⟩ => h.elim⟩
theorem BARNCASE_cannot : ∃ m : Model, ¬(Fj m → Br m) :=
  ⟨mJ, fun h => let ⟨_, _, ht, _⟩ := h ⟨true, trivial, id⟩; ht⟩

theorem ANTILUCK_can : ∃ m : Model, ¬(Gl m ∧ Jk m) ∧ ¬(Br m ∧ (Jk m ∨ Nl m)) :=
  ⟨base, fun ⟨⟨_, h, _⟩, _⟩ => h, fun ⟨⟨_, h, _⟩, _⟩ => h⟩
/-- A Gettier case where the lucky justified true belief counts as knowledge. -/
theorem ANTILUCK_cannot : ∃ m : Model, ¬(¬(Gl m ∧ Jk m) ∧ ¬(Br m ∧ (Jk m ∨ Nl m))) :=
  ⟨{ base with justified := fun _ => True, tru := fun b => b = true,
               lucky := fun _ => True, inferredFrom := fun b l => b = true ∧ l = false,
               knows := fun b => b = true },
   fun ⟨h1, _⟩ => h1 ⟨⟨true, trivial, rfl, trivial, false, ⟨rfl, rfl⟩, trivial,
                        fun h => Bool.noConfusion h⟩,
                       fun _ => ⟨fun h => ⟨trivial, h⟩, fun ⟨_, h⟩ => h⟩⟩⟩

theorem JTB_can : ∃ m : Model, An m ∧ Jk m :=
  ⟨mT, ⟨(), fun _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩⟩,
       fun _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩⟩
theorem JTB_cannot : ∃ m : Model, ¬(An m ∧ Jk m) :=
  ⟨mK, fun ⟨_, h⟩ => ((h true).1 trivial).1⟩

theorem NOFALSELEMMA_can : ∃ m : Model, An m ∧ Nl m :=
  ⟨mT, ⟨(), fun _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩⟩,
       fun _ => ⟨fun _ => ⟨trivial, trivial, fun _ h => h.elim⟩, fun _ => trivial⟩⟩
theorem NOFALSELEMMA_cannot : ∃ m : Model, ¬(An m ∧ Nl m) :=
  ⟨mK, fun ⟨_, h⟩ => ((h true).1 trivial).1⟩

theorem NOCONJANALYSIS_can : ∃ m : Model, Ks m → ¬An m :=
  ⟨base, fun h => h.elim⟩
theorem NOCONJANALYSIS_cannot : ∃ m : Model, ¬(Ks m → ¬An m) :=
  ⟨{ mT with mental := fun _ => True },
   fun h => h trivial ⟨(), fun _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩⟩⟩

theorem RIVALJ_can : ∃ m : Model, ¬(Ji m ∧ Rl m) :=
  ⟨{ base with justified := fun b => b = true, undefeated := fun _ => True },
   fun ⟨hji, _⟩ => Bool.noConfusion ((hji true false trivial).1 rfl)⟩
theorem RIVALJ_cannot : ∃ m : Model, ¬¬(Ji m ∧ Rl m) :=
  ⟨base, fun h => h ⟨fun _ _ _ => Iff.rfl, rlBase⟩⟩

theorem DEMONREL_can : ∃ m : Model, Rl m → ¬Nd m :=
  ⟨mJ, fun hr => (notRlJ hr).elim⟩
theorem DEMONREL_cannot : ∃ m : Model, ¬(Rl m → ¬Nd m) :=
  ⟨base, fun h => h rlBase fun _ => Iff.rfl⟩

theorem CLAIRVOYREL_can : ∃ m : Model, Rl m → ¬Cv m :=
  ⟨mJ, fun hr => (notRlJ hr).elim⟩
theorem CLAIRVOYREL_cannot : ∃ m : Model, ¬(Rl m → ¬Cv m) :=
  ⟨base, fun h => h rlBase id⟩

theorem ACCESSKIDS_can : ∃ m : Model, Ji m → ¬Yc m :=
  ⟨base, fun _ ⟨_, _, h⟩ => h⟩
theorem ACCESSKIDS_cannot : ∃ m : Model, ¬(Ji m → ¬Yc m) :=
  ⟨mJ, fun h => h (fun _ _ _ => Iff.rfl) ⟨true, trivial, trivial⟩⟩

theorem RELNOREASON_can : ∃ m : Model, Rl m → ¬Hr m :=
  ⟨mJ, fun hr => (notRlJ hr).elim⟩
theorem RELNOREASON_cannot : ∃ m : Model, ¬(Rl m → ¬Hr m) :=
  ⟨base, fun h => h rlBase fun _ hj => hj.elim⟩

theorem RELINDUCT_can : ∃ m : Model, Rl m → Ij m :=
  ⟨mJ, fun _ _ _ => trivial⟩
theorem RELINDUCT_cannot : ∃ m : Model, ¬(Rl m → Ij m) :=
  ⟨base, fun h => h rlBase true trivial⟩

theorem KNEEDSJ_can : ∃ m : Model, Kw m → Js m :=
  ⟨base, fun ⟨_, _, h⟩ => h.elim⟩
theorem KNEEDSJ_cannot : ∃ m : Model, ¬(Kw m → Js m) :=
  ⟨mK, fun h => let ⟨_, hj⟩ := h ⟨true, trivial, trivial⟩; hj⟩

theorem notSelf (b : Bool) : (!b) ≠ b := by cases b <;> decide

theorem REGRESS_can : ∃ m : Model, Js m → Fo m ∨ Cr m ∨ Iy m :=
  ⟨base, fun ⟨_, h⟩ => h.elim⟩
/-- Every justified belief has another belief as its reason; no basic
belief, and coherence and infinite chains do not justify. -/
theorem REGRESS_cannot : ∃ m : Model, ¬(Js m → Fo m ∨ Cr m ∨ Iy m) :=
  ⟨{ base with justified := fun _ => True, reasonFor := fun r b => r ≠ b,
               reason_irrefl := fun _ h => h rfl },
   fun h => match h ⟨true, trivial⟩ with
     | .inl ⟨b, _, hn⟩ => hn ⟨!b, notSelf b, notSelf b⟩
     | .inr (.inl h) => h
     | .inr (.inr h) => h⟩

theorem NEEDSNONCIRC_can : ∃ m : Model, Ij m → Nj m :=
  ⟨base, fun h => (h true trivial).elim⟩
theorem NEEDSNONCIRC_cannot : ∃ m : Model, ¬(Ij m → Nj m) :=
  ⟨mJ, fun h => let ⟨_, hc⟩ := h (fun _ _ => trivial); hc trivial⟩

theorem IBEIND_can : ∃ m : Model, ¬Ij m → ¬Ie m :=
  ⟨base, fun _ h => h⟩
theorem IBEIND_cannot : ∃ m : Model, ¬(¬Ij m → ¬Ie m) :=
  ⟨{ base with ie := True }, fun h => h (fun hi => hi true trivial) trivial⟩

theorem PREFERNEEDSIND_can : ∃ m : Model, ¬Ij m → ¬Qc m :=
  ⟨base, fun _ h => h⟩
theorem PREFERNEEDSIND_cannot : ∃ m : Model, ¬(¬Ij m → ¬Qc m) :=
  ⟨{ base with qc := True }, fun h => h (fun hi => hi true trivial) trivial⟩

theorem ABDUCTIONNEEDSIBE_can : ∃ m : Model, Xe m → Ie m :=
  ⟨base, fun h => h⟩
theorem ABDUCTIONNEEDSIBE_cannot : ∃ m : Model, ¬(Xe m → Ie m) :=
  ⟨{ base with xe := True }, fun h => h trivial⟩

theorem ACCESSNOPROCESS_can : ∃ m : Model, Ji m → ¬Xr m :=
  ⟨base, fun _ ⟨_, _, _, h, _⟩ => h⟩
theorem ACCESSNOPROCESS_cannot : ∃ m : Model, ¬(Ji m → ¬Xr m) :=
  ⟨mJ, fun h => h (fun _ _ _ => Iff.rfl) ⟨true, trivial, rfl, trivial, id⟩⟩

theorem THREESOURCES_can : ∃ m : Model, Xj m → Xe m ∨ Xr m ∨ Xt m :=
  ⟨base, fun ⟨j, _⟩ => j.elim⟩
theorem THREESOURCES_cannot : ∃ m : Model, ¬(Xj m → Xe m ∨ Xr m ∨ Xt m) :=
  ⟨{ base with sk := sk1 },
   fun h => match h ⟨(), id⟩ with
     | .inl x => x
     | .inr (.inl ⟨_, _, _, hj, _⟩) => hj
     | .inr (.inr ⟨_, hp, _⟩) => hp⟩

theorem KNOWNEEDSNOTBIV_can : ∃ m : Model, Kw m → Jn m :=
  ⟨base, fun ⟨_, _, h⟩ => h.elim⟩
theorem KNOWNEEDSNOTBIV_cannot : ∃ m : Model, ¬(Kw m → Jn m) :=
  ⟨mK, fun h => let ⟨j⟩ := h ⟨true, trivial, trivial⟩; j.elim⟩

theorem cxBank : Cx { base with bank := bankCx } :=
  ⟨true, false, true, (), True, True, (), fun hi => Bool.noConfusion (hi.1 rfl)⟩
theorem notCxBase : ¬ Cx base := fun ⟨_, _, _, _, _, _, _, h⟩ => h Iff.rfl

theorem CXNODISAGREE_can : ∃ m : Model, Cx m → ¬Dr m :=
  ⟨base, fun h => (notCxBase h).elim⟩
theorem CXNODISAGREE_cannot : ∃ m : Model, ¬(Cx m → ¬Dr m) :=
  ⟨{ base with bank := bankCx, dr := True }, fun h => h cxBank trivial⟩

theorem CXANSWER_can : ∃ m : Model, Cx m → Xo m :=
  ⟨base, fun h => (notCxBase h).elim⟩
theorem CXANSWER_cannot : ∃ m : Model, ¬(Cx m → Xo m) :=
  ⟨{ base with bank := bankCx }, fun h => h cxBank⟩

theorem INVARIANTANSWER_can : ∃ m : Model, Bl m ∧ ¬Cx m ∧ ¬Rx m → Kw m :=
  ⟨mK, fun _ => ⟨true, trivial, trivial⟩⟩
/-- The low-stakes sentence is true in every context, yet nothing is known. -/
theorem INVARIANTANSWER_cannot : ∃ m : Model, ¬(Bl m ∧ ¬Cx m ∧ ¬Rx m → Kw m) :=
  ⟨base, fun h =>
     match h ⟨trivial, notCxBase, fun ⟨_, _, _, _, _, _, _, h⟩ => h Iff.rfl⟩ with
     | ⟨_, _, hk⟩ => hk⟩

theorem DISQUOTATION_can : ∃ m : Model, Xo m → X m :=
  ⟨base, fun h => h.elim⟩
/-- The ordinary 'we know we are not brains in vats' is true, yet we do not know it. -/
theorem DISQUOTATION_cannot : ∃ m : Model, ¬(Xo m → X m) :=
  ⟨{ base with xo := True }, fun h => match h trivial with | ⟨_, _, hk⟩ => hk⟩

theorem VEILSKEPTIC_can : ∃ m : Model, Oo m ∧ Sj m → ¬Kw m :=
  ⟨base, fun ⟨h, _⟩ _ => h⟩
theorem VEILSKEPTIC_cannot : ∃ m : Model, ¬(Oo m ∧ Sj m → ¬Kw m) :=
  ⟨{ base with mindIndep := True, knows := fun _ => True },
   fun h => h ⟨trivial, fun _ _ hd => hd.elim⟩ ⟨true, trivial, trivial⟩⟩

theorem PERCEIVEDBYGOD_can : ∃ m : Model, ¬Oo m ∧ Up m → Yp m :=
  ⟨base, fun ⟨_, _, _, h⟩ => h.elim⟩
theorem PERCEIVEDBYGOD_cannot : ∃ m : Model, ¬(¬Oo m ∧ Up m → Yp m) :=
  ⟨{ base with persists := fun _ => True },
   fun h => let ⟨_, _, hp⟩ := h ⟨id, (), trivial, trivial⟩; hp () trivial⟩

theorem PERCEIVERISGOD_can : ∃ m : Model, Yp m → Y m :=
  ⟨base, fun ⟨_, _, hp⟩ => (hp () trivial).elim⟩
/-- A mind that is no creature perceives every unperceived object, and there is no God. -/
theorem PERCEIVERISGOD_cannot : ∃ m : Model, ¬(Yp m → Y m) :=
  ⟨{ base with perceives := fun _ _ => True },
   fun h => let ⟨_, he, _⟩ := h ⟨(), id, fun _ _ => trivial⟩; he⟩

end AEKnow

/-! ## Parity: epistemic and moral reasons -/

namespace AEParity

structure Model where
  Fact : Type
  epistemic : Fact → Prop   -- a normative fact about what to believe
  t : Prop                  -- T, owned by AuditEthics
  z : Prop                  -- Z, owned by AuditMind

def T (m : Model) : Prop := m.t
def Z (m : Model) : Prop := m.z
def W (m : Model) : Prop := ∃ f, m.epistemic f

def mk (t e z : Prop) : Model := ⟨Unit, fun _ => e, t, z⟩

theorem PARITY_can : ∃ m : Model, ¬T m → ¬W m :=
  ⟨mk True True False, fun h => (h trivial).elim⟩
theorem PARITY_cannot : ∃ m : Model, ¬(¬T m → ¬W m) :=
  ⟨mk False True False, fun h => h id ⟨(), trivial⟩⟩

theorem EPNONNAT_can : ∃ m : Model, W m → Z m :=
  ⟨mk False False False, fun ⟨_, h⟩ => h⟩
theorem EPNONNAT_cannot : ∃ m : Model, ¬(W m → Z m) :=
  ⟨mk False True False, fun h => h ⟨(), trivial⟩⟩

end AEParity

/-! ## A priori knowledge, analyticity, revision -/

namespace AEApriori

structure Model where
  math : Math.Model
  ap : APriori.Model
  rev : Revision.Model
  ad : Prop     -- a principled analytic-synthetic distinction exists
  ys : Prop     -- some a priori knowledge is of synthetic truths

def Km (m : Model) : Prop := Math.Km m.math
def Ap (m : Model) : Prop := APriori.Ap m.ap
def Im (m : Model) : Prop := Revision.Im m.rev
def Ad (m : Model) : Prop := m.ad
def Ys (m : Model) : Prop := m.ys

def mathM (k : Prop) : Math.Model where
  Stmt := Unit
  Obj := Unit
  about := fun _ _ => True
  says := fun _ _ => True
  game := False
  Arith := fun _ => True
  FromLogic := fun _ => True
  Knows := fun _ => k
  twoPlusTwo := ()
  twoPlusTwo_arith := trivial
  fromLogic_true := fun _ _ => ⟨(), trivial, trivial⟩
  factive := fun _ _ => ⟨(), trivial, trivial⟩

/-- One item of knowledge; `a`: it is a priori; `g`: it is about geometry. -/
def apM (a g : Prop) : APriori.Model :=
  ⟨Unit, fun _ => a, fun _ => g, fun _ => True⟩

def revM (i : Prop) : Revision.Model := ⟨Unit, Unit, fun _ => True, fun _ _ => i⟩

def mk (k a i d : Prop) : Model := ⟨mathM k, apM a True, revM i, d, False⟩

theorem MATHAP_can : ∃ m : Model, Km m → Ap m :=
  ⟨mk False False False False, fun ⟨_, h⟩ => h.elim⟩
theorem MATHAP_cannot : ∃ m : Model, ¬(Km m → Ap m) :=
  ⟨mk True False False False, fun h => let ⟨_, hk⟩ := h ⟨(), trivial⟩; hk⟩

theorem APDISTINCTION_can : ∃ m : Model, Ap m → Ad m :=
  ⟨mk False False False False, fun ⟨_, h⟩ => h⟩
theorem APDISTINCTION_cannot : ∃ m : Model, ¬(Ap m → Ad m) :=
  ⟨mk False True False False, fun h => h ⟨(), trivial⟩⟩

theorem EMPIRICISM_can : ∃ m : Model, ¬Ys m :=
  ⟨mk False False False False, fun h => h⟩
theorem EMPIRICISM_cannot : ∃ m : Model, ¬¬Ys m :=
  ⟨{ mk False False False False with ys := True }, fun h => h trivial⟩

theorem MATHSYNTHETIC_can : ∃ m : Model, Km m ∧ Ap m → Ys m :=
  ⟨mk False False False False, fun ⟨⟨_, h⟩, _⟩ => h.elim⟩
/-- Mathematics known a priori, and all a priori knowledge analytic (logical empiricism). -/
theorem MATHSYNTHETIC_cannot : ∃ m : Model, ¬(Km m ∧ Ap m → Ys m) :=
  ⟨mk True True False False, fun h => h ⟨⟨(), trivial⟩, ⟨(), trivial⟩⟩⟩

theorem ANALYTICFIXED_can : ∃ m : Model, Ad m → ¬Im m :=
  ⟨mk False False False False, fun h _ => h⟩
theorem ANALYTICFIXED_cannot : ∃ m : Model, ¬(Ad m → ¬Im m) :=
  ⟨mk False False True True, fun h => h trivial (fun _ => ⟨(), trivial⟩)⟩

theorem APUNREV_can : ∃ m : Model, Ap m → ¬Im m :=
  ⟨mk False False False False, fun ⟨_, h⟩ _ => h⟩
theorem APUNREV_cannot : ∃ m : Model, ¬(Ap m → ¬Im m) :=
  ⟨mk False True True False, fun h => h ⟨(), trivial⟩ (fun _ => ⟨(), trivial⟩)⟩

end AEApriori

/-! ## Concept learning and innateness -/

namespace AEConcepts

structure Model where
  Concept : Type
  has : Concept → Prop        -- we have the concept
  learned : Concept → Prop    -- we learned it from experience
  usedFirst : Concept → Prop  -- learning it tested a hypothesis that already uses it

def Hy (m : Model) : Prop := ∀ c, m.learned c → m.usedFirst c
def Ni (m : Model) : Prop := ∃ c, m.has c ∧ ¬ m.learned c

def mk (l : Prop) : Model := ⟨Unit, fun _ => True, fun _ => l, fun _ => True⟩

theorem LEARNNATIVE_can : ∃ m : Model, Hy m → Ni m :=
  ⟨mk False, fun _ => ⟨(), trivial, id⟩⟩
/-- Every concept is learned by testing a hypothesis that already uses it
(possession in a weaker sense need not precede learning). -/
theorem LEARNNATIVE_cannot : ∃ m : Model, ¬(Hy m → Ni m) :=
  ⟨mk True, fun h => let ⟨_, _, hl⟩ := h (fun _ _ => trivial); hl trivial⟩

end AEConcepts

/-! ## Belief, credence and the lottery -/

namespace AELottery

/-- Meaning postulate: `conj` is conjunction. "More basic" is a primitive
of the model (`belFirst`); the threshold thesis does not fix it. -/
structure Model where
  P : Type                     -- propositions
  World : Type
  tr : World → P → Prop
  conj : P → P → P
  cred : P → Nat               -- rational credence, per mille
  t : Nat                      -- belief threshold, per mille
  ratBel : P → Prop            -- it is rational to believe p
  belFirst : Prop              -- belief is more basic than credence
  credsAreBeliefs : Prop       -- credences are beliefs about probabilities
  conj_tr : ∀ w p q, tr w (conj p q) ↔ tr w p ∧ tr w q

def Fc (m : Model) : Prop := ∀ p, m.ratBel p ↔ m.t < m.cred p
def Cj (m : Model) : Prop := ∀ p q, m.ratBel p → m.ratBel q → m.ratBel (m.conj p q)
def Cb (m : Model) : Prop := ∃ w, ∀ p, m.ratBel p → m.tr w p
def Bb (m : Model) : Prop := m.credsAreBeliefs
def Bk (m : Model) : Prop := m.belFirst

/-- One proposition, one world, credence 0, threshold 0, nothing rationally believed. -/
def l0 : Model where
  P := Unit
  World := Unit
  tr := fun _ _ => True
  conj := fun _ _ => ()
  cred := fun _ => 0
  t := 0
  ratBel := fun _ => False
  belFirst := False
  credsAreBeliefs := False
  conj_tr := fun _ _ _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩

/-- The threshold is never crossed and nothing is believed: Lockean. -/
theorem fcL0 : Fc l0 := fun _ => ⟨False.elim, fun h => Nat.lt_irrefl 0 h⟩

theorem LOTTERYPARADOX_can : ∃ m : Model, Fc m ∧ Cj m → ¬Cb m :=
  ⟨{ l0 with ratBel := fun _ => True },
   fun ⟨h, _⟩ _ => Nat.lt_irrefl 0 ((h ()).1 trivial)⟩
/-- Lockean and stable: every belief set is consistent (Leitgeb-style denial). -/
theorem LOTTERYPARADOX_cannot : ∃ m : Model, ¬(Fc m ∧ Cj m → ¬Cb m) :=
  ⟨l0, fun h => h ⟨fcL0, fun _ _ h => h.elim⟩ ⟨(), fun _ _ => trivial⟩⟩

theorem THRESHOLDBASIC_can : ∃ m : Model, Fc m → ¬Bk m :=
  ⟨l0, fun _ h => h⟩
/-- Belief is credence above the threshold, yet belief is the more basic state. -/
theorem THRESHOLDBASIC_cannot : ∃ m : Model, ¬(Fc m → ¬Bk m) :=
  ⟨{ l0 with belFirst := True }, fun h => h fcL0 trivial⟩

theorem BELIEFFIRST_can : ∃ m : Model, Bk m :=
  ⟨{ l0 with belFirst := True }, trivial⟩
theorem BELIEFFIRST_cannot : ∃ m : Model, ¬Bk m :=
  ⟨l0, fun h => h⟩

theorem BELIEFROUTE_can : ∃ m : Model, Bk m → Bb m :=
  ⟨l0, fun h => h.elim⟩
/-- Belief first, yet credences are not beliefs about probabilities. -/
theorem BELIEFROUTE_cannot : ∃ m : Model, ¬(Bk m → Bb m) :=
  ⟨{ l0 with belFirst := True }, fun h => h trivial⟩

end AELottery

/-! ## Uniqueness, permissivism and peer disagreement -/

namespace AEDisagree

structure Model where
  Ev : Type                         -- bodies of evidence
  Pr : Type                         -- propositions
  Att : Type                        -- doxastic attitudes
  rational : Ev → Pr → Att → Prop   -- the evidence makes the attitude to p rational
  byLuck : Ev → Pr → Prop           -- luck alone fixes which rational attitude one holds
  Dis : Type                        -- peer disagreements
  aboutDisagreement : Dis → Prop    -- the dispute is about how to respond to disagreement
  equalWeight : Dis → Prop          -- one ought to give the peer's view equal weight in it

def Un (m : Model) : Prop :=
  ∀ e p, ∃ a, m.rational e p a ∧ ∀ a', m.rational e p a' → a' = a
def Lu (m : Model) : Prop :=
  ∃ e p a a', a ≠ a' ∧ m.rational e p a ∧ m.rational e p a' ∧ m.byLuck e p
def Mg (m : Model) : Prop := ∃ d, m.aboutDisagreement d
def Eq (m : Model) : Prop := ∀ d, m.equalWeight d

/-- `att`: the attitude type; `dis`: the disagreements; every attitude
rational, no luck, equal weight everywhere. -/
def mk (att dis : Type) : Model :=
  ⟨Unit, Unit, att, fun _ _ _ => True, fun _ _ => False, dis, fun _ => True, fun _ => True⟩

theorem unUnit : Un (mk Unit Unit) := fun _ _ => ⟨(), trivial, fun _ _ => rfl⟩
theorem notUnBool : ¬ Un (mk Bool Unit) := fun hu =>
  let ⟨_, _, ha⟩ := hu () ()
  Bool.noConfusion ((ha true trivial).trans (ha false trivial).symm)

theorem PERMLUCK_can : ∃ m : Model, ¬Un m → Lu m :=
  ⟨mk Unit Unit, fun h => (h unUnit).elim⟩
/-- Permissive evidence, but standards, not luck, fix the attitude. -/
theorem PERMLUCK_cannot : ∃ m : Model, ¬(¬Un m → Lu m) :=
  ⟨mk Bool Unit, fun h => let ⟨_, _, _, _, _, _, _, hl⟩ := h notUnBool; hl⟩

theorem SELFUNDERMINE_can : ∃ m : Model, ¬(AEDisagree.Eq m ∧ Mg m) :=
  ⟨mk Unit Empty, fun ⟨_, d, _⟩ => d.elim⟩
theorem SELFUNDERMINE_cannot : ∃ m : Model, ¬¬(AEDisagree.Eq m ∧ Mg m) :=
  ⟨mk Unit Unit, fun h => h ⟨fun _ => trivial, (), trivial⟩⟩

theorem PERMSTEAD_can : ∃ m : Model, ¬Un m → ¬AEDisagree.Eq m :=
  ⟨mk Unit Unit, fun h => (h unUnit).elim⟩
theorem PERMSTEAD_cannot : ∃ m : Model, ¬(¬Un m → ¬AEDisagree.Eq m) :=
  ⟨mk Bool Unit, fun h => h notUnBool (fun _ => trivial)⟩

end AEDisagree

/-! ## Sleeping Beauty

Ought-credences as unnormalised Nat weights. On waking: heads-Monday `hm`,
tails-Monday `tm`, tails-Tuesday `tt`. After being told it is Monday:
heads `mh`, tails `mt`. The Monday credence is its own primitive, not the
conditional of the waking credence: double halfers deny conditionalization. -/

namespace AEBeauty

/-- Meaning postulates: each credence function has positive total weight. -/
structure Model where
  hm : Nat
  tm : Nat
  tt : Nat
  mh : Nat
  mt : Nat
  noNewEv : Prop   -- on waking she learns nothing new about the coin
  pos : 0 < hm + tm + tt
  posM : 0 < mh + mt

def Sp (m : Model) : Prop := 2 * m.hm = m.hm + m.tm + m.tt
def Ic (m : Model) : Prop := m.tm = m.tt
def Mh (m : Model) : Prop := m.mh = m.mt
def Nv (m : Model) : Prop := m.noNewEv

/-- Thirder weights 1:1:1, Monday 1:1. -/
def thirder (n : Prop) : Model :=
  ⟨1, 1, 1, 1, 1, n, by decide, by decide⟩

theorem NOCHANGE_can : ∃ m : Model, Nv m → Sp m :=
  ⟨thirder False, fun h => h.elim⟩
theorem NOCHANGE_cannot : ∃ m : Model, ¬(Nv m → Sp m) :=
  ⟨thirder True, fun h => absurd (h trivial) (by decide : ¬ (2 * 1 = 1 + 1 + 1))⟩

theorem THIRDER_can : ∃ m : Model, Ic m ∧ Mh m → ¬Sp m :=
  ⟨thirder True, fun _ h => absurd h (by decide : ¬ (2 * 1 = 1 + 1 + 1))⟩
/-- Double halfer: one half on waking, one half when told Monday. -/
theorem THIRDER_cannot : ∃ m : Model, ¬(Ic m ∧ Mh m → ¬Sp m) :=
  ⟨⟨2, 1, 1, 1, 1, True, by decide, by decide⟩, fun h => h ⟨rfl, rfl⟩ rfl⟩

end AEBeauty

/-! ## Transcendental idealism -/

namespace AEKant

structure Model where
  ap : APriori.Model
  td : Prop          -- space and time are features of things in themselves
  wg : Prop          -- the world in space and time had a start in time
  ik : Prop          -- space and time are forms of intuition
  kx : Prop          -- we know objects only as they appear in space and time
  Fact : Type        -- facts about things in themselves
  known : Fact → Prop
  intrinsic : Fact → Prop  -- about how they are in themselves, not how they affect us
  affects : Fact           -- the fact that they affect us, causing sensations

def Td (m : Model) : Prop := m.td
def Wg (m : Model) : Prop := m.wg
def Ik (m : Model) : Prop := m.ik
def Kx (m : Model) : Prop := m.kx
def Gw (m : Model) : Prop := APriori.Gw m.ap
def Kt (m : Model) : Prop := ∃ f, m.known f ∧ m.intrinsic f
def Ty (m : Model) : Prop := m.known m.affects

def k0 : Model where
  ap := AEApriori.apM False False
  td := False
  wg := False
  ik := False
  kx := False
  Fact := Unit
  known := fun _ => False
  intrinsic := fun _ => False
  affects := ()

theorem ANTINOMYTHESIS_can : ∃ m : Model, Td m → Wg m :=
  ⟨k0, fun h => h⟩
theorem ANTINOMYTHESIS_cannot : ∃ m : Model, ¬(Td m → Wg m) :=
  ⟨{ k0 with td := True }, fun h => h trivial⟩

theorem ANTINOMYANTITHESIS_can : ∃ m : Model, Td m → ¬Wg m :=
  ⟨k0, fun h _ => h⟩
theorem ANTINOMYANTITHESIS_cannot : ∃ m : Model, ¬(Td m → ¬Wg m) :=
  ⟨{ k0 with td := True, wg := True }, fun h => h trivial trivial⟩

theorem GEOMETRYIDEAL_can : ∃ m : Model, Gw m → Ik m :=
  ⟨k0, fun ⟨_, h, _⟩ => h⟩
theorem GEOMETRYIDEAL_cannot : ∃ m : Model, ¬(Gw m → Ik m) :=
  ⟨{ k0 with ap := AEApriori.apM True True }, fun h => h ⟨(), trivial, trivial⟩⟩

theorem ONLYFORMS_can : ∃ m : Model, Ik m → ¬Td m :=
  ⟨k0, fun h _ => h⟩
theorem ONLYFORMS_cannot : ∃ m : Model, ¬(Ik m → ¬Td m) :=
  ⟨{ k0 with ik := True, td := True }, fun h => h trivial trivial⟩

theorem HUMILITY_can : ∃ m : Model, Kx m ∧ ¬Td m → ¬Kt m :=
  ⟨k0, fun ⟨h, _⟩ _ => h⟩
theorem HUMILITY_cannot : ∃ m : Model, ¬(Kx m ∧ ¬Td m → ¬Kt m) :=
  ⟨{ k0 with kx := True, known := fun _ => True, intrinsic := fun _ => True },
   fun h => h ⟨trivial, id⟩ ⟨(), trivial, trivial⟩⟩

theorem AFFECTKNOW_can : ∃ m : Model, Ty m → Kt m :=
  ⟨k0, fun h => h.elim⟩
/-- We know that they affect us, but nothing intrinsic (Langton-style humility). -/
theorem AFFECTKNOW_cannot : ∃ m : Model, ¬(Ty m → Kt m) :=
  ⟨{ k0 with known := fun _ => True }, fun h => let ⟨_, _, hi⟩ := h trivial; hi⟩

end AEKant
