import Apriori
import Logic
import Reasons

/-!
# Premise audit: philosophy of language

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom and, per premise, either a proof
(`ID`) or two models (`ID_can`, `ID_cannot`) that show the definitions
leave the premise open.

Namespaces:
- `LangRef`: externalism, a priori access, names and reference (Wt is
  Apriori's `Frame.K` on the frame field `fr`).
- `LangProp`: propositions and their nature.
- `LangContent`: minimalism and contextualism about semantic content.
- `LangTruth`: theories of truth.
- `LangRule`: rule-following and what fixes meaning.
- `LangShow`: saying and showing in the picture theory.
- `LangExcept`: exceptionalism about logic.
-/

/-! ## Externalism, a priori access, names and reference -/

namespace LangRef

structure Model where
  Env : Type
  Content : Type
  contentIn : Env → Content       -- content of one intrinsic thinker's thought in environment e
  water : Content                 -- the content 'water'
  fr : Frame                      -- worlds left open by reflection alone (Apriori)
  hasAt : fr.W → Content → Prop   -- in world w we have thoughts with this content
  waterAt : fr.W → Prop           -- water exists in world w
  apk : Prop → Prop               -- we know a priori that p
  x : Prop                        -- X (owned by AuditEpistemology)
  W : Type                        -- possible worlds
  Obj : Type
  refAt : W → Obj                 -- what 'Aristotle' picks out, evaluated at w
  taught : Obj → W → Prop         -- o teaches Alexander in w
  Desc : Type
  assoc : Desc → Prop             -- speakers associate d with 'Aristotle'
  denot : Desc → W → Obj          -- what d picks out at w
  Name : Type
  ref : Name → Obj
  source : Name → Obj             -- the object at the start of the name's causal chain
  Mng : Type
  meaning : Name → Mng
  informative : Name → Name → Prop  -- 'n is n'' is informative
  hesperus : Name
  phosphorus : Name
  -- meaning postulates
  apk_factive : ∀ p, apk p → p    -- a priori knowledge is knowledge
  corefer : ref hesperus = ref phosphorus

/-- Ex: the content of our thoughts depends on the environment. -/
def Ex (m : Model) : Prop := ∃ e e', m.contentIn e ≠ m.contentIn e'

/-- Ea: externalism is knowable a priori. -/
def Ea (m : Model) : Prop := m.apk (Ex m)

/-- Wt: we know a priori that if we have water thoughts, water exists. -/
def Wt (m : Model) : Prop := Frame.K m.fr (fun w => m.hasAt w m.water → m.waterAt w)

/-- Pa: we know the content of our own thoughts a priori. -/
def Pa (m : Model) : Prop :=
  ∀ c, m.hasAt m.fr.actual c → m.apk (m.hasAt m.fr.actual c)

def X (m : Model) : Prop := m.x

/-- Ds: 'Aristotle' means the same as a description its speakers associate. -/
def Ds (m : Model) : Prop := ∃ d, m.assoc d ∧ ∀ w, m.refAt w = m.denot d w

/-- Md: Aristotle might not have taught Alexander. -/
def Md (m : Model) : Prop := ∃ w, ¬ m.taught (m.refAt w) w

/-- Ct: names refer to the source of their causal-historical chain. -/
def Ct (m : Model) : Prop := ∀ n, m.ref n = m.source n

/-- Mi: a name's meaning is just its referent: same referent, same meaning. -/
def Mi (m : Model) : Prop := ∀ n n', m.ref n = m.ref n' → m.meaning n = m.meaning n'

/-- Fp: 'Hesperus is Phosphorus' is informative, 'Hesperus is Hesperus' is not. -/
def Fp (m : Model) : Prop :=
  m.informative m.hesperus m.phosphorus ∧ ¬ m.informative m.hesperus m.hesperus

def base : Model where
  Env := Bool
  Content := Bool
  contentIn := fun _ => true
  water := true
  fr := ⟨Unit, (), fun _ _ => True⟩
  hasAt := fun _ _ => True
  waterAt := fun _ => True
  apk := fun p => p
  x := True
  W := Bool
  Obj := Bool
  refAt := fun _ => true
  taught := fun _ _ => True
  Desc := Unit
  assoc := fun _ => True
  denot := fun _ _ => true
  Name := Bool
  ref := fun _ => true
  source := fun _ => true
  Mng := Bool
  meaning := fun _ => true
  informative := fun _ _ => False
  hesperus := true
  phosphorus := false
  apk_factive := fun _ h => h
  corefer := rfl

/-- Two environments give two contents (Twin Earth). -/
def twin : Model := { base with contentIn := id }

theorem twin_ex : Ex twin := ⟨true, false, Bool.noConfusion⟩

theorem EXAPRIORI_can : ∃ m : Model, Ex m → Ea m := ⟨base, fun h => h⟩

theorem EXAPRIORI_cannot : ∃ m : Model, ¬ (Ex m → Ea m) :=
  ⟨{ twin with apk := fun _ => False, apk_factive := fun _ h => h.elim },
   fun h => h twin_ex⟩

theorem WATERCONDITIONAL_can : ∃ m : Model, Ea m → Wt m :=
  ⟨{ base with apk := fun _ => False, apk_factive := fun _ h => h.elim }, fun h => h.elim⟩

/-- Dry Earth: externalism is true and known, we have water thoughts, no water. -/
theorem WATERCONDITIONAL_cannot : ∃ m : Model, ¬ (Ea m → Wt m) :=
  ⟨{ twin with fr := dryEarth, hasAt := fun _ _ => True, waterAt := fun b => b = true },
   fun h => Bool.noConfusion (h twin_ex false trivial trivial)⟩

theorem SEMANTICNOBIV_can : ∃ m : Model, Ex m ∧ Pa m → X m := ⟨base, fun _ => trivial⟩

theorem SEMANTICNOBIV_cannot : ∃ m : Model, ¬ (Ex m ∧ Pa m → X m) :=
  ⟨{ twin with x := False }, fun h => h ⟨twin_ex, fun _ h => h⟩⟩

theorem MODALARG_can : ∃ m : Model, Ds m → ¬ Md m :=
  ⟨base, fun _ ⟨_, h⟩ => h trivial⟩

/-- A rigidified description ('the actual teacher of Alexander'). -/
theorem MODALARG_cannot : ∃ m : Model, ¬ (Ds m → ¬ Md m) :=
  ⟨{ base with taught := fun _ w => w = true },
   fun h => h ⟨(), trivial, fun _ => rfl⟩ ⟨false, Bool.noConfusion⟩⟩

theorem CAUSALREF_can : ∃ m : Model, ¬ Ds m → Ct m := ⟨base, fun _ _ => rfl⟩

theorem CAUSALREF_cannot : ∃ m : Model, ¬ (¬ Ds m → Ct m) :=
  ⟨{ base with assoc := fun _ => False, source := fun _ => false },
   fun h => Bool.noConfusion (h (fun ⟨_, ha, _⟩ => ha) true)⟩

theorem CAUSALEXT_can : ∃ m : Model, Ct m → Ex m := ⟨twin, fun _ => twin_ex⟩

theorem CAUSALEXT_cannot : ∃ m : Model, ¬ (Ct m → Ex m) :=
  ⟨base, fun h => let ⟨_, _, hne⟩ := h (fun _ => rfl); hne rfl⟩

theorem CAUSALMEANING_can : ∃ m : Model, Ct m → Mi m := ⟨base, fun _ _ _ _ => rfl⟩

/-- A causal theorist with Fregean senses: co-referring names, two meanings. -/
theorem CAUSALMEANING_cannot : ∃ m : Model, ¬ (Ct m → Mi m) :=
  ⟨{ base with meaning := id },
   fun h => Bool.noConfusion (h (fun _ => rfl) true false rfl)⟩

theorem MEANINGNOINFO_can : ∃ m : Model, Mi m → ¬ Fp m := ⟨base, fun _ ⟨h, _⟩ => h⟩

/-- Millian with a pragmatic account of informativeness (Salmon, Soames). -/
theorem MEANINGNOINFO_cannot : ∃ m : Model, ¬ (Mi m → ¬ Fp m) :=
  ⟨{ base with informative := fun n n' => n ≠ n' },
   fun h => h (fun _ _ _ => rfl) ⟨Bool.noConfusion, fun h => h rfl⟩⟩

end LangRef

/-! ## Propositions -/

namespace LangProp

structure Model where
  c : Coarse.Model
  a : ActTypes.Model
  Pn : Type                     -- candidate propositions: bearers of truth and falsity
  believed : Pn → Prop
  inference : Prop              -- the 'believes everything he says' inference is valid
  abstract : Prop               -- propositions are abstract objects
  structured : Prop             -- propositions have parts: meanings of sentence parts
  Struct : Type                 -- structures of meanings, such as ordered lists
  repByNature : Struct → Prop   -- s represents something as being some way by its nature alone
  understandInf : Prop          -- we can understand infinitely many propositions

/-- Qi: the inference from 'believes everything he says' is valid. -/
def Qi (m : Model) : Prop := m.inference

/-- Po: propositions exist: there are truth-bearers that we believe. -/
def Po (m : Model) : Prop := ∃ p, m.believed p

def Wz (m : Model) : Prop := Coarse.Wz m.c

def Aj (m : Model) : Prop := ActTypes.Aj m.a

/-- Sn: propositions are structured abstract objects. -/
def Sn (m : Model) : Prop := m.abstract ∧ m.structured

/-- Uq: propositions are abstract objects with no parts. -/
def Uq (m : Model) : Prop := m.abstract ∧ ¬ m.structured

/-- Ux: no structure of meanings represents by its nature alone. -/
def Ux (m : Model) : Prop := ∀ s, ¬ m.repByNature s

/-- Lg: we understand infinitely many propositions, and do so because they
are built from parts we understand. -/
def Lg (m : Model) : Prop := m.understandInf ∧ m.structured

/-- Coarse model with two distinct propositions true in the same worlds. -/
def fineC : Coarse.Model :=
  { W := Unit, Pn := Bool, holds := fun _ _ => True, Agent := Unit, Bel := fun _ _ => True }

/-- Act-type model in which no proposition is an act type. -/
def noActs : ActTypes.Model :=
  { Thing := Unit, Pn := Unit, thing := fun _ => (), rose := (), Act := fun _ => False,
    ActType := fun _ => False, Bearer := fun _ => True, pn_bearer := fun _ => trivial }

def base : Model where
  c := fineC
  a := noActs
  Pn := Unit
  believed := fun _ => True
  inference := True
  abstract := False
  structured := False
  Struct := Unit
  repByNature := fun _ => False
  understandInf := True

theorem PROPOSITIONSEXIST_can : ∃ m : Model, Qi m → Po m := ⟨base, fun _ => ⟨(), trivial⟩⟩

/-- Prior: the inference is valid, but no thing is said and believed. -/
theorem PROPOSITIONSEXIST_cannot : ∃ m : Model, ¬ (Qi m → Po m) :=
  ⟨{ base with Pn := Empty, believed := fun _ => True }, fun h => match h trivial with | ⟨p, _⟩ => nomatch p⟩

theorem PROPOSITIONKINDS_can : ∃ m : Model, Po m → Wz m ∨ Sn m ∨ Uq m ∨ Aj m :=
  ⟨{ base with Pn := Empty, believed := fun _ => True }, fun ⟨p, _⟩ => p.elim⟩

/-- Propositions exist but are of none of the four kinds. -/
theorem PROPOSITIONKINDS_cannot : ∃ m : Model, ¬ (Po m → Wz m ∨ Sn m ∨ Uq m ∨ Aj m) := by
  refine ⟨base, fun h => ?_⟩
  rcases h ⟨(), trivial⟩ with hw | ⟨hab, _⟩ | ⟨hab, _⟩ | haj
  · exact Bool.noConfusion (hw true false (fun _ => Iff.rfl))
  · exact hab
  · exact hab
  · exact haj ()

theorem STRUCTUREUNITY_can : ∃ m : Model, Sn m → ¬ Ux m := ⟨base, fun h => h.1.elim⟩

/-- King, Soames, Hanks: structured propositions that do not represent by nature. -/
theorem STRUCTUREUNITY_cannot : ∃ m : Model, ¬ (Sn m → ¬ Ux m) :=
  ⟨{ base with abstract := True, structured := True },
   fun h => h ⟨trivial, trivial⟩ (fun _ h => h)⟩

/-- Lg says propositions are built from parts; Uq says they have none. -/
theorem SIMPLEUNLEARNABLE (m : Model) : Uq m → ¬ Lg m :=
  fun ⟨_, hns⟩ ⟨_, hs⟩ => hns hs

theorem SIMPLEUNLEARNABLE_atoms : (∃ m : Model, Lg m) ∧ (∃ m : Model, Uq m) :=
  ⟨⟨{ base with structured := True }, trivial, trivial⟩,
   ⟨{ base with abstract := True }, trivial, id⟩⟩

end LangProp

/-! ## Semantic content: minimalism and contextualism -/

namespace LangContent

structure Model where
  b : Bank.Model
  Sent : Type
  Ctx : Type
  obvIdx : Sent → Prop          -- s contains an obvious indexical ('I', 'here', 'now')
  complete : Sent → Prop        -- the semantic content of s is a complete proposition
  shifts : Sent → Prop          -- the semantic content of s differs across contexts of use
  viaLimited : Sent → Prop      -- that shift runs only through a limited set of context-needing expressions
  saysTrue : Sent → Ctx → Prop  -- what an utterance of s in c says is true
  knowsSent : Sent              -- 'S knows that p'
  -- meaning postulates
  knows_not_obvious : ¬ obvIdx knowsSent
  knows_content : Bank.Cx b → shifts knowsSent  -- Bank's `holds` gives the semantic truth conditions of 'knows'

/-- Mn: every semantic content is complete and shifts only through obvious indexicals. -/
def Mn (m : Model) : Prop := ∀ s, m.complete s ∧ (m.shifts s → m.obvIdx s)

/-- Lk: some content shifts beyond obvious indexicals, but only through a limited set. -/
def Lk (m : Model) : Prop :=
  (∃ s, m.shifts s ∧ ¬ m.obvIdx s) ∧ ∀ s, m.shifts s → m.obvIdx s ∨ m.viaLimited s

/-- Ry: no sentence has truth conditions independent of its context of use. -/
def Ry (m : Model) : Prop := ∀ s, m.shifts s

/-- Kh: a sentence with no obvious indexical says something true in one context
and false in another. -/
def Kh (m : Model) : Prop :=
  ∃ s c c', ¬ m.obvIdx s ∧ m.saysTrue s c ∧ ¬ m.saysTrue s c'

def Cx (m : Model) : Prop := Bank.Cx m.b

/-- Bank model in which nothing depends on context. -/
def flatBank : Bank.Model :=
  { Ev := Unit, Stakes := Unit, Ctx := Unit, ev := (), belief := True, truth := True,
    lowStakes := (), highStakes := (), lowSpeaker := (), highSpeaker := (),
    lowAssessor := (), highAssessor := (), holds := fun _ _ _ _ _ _ => True }

theorem flat_noCx : ¬ Bank.Cx flatBank := fun ⟨_, _, _, _, _, _, _, h⟩ => h Iff.rfl

def base : Model where
  b := flatBank
  Sent := Unit
  Ctx := Bool
  obvIdx := fun _ => False
  complete := fun _ => True
  shifts := fun _ => False
  viaLimited := fun _ => False
  saysTrue := fun _ _ => True
  knowsSent := ()
  knows_not_obvious := id
  knows_content := fun h => (flat_noCx h).elim

theorem base_mn : Mn base := fun _ => ⟨trivial, False.elim⟩

theorem SEMANTICVIEWS_can : ∃ m : Model, Mn m ∨ Lk m ∨ Ry m := ⟨base, Or.inl base_mn⟩

/-- Some content is not a complete proposition (Bach), and no content shifts. -/
theorem SEMANTICVIEWS_cannot : ∃ m : Model, ¬ (Mn m ∨ Lk m ∨ Ry m) := by
  refine ⟨{ base with complete := fun _ => False }, fun h => ?_⟩
  rcases h with hmn | ⟨⟨_, hs, _⟩, _⟩ | hry
  · exact (hmn ()).1
  · exact hs
  · exact hry ()

theorem SHIFTCONTENT_can : ∃ m : Model, Kh m → ¬ Mn m :=
  ⟨base, fun ⟨_, _, _, _, _, h⟩ => (h trivial).elim⟩

/-- Cappelen & Lepore: what is said shifts, semantic content does not. -/
theorem SHIFTCONTENT_cannot : ∃ m : Model, ¬ (Kh m → ¬ Mn m) :=
  ⟨{ base with saysTrue := fun _ c => c = true },
   fun h => h ⟨(), true, false, id, rfl, Bool.noConfusion⟩ base_mn⟩

/-- 'knows' is not an obvious indexical, so under minimalism its content is fixed. -/
theorem MINIMALKNOWS (m : Model) : Mn m → ¬ Cx m :=
  fun hmn hcx => m.knows_not_obvious ((hmn _).2 (m.knows_content hcx))

end LangContent

/-! ## Theories of truth -/

namespace LangTruth

structure Model where
  t : Truth.Model
  f : Fitch.Model
  Fact : Type
  corr : t.Sent → Fact → Prop          -- s corresponds to fact x
  negative : Fact → Prop
  substantive : Prop                   -- truth is a substantive property
  idealAccept : (f.W → Prop) → Prop    -- p would be accepted at the ideal end of inquiry
  tcMeaning : Prop                     -- each sentence's meaning is given by its truth conditions

/-- Co: a statement is true iff (because) it corresponds to a fact. -/
def Co (m : Model) : Prop := ∀ s, m.t.Tr s ↔ ∃ x, m.corr s x

/-- Nf: negative facts exist. -/
def Nf (m : Model) : Prop := ∃ x, m.negative x

def Ts (m : Model) : Prop := Truth.Ts m.t

/-- Dh: truth is transparent and nothing more: not a substantive property. -/
def Dh (m : Model) : Prop := Truth.Ts m.t ∧ ¬ m.substantive

/-- Eh: a statement is true iff it would be accepted at the ideal end of inquiry. -/
def Eh (m : Model) : Prop := ∀ p, p m.f.actual ↔ m.idealAccept p

def Tc (m : Model) : Prop := m.tcMeaning

def Kb (m : Model) : Prop := Fitch.Kb m.f

/-- Each truth is known in the one world. -/
def knowAll : Fitch.Model :=
  { W := Unit, actual := (), K := fun p w => p w, factive := fun _ _ h => h,
    dist := fun _ _ _ h => ⟨h.1, h.2⟩ }

/-- Nothing is ever known. -/
def knowNone : Fitch.Model :=
  { W := Unit, actual := (), K := fun _ _ => False, factive := fun _ _ h => h.elim,
    dist := fun _ _ _ h => h.elim }

def base : Model where
  t := Truth.trivialModel
  f := knowAll
  Fact := Unit
  corr := fun _ _ => False
  negative := fun _ => True
  substantive := True
  idealAccept := fun p => p ()
  tcMeaning := True

theorem trivial_ts : Truth.Ts Truth.trivialModel := fun _ => ⟨Iff.rfl, Iff.rfl⟩

theorem base_co : Co base := fun _ => ⟨False.elim, fun ⟨_, h⟩ => h⟩

theorem TRUTHTHEORIES_can : ∃ m : Model, Co m ∨ Dh m ∨ Eh m := ⟨base, Or.inl base_co⟩

/-- Primitivism or pluralism: truth is none of the three. -/
theorem TRUTHTHEORIES_cannot : ∃ m : Model, ¬ (Co m ∨ Dh m ∨ Eh m) := by
  refine ⟨{ base with corr := fun _ _ => True, idealAccept := fun _ => False }, fun h => ?_⟩
  rcases h with hco | hdh | heh
  · exact ((hco ()).2 ⟨(), trivial⟩)
  · exact hdh.2 trivial
  · exact (heh (fun _ => True)).1 trivial

theorem CORRESPONDNEGATIVE_can : ∃ m : Model, Co m → Nf m := ⟨base, fun _ => ⟨(), trivial⟩⟩

/-- Correspondence without negative facts (e.g. totality facts). -/
theorem CORRESPONDNEGATIVE_cannot : ∃ m : Model, ¬ (Co m → Nf m) :=
  ⟨{ base with negative := fun _ => False }, fun h => let ⟨_, hn⟩ := h base_co; hn⟩

/-- Dh is defined as transparency plus nothing more. -/
theorem DEFLATIONTRANSPARENT (m : Model) : Dh m → Ts m := fun h => h.1

theorem DEFLATIONTRANSPARENT_atoms : (∃ m : Model, Dh m) ∧ (∃ m : Model, Ts m) :=
  ⟨⟨{ base with substantive := False }, trivial_ts, id⟩, ⟨base, trivial_ts⟩⟩

theorem DEFLATIONMEANING_can : ∃ m : Model, Dh m → ¬ Tc m := ⟨base, fun h => (h.2 trivial).elim⟩

/-- Deflationism with truth-conditional semantics (Williams 1999). -/
theorem DEFLATIONMEANING_cannot : ∃ m : Model, ¬ (Dh m → ¬ Tc m) :=
  ⟨{ base with substantive := False }, fun h => h ⟨trivial_ts, id⟩ trivial⟩

theorem EPISTEMICKNOWABLE_can : ∃ m : Model, Eh m → Kb m :=
  ⟨base, fun _ _ hp => ⟨(), hp⟩⟩

/-- Ideal acceptance that no one ever reaches as knowledge. -/
theorem EPISTEMICKNOWABLE_cannot : ∃ m : Model, ¬ (Eh m → Kb m) :=
  ⟨{ base with f := knowNone, idealAccept := fun p => p () },
   fun h => let ⟨_, hk⟩ := h (fun _ => Iff.rfl) (fun _ => True) trivial; hk⟩

end LangTruth

/-! ## Rule-following: what fixes meaning -/

namespace LangRule

structure Model where
  dy : Prop                     -- Dy (owned by AuditMind)
  Case : Type                   -- cases of applying the word
  caseOf : Nat → Case
  use : Case → Bool             -- how the speaker will apply the word
  disp : Case → Bool            -- how the speaker is disposed to apply it
  inner : Case → Bool           -- how an inner state (image, feeling) guides it
  comm : Case → Bool            -- how the community agrees in applying it
  correct : Case → Bool         -- how the word ought to be applied, given what it means
  State : Type
  finite : State → Prop         -- s is a state of a finite mind
  fixes : State → Prop          -- s by itself fixes `correct` on every case
  meaningState : State          -- the speaker's state of meaning the word
  isolated : Prop               -- a lifelong isolate could follow rules and mean
  -- meaning postulates
  caseOf_inj : ∀ i j, caseOf i = caseOf j → i = j   -- infinitely many cases
  speaker_finite : finite meaningState                -- speakers are finite minds

def Dy (m : Model) : Prop := m.dy

/-- Du: correct application is fixed by the speaker's dispositions. -/
def Du (m : Model) : Prop := ∀ c, m.correct c = m.disp c

/-- Is: correct application is fixed by an inner state. -/
def Is (m : Model) : Prop := ∀ c, m.correct c = m.inner c

/-- Ma: correct application is fixed by community agreement. -/
def Ma (m : Model) : Prop := ∀ c, m.correct c = m.comm c

/-- Mp: the speaker's meaning state fixes correct application by itself, and
nothing else fixes it. -/
def Mp (m : Model) : Prop := m.fixes m.meaningState ∧ ¬ Du m ∧ ¬ Is m ∧ ¬ Ma m

/-- Nm: meaning fixes how the word ought to be applied, which can part from how it will be. -/
def Nm (m : Model) : Prop := ∃ c, m.correct c ≠ m.use c

def Iz (m : Model) : Prop := m.isolated

/-- Fz: no state of a finite mind by itself fixes application to all cases. -/
def Fz (m : Model) : Prop := ∀ s, m.finite s → ¬ m.fixes s

def base : Model where
  dy := True
  Case := Nat
  caseOf := id
  use := fun _ => true
  disp := fun _ => true
  inner := fun _ => true
  comm := fun _ => true
  correct := fun _ => true
  State := Unit
  finite := fun _ => True
  fixes := fun _ => False
  meaningState := ()
  isolated := False
  caseOf_inj := fun _ _ h => h
  speaker_finite := trivial

theorem MEANINGFIXED_can : ∃ m : Model, Dy m → Du m ∨ Is m ∨ Ma m ∨ Mp m :=
  ⟨base, fun _ => Or.inl (fun _ => rfl)⟩

/-- Meaning is determinate, fixed by something off Kripke's list (e.g. naturalness). -/
theorem MEANINGFIXED_cannot : ∃ m : Model, ¬ (Dy m → Du m ∨ Is m ∨ Ma m ∨ Mp m) := by
  refine ⟨{ base with disp := fun _ => false, inner := fun _ => false,
                      comm := fun _ => false }, fun h => ?_⟩
  rcases h trivial with h | h | h | ⟨h, _⟩
  · exact Bool.noConfusion (h (0 : Nat))
  · exact Bool.noConfusion (h (0 : Nat))
  · exact Bool.noConfusion (h (0 : Nat))
  · exact h

theorem NORMDISPOSITION_can : ∃ m : Model, Nm m → ¬ Du m :=
  ⟨base, fun ⟨_, h⟩ => (h rfl).elim⟩

/-- Sophisticated dispositionalism: dispositions match correctness, actual use errs. -/
theorem NORMDISPOSITION_cannot : ∃ m : Model, ¬ (Nm m → ¬ Du m) :=
  ⟨{ base with use := fun _ => false },
   fun h => h ⟨(0 : Nat), Bool.noConfusion⟩ (fun _ => rfl)⟩

theorem COMMUNITYISOLATED_can : ∃ m : Model, Ma m → ¬ Iz m := ⟨base, fun _ h => h⟩

/-- Kripke (p. 110): Crusoe can be considered as one of a community. -/
theorem COMMUNITYISOLATED_cannot : ∃ m : Model, ¬ (Ma m → ¬ Iz m) :=
  ⟨{ base with isolated := True }, fun h => h (fun _ => rfl) trivial⟩

/-- The basic meaning fact is a finite speaker's state that fixes all cases. -/
theorem PRIMITIVEFINITE (m : Model) : Mp m → ¬ Fz m :=
  fun ⟨hfix, _⟩ hfz => hfz _ m.speaker_finite hfix

/-- Primitivism: the meaning state fixes all cases; dispositions, inner
states and the community all depart from correct use. -/
def primitive : Model :=
  { base with fixes := fun _ => True, disp := fun _ => false, inner := fun _ => false,
              comm := fun _ => false }

theorem PRIMITIVEFINITE_atoms : (∃ m : Model, Fz m) ∧ (∃ m : Model, Mp m) :=
  ⟨⟨base, fun _ _ h => h⟩,
   ⟨primitive, trivial, fun h => Bool.noConfusion (h (0 : Nat)),
    fun h => Bool.noConfusion (h (0 : Nat)), fun h => Bool.noConfusion (h (0 : Nat))⟩⟩

end LangRule

/-! ## Saying and showing -/

namespace LangShow

structure Model where
  Sent : Type
  Form : Type
  formOf : Sent → Form               -- the logical form s shares with what it depicts
  hasSense : Sent → Prop
  pictures : Sent → Prop             -- s depicts a possible state of affairs by sharing its form
  depictsForm : Sent → Form → Prop   -- s depicts logical form φ (s is about form)
  inTheory : Sent → Prop             -- s is a sentence of the picture theory
  insight : Prop                     -- the picture theory conveys insight
  -- meaning postulate: the theory is stated in sentences
  theory_nonempty : ∃ s, inTheory s

/-- Pj: a sentence has sense only if it pictures by sharing logical form. -/
def Pj (m : Model) : Prop := ∀ s, m.hasSense s → m.pictures s

/-- Lf: no sentence depicts the logical form it shares with what it depicts. -/
def Lf (m : Model) : Prop := ∀ s, ¬ m.depictsForm s (m.formOf s)

/-- Fh: some sentence about logical form has sense. -/
def Fh (m : Model) : Prop := ∃ s φ, m.depictsForm s φ ∧ m.hasSense s

/-- Tq: the picture theory has sense: each of its sentences does. -/
def Tq (m : Model) : Prop := ∀ s, m.inTheory s → m.hasSense s

def Ih (m : Model) : Prop := m.insight

def base : Model where
  Sent := Bool
  Form := Bool
  formOf := id
  hasSense := fun _ => False
  pictures := fun _ => False
  depictsForm := fun _ _ => False
  inTheory := fun _ => True
  insight := False
  theory_nonempty := ⟨true, trivial⟩

theorem FORMSENSELESS_can : ∃ m : Model, Pj m ∧ Lf m → ¬ Fh m :=
  ⟨base, fun _ ⟨_, _, _, h⟩ => h⟩

/-- Russell's hierarchy: a sentence depicts the form of another sentence, not its own. -/
theorem FORMSENSELESS_cannot : ∃ m : Model, ¬ (Pj m ∧ Lf m → ¬ Fh m) :=
  ⟨{ base with hasSense := fun _ => True
               pictures := fun _ => True
               depictsForm := fun s φ => φ ≠ s },
   fun h => h ⟨fun _ _ => trivial, fun _ h => h rfl⟩
     ⟨true, false, Bool.noConfusion, trivial⟩⟩

theorem SELFAPPLICATION_can : ∃ m : Model, ¬ Fh m → ¬ Tq m :=
  ⟨base, fun _ h => h true trivial⟩

/-- The theory's sentences have sense but are not about logical form. -/
theorem SELFAPPLICATION_cannot : ∃ m : Model, ¬ (¬ Fh m → ¬ Tq m) :=
  ⟨{ base with hasSense := fun _ => True },
   fun h => h (fun ⟨_, _, hd, _⟩ => hd) (fun _ _ => trivial)⟩

theorem SENSELESSEMPTY_can : ∃ m : Model, ¬ Tq m → ¬ Ih m := ⟨base, fun _ h => h⟩

/-- Ineffabilism (Geach, Hacker): nonsense that still conveys insight. -/
theorem SENSELESSEMPTY_cannot : ∃ m : Model, ¬ (¬ Tq m → ¬ Ih m) :=
  ⟨{ base with insight := True }, fun h => h (fun hq => hq true trivial) trivial⟩

end LangShow

/-! ## Exceptionalism about logic

EXCEPTIONALISM is independent. `Truth.El` (excluded middle is a law in
the language) and `Revision.Xl` (experience could make dropping a law
rational) share no primitive, so the definitions leave the bridge open. -/

namespace LangExcept

structure Model where
  t : Truth.Model
  r : Revision.Model

def El (m : Model) : Prop := Truth.El m.t

def Xl (m : Model) : Prop := Revision.Xl m.r

/-- A law of logic that no experience could make it rational to drop. -/
def fixedLogic : Revision.Model :=
  { Stmt := Unit, Exp := Unit, LawOfLogic := fun _ => True, rationalDrop := fun _ _ => False }

/-- Classical logic held a priori: excluded middle, nothing revisable. -/
theorem EXCEPTIONALISM_can : ∃ m : Model, El m → ¬ Xl m :=
  ⟨⟨Truth.fde, fixedLogic⟩, fun _ h => let ⟨_, h⟩ := h () trivial; h⟩

/-- Anti-exceptionalism (Quine, Williamson): excluded middle is a law, and
experience could still make dropping it rational. -/
theorem EXCEPTIONALISM_cannot : ∃ m : Model, ¬ (El m → ¬ Xl m) :=
  ⟨⟨Truth.fde, Revision.revisable⟩, fun h => h Truth.fde_El (fun _ _ => ⟨(), trivial⟩)⟩

end LangExcept
