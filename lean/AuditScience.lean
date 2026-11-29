import Logic
import Metaphysics
import Reasons
import Experience

/-!
# Premise audit: science, mathematics and aesthetics

Formula-checked file (see `leancheck.py`). Each premise is a bridge
between atoms. Its theorem says what the atom definitions settle:
- `ID`: the definitions prove it;
- `ID_can`, `ID_cannot`: two models show the definitions leave it open.

Namespaces (each atom has one `def` in this file):
- `SciMain`: abstract objects, scientific realism, universes of sets,
  philosophical method, aesthetic facts and aesthetic experience.
  They share the atoms Ao, Sr and Z.
- `SciFound`: foundations of mathematics.
- `SciQuantum`: interpretations of quantum mechanics.
- `SciSelection`: units of selection.
- `SciValues`: values in science.
- `SciAesthetic`: kinds of aesthetic experience (AESTHETICKINDS); `Ae`
  and `Av` from `Experience`, `Ax` from `SciMain`, over one experience type.
-/

namespace SciMain

/-- Primitives. Mathematical statements and objects (`Math.Model`), with
causal and spatiotemporal status of objects; scientific theories; universes
of sets (`Sets.Model`); items of knowledge (`APriori.Model`); aesthetic
experiences with their qualities; judgments of taste; candidate aesthetic
facts; aesthetic disagreements. No meaning postulates. -/
structure Model where
  math : Math.Model
  causal : math.Obj → Prop            -- it has causal powers
  located : math.Obj → Prop           -- it is in space and time
  Theory : Type
  best : Theory → Prop                -- one of our best current theories
  past : Theory → Prop                -- a past theory
  successful : Theory → Prop          -- predictively successful
  approxTrue : Theory → Prop          -- approximately true
  structTrue : Theory → Prop          -- approximately true about structure
  realistReason : Prop                -- we have good reason to believe the best theories approximately true
  mathIndispensable : Theory → Prop   -- its mathematics cannot be removed from it
  ibe : Prop                          -- inference to the best explanation is justified
  nonNatural : Prop                   -- non-natural facts exist (atom Z, owned elsewhere)
  sets : Sets.Model
  sameReals : sets.Universe → sets.Universe → Prop -- the two have the same sets of reals
  apri : APriori.Model
  scientific : apri.K → Prop          -- got by the methods of the natural sciences
  intuitionsEvidence : Prop
  intuitionsVary : Prop
  Exp : Type                          -- experiences
  aesthetic : Exp → Prop
  Quality : Type                      -- kinds of experiential character
  has : Exp → Quality → Prop
  introspectable : Quality → Prop     -- introspection can find it
  Judgment : Type                     -- judgments of taste
  better : Judgment → Judgment → Prop
  AFact : Type                        -- candidate aesthetic facts
  mindIndep : AFact → Prop            -- it obtains independently of minds
  Disagreement : Type                 -- aesthetic disagreements
  faultless : Disagreement → Prop     -- neither side makes a mistake

/-- Tm: mathematical statements are literally true. -/
def Tm (m : Model) : Prop := Math.Tm m.math
/-- Km: we have mathematical knowledge. -/
def Km (m : Model) : Prop := Math.Km m.math
/-- Abstract: not causal and not in space and time. -/
def Abstract (m : Model) (o : m.math.Obj) : Prop := ¬ m.causal o ∧ ¬ m.located o
/-- Ao: some mathematical object is abstract. -/
def Ao (m : Model) : Prop := ∃ o, Abstract m o
/-- Ix: the mathematics of each best theory cannot be removed from it. -/
def Ix (m : Model) : Prop := ∀ t, m.best t → m.mathIndispensable t
/-- Sr: each best theory is approximately true. -/
def Sr (m : Model) : Prop := ∀ t, m.best t → m.approxTrue t
/-- Su: each best theory is predictively successful. -/
def Su (m : Model) : Prop := ∀ t, m.best t → m.successful t
/-- Pf: some successful past theory is not even approximately true. -/
def Pf (m : Model) : Prop := ∃ t, m.past t ∧ m.successful t ∧ ¬ m.approxTrue t
/-- Ie: we may rely on inference to the best explanation. -/
def Ie (m : Model) : Prop := m.ibe
/-- Qs: each best theory is approximately true about structure. -/
def Qs (m : Model) : Prop := ∀ t, m.best t → m.structTrue t
/-- Qb: we have good reason to believe the best theories approximately true (bare primitive). -/
def Qb (m : Model) : Prop := m.realistReason
/-- Z: non-natural facts exist (bare primitive). -/
def Z (m : Model) : Prop := m.nonNatural
/-- Uw: exactly one universe of sets exists. -/
def Uw (m : Model) : Prop := Sets.Uw m.sets
/-- Cz: CH is determinately true or determinately false. -/
def Cz (m : Model) : Prop := Sets.Cz m.sets
/-- Mw: two universes of sets exist (each as real as the other), CH holds
in one and fails in the other. -/
def Mw (m : Model) : Prop :=
  ∃ v w, m.sets.exists_ v ∧ m.sets.exists_ w ∧ m.sets.ch v ∧ ¬ m.sets.ch w
/-- Sk: the concept fixes which sets of reals exist: all universes of sets
that exist agree on them. -/
def Sk (m : Model) : Prop :=
  ∀ v w, m.sets.exists_ v → m.sets.exists_ w → m.sameReals v w
/-- Py: some philosophical knowledge is a priori. -/
def Py (m : Model) : Prop := APriori.Py m.apri
/-- Mq: all philosophical knowledge comes by the methods of natural science. -/
def Mq (m : Model) : Prop := ∀ k, m.apri.philosophical k → m.scientific k
/-- Ia: intuitions about cases are evidence in philosophy. -/
def Ia (m : Model) : Prop := m.intuitionsEvidence
/-- Vv: intuitions vary with factors irrelevant to their truth. -/
def Vv (m : Model) : Prop := m.intuitionsVary
/-- q marks aesthetic experience off from every other kind: an experience
has q exactly when it is aesthetic. -/
def Distinctive (m : Model) (q : m.Quality) : Prop := ∀ e, m.aesthetic e ↔ m.has e q
/-- Ax: aesthetic experience is a kind of its own. -/
def Ax (m : Model) : Prop := ∃ q, Distinctive m q
/-- Nq: introspection finds no quality special to aesthetic experience. -/
def Nq (m : Model) : Prop := ¬ ∃ q, m.introspectable q ∧ Distinctive m q
/-- Bt: some judgment of taste is better than another. -/
def Bt (m : Model) : Prop := ∃ a b, m.better a b
/-- Af: some aesthetic fact obtains independently of minds. -/
def Af (m : Model) : Prop := ∃ f, m.mindIndep f
/-- Fd: every aesthetic disagreement is faultless. -/
def Fd (m : Model) : Prop := ∀ d, m.faultless d

/-! ### Proven -/

theorem PLURALINDETERMINATE (m : Model) : Mw m → ¬ Cz m :=
  fun ⟨v, w, hv, hw, hcv, hcw⟩ hcz =>
    hcz.elim (fun h => hcw (h w hw)) (fun h => h v hv hcv)

/-! ### Models for independence -/

/-- One statement, one object; the statement is true of it and known. -/
def mathM : Math.Model where
  Stmt := Unit
  Obj := Unit
  about _ _ := True
  says _ _ := True
  game := False
  Arith _ := True
  FromLogic _ := True
  Knows _ := True
  twoPlusTwo := ()
  twoPlusTwo_arith := trivial
  fromLogic_true _ _ := ⟨(), trivial, trivial⟩
  factive _ _ := ⟨(), trivial, trivial⟩

/-- Two universes `true` and `false`, with existence `e` and CH `c`. -/
def setsM (e c : Bool → Prop) : Sets.Model := { Universe := Bool, exists_ := e, ch := c }

/-- One item of knowledge: philosophical; a priori iff `ap`. -/
def apriM (ap : Prop) : APriori.Model :=
  { K := Unit, apriori := fun _ => ap, geometry := fun _ => True, philosophical := fun _ => True }

/-- Everything true: abstract objects, true best theory (`true`) and false
past theory (`false`), two universes that differ on CH, a distinctive
introspectable aesthetic quality. -/
def base : Model where
  math := mathM
  causal _ := False
  located _ := False
  Theory := Bool
  best t := t = true
  past t := t = false
  successful _ := True
  approxTrue _ := True
  structTrue _ := True
  realistReason := True
  mathIndispensable _ := True
  ibe := True
  nonNatural := True
  sets := setsM (fun _ => True) (fun b => b = true)
  sameReals _ _ := True
  apri := apriM True
  scientific _ := True
  intuitionsEvidence := True
  intuitionsVary := True
  Exp := Unit
  aesthetic _ := True
  Quality := Unit
  has _ _ := True
  introspectable _ := True
  Judgment := Unit
  better _ _ := True
  AFact := Unit
  mindIndep _ := True
  Disagreement := Unit
  faultless _ := True

/-- Mathematical objects are causal: no abstract objects. -/
def concrete : Model := { base with causal := fun _ => True }

/-- Only one universe of sets exists. -/
def oneUniverse : Model :=
  { base with sets := setsM (fun b => b = true) (fun _ => True), sameReals := fun _ _ => True }

/-- Two universes that agree on CH. -/
def twoAgree : Model :=
  { base with sets := setsM (fun _ => True) (fun _ => True), sameReals := fun _ _ => True }

theorem base_Tm : Tm base := ⟨(), (), trivial, trivial⟩
theorem base_Km : Km base := ⟨(), trivial⟩
theorem base_Ao : Ao base := ⟨(), id, id⟩
theorem concrete_not_Ao : ¬ Ao concrete := fun ⟨_, h, _⟩ => h trivial
theorem base_Mw : Mw base := ⟨true, false, trivial, trivial, rfl, Bool.false_ne_true⟩
theorem base_not_Uw : ¬ Uw base := fun ⟨v, _, h⟩ => by
  have h1 := h true trivial
  have h2 := h false trivial
  exact Bool.false_ne_true (h2.trans h1.symm)
theorem oneUniverse_Uw : Uw oneUniverse := ⟨true, rfl, fun _ h => h⟩
theorem twoAgree_not_Mw : ¬ Mw twoAgree := fun ⟨_, _, _, _, _, h⟩ => h trivial
theorem twoAgree_not_Uw : ¬ Uw twoAgree := fun ⟨v, _, h⟩ => by
  have h1 := h true trivial
  have h2 := h false trivial
  exact Bool.false_ne_true (h2.trans h1.symm)
theorem oneUniverse_not_Mw : ¬ Mw oneUniverse := fun ⟨_, _, _, _, _, hc⟩ => hc trivial
theorem base_Distinctive : Distinctive base () := fun _ => ⟨fun _ => trivial, fun _ => trivial⟩

theorem SEMUNIF_can : ∃ m : Model, Tm m → Ao m := ⟨base, fun _ => base_Ao⟩
theorem SEMUNIF_cannot : ∃ m : Model, ¬ (Tm m → Ao m) :=
  ⟨concrete, fun h => concrete_not_Ao (h base_Tm)⟩

theorem CAUSALK_can : ∃ m : Model, ¬ (Km m ∧ Tm m ∧ Ao m) :=
  ⟨concrete, fun ⟨_, _, h⟩ => concrete_not_Ao h⟩
theorem CAUSALK_cannot : ∃ m : Model, ¬ ¬ (Km m ∧ Tm m ∧ Ao m) :=
  ⟨base, fun h => h ⟨base_Km, base_Tm, base_Ao⟩⟩

theorem INDISPEXIST_can : ∃ m : Model, Ix m ∧ Sr m → Ao m := ⟨base, fun _ => base_Ao⟩
theorem INDISPEXIST_cannot : ∃ m : Model, ¬ (Ix m ∧ Sr m → Ao m) :=
  ⟨concrete, fun h => concrete_not_Ao (h ⟨fun _ _ => trivial, fun _ _ => trivial⟩)⟩

theorem ABSNAT_can : ∃ m : Model, Ao m → Z m := ⟨base, fun _ => trivial⟩
theorem ABSNAT_cannot : ∃ m : Model, ¬ (Ao m → Z m) :=
  ⟨{ base with nonNatural := False }, fun h => h base_Ao⟩

theorem NMA_can : ∃ m : Model, Su m ∧ Ie m → Sr m := ⟨base, fun _ _ _ => trivial⟩
theorem NMA_cannot : ∃ m : Model, ¬ (Su m ∧ Ie m → Sr m) :=
  ⟨{ base with approxTrue := fun _ => False },
    fun h => h ⟨fun _ _ => trivial, trivial⟩ true rfl⟩

theorem PMI_can : ∃ m : Model, Pf m → ¬ Sr m :=
  ⟨base, fun ⟨_, _, _, h⟩ => absurd trivial h⟩
theorem PMI_cannot : ∃ m : Model, ¬ (Pf m → ¬ Sr m) :=
  ⟨{ base with approxTrue := fun t => t = true },
    fun h => h ⟨false, rfl, trivial, Bool.false_ne_true⟩ (fun _ ht => ht)⟩

theorem NMASTRUCT_can : ∃ m : Model, Su m ∧ Ie m → Qs m := ⟨base, fun _ _ _ => trivial⟩
theorem NMASTRUCT_cannot : ∃ m : Model, ¬ (Su m ∧ Ie m → Qs m) :=
  ⟨{ base with structTrue := fun _ => False },
    fun h => h ⟨fun _ _ => trivial, trivial⟩ true rfl⟩

theorem STRUCTURECONTENT_can : ∃ m : Model, Qs m → Sr m := ⟨base, fun _ _ _ => trivial⟩
theorem STRUCTURECONTENT_cannot : ∃ m : Model, ¬ (Qs m → Sr m) :=
  ⟨{ base with approxTrue := fun _ => False }, fun h => h (fun _ _ => trivial) true rfl⟩

theorem PMIREASON_can : ∃ m : Model, Pf m → ¬ Qb m :=
  ⟨base, fun ⟨_, _, _, h⟩ => absurd trivial h⟩
theorem PMIREASON_cannot : ∃ m : Model, ¬ (Pf m → ¬ Qb m) :=
  ⟨{ base with approxTrue := fun t => t = true },
    fun h => h ⟨false, rfl, trivial, Bool.false_ne_true⟩ trivial⟩

theorem SETPLURALISM_can : ∃ m : Model, Mw m ∧ ¬ Uw m := ⟨base, base_Mw, base_not_Uw⟩
theorem SETPLURALISM_cannot : ∃ m : Model, ¬ (Mw m ∧ ¬ Uw m) :=
  ⟨oneUniverse, fun ⟨h, _⟩ => oneUniverse_not_Mw h⟩

theorem SHARPUNIVERSE_can : ∃ m : Model, Sk m → Uw m := ⟨oneUniverse, fun _ => oneUniverse_Uw⟩
theorem SHARPUNIVERSE_cannot : ∃ m : Model, ¬ (Sk m → Uw m) :=
  ⟨base, fun h => base_not_Uw (h fun _ _ _ _ => trivial)⟩

theorem PLATONISMUNIVERSE_can : ∃ m : Model, Ao m ∧ ¬ Mw m → Uw m :=
  ⟨base, fun ⟨_, h⟩ => absurd base_Mw h⟩
theorem PLATONISMUNIVERSE_cannot : ∃ m : Model, ¬ (Ao m ∧ ¬ Mw m → Uw m) :=
  ⟨twoAgree, fun h => twoAgree_not_Uw (h ⟨⟨(), id, id⟩, twoAgree_not_Mw⟩)⟩

theorem NATMETHOD_can : ∃ m : Model, ¬ Z m → Mq m := ⟨base, fun _ _ _ => trivial⟩
theorem NATMETHOD_cannot : ∃ m : Model, ¬ (¬ Z m → Mq m) :=
  ⟨{ base with nonNatural := False, scientific := fun _ => False },
    fun h => h id () trivial⟩

theorem NATURALEMPIRICAL_can : ∃ m : Model, Mq m → ¬ Py m :=
  ⟨{ base with scientific := fun _ => False }, fun h => absurd (h () trivial) id⟩
theorem NATURALEMPIRICAL_cannot : ∃ m : Model, ¬ (Mq m → ¬ Py m) :=
  ⟨base, fun h => h (fun _ _ => trivial) ⟨(), trivial, trivial⟩⟩

theorem INTUITIONAPRIORI_can : ∃ m : Model, Ia m → Py m := ⟨base, fun _ => ⟨(), trivial, trivial⟩⟩
theorem INTUITIONAPRIORI_cannot : ∃ m : Model, ¬ (Ia m → Py m) :=
  ⟨{ base with apri := apriM False, scientific := fun _ => True },
    fun h => match h trivial with | ⟨_, _, ha⟩ => ha⟩

theorem VARIATIONDEFEATS_can : ∃ m : Model, Vv m → ¬ Ia m :=
  ⟨{ base with intuitionsEvidence := False }, fun _ h => h⟩
theorem VARIATIONDEFEATS_cannot : ∃ m : Model, ¬ (Vv m → ¬ Ia m) :=
  ⟨base, fun h => h trivial trivial⟩

theorem BETTERFACT_can : ∃ m : Model, Bt m → Af m := ⟨base, fun _ => ⟨(), trivial⟩⟩
theorem BETTERFACT_cannot : ∃ m : Model, ¬ (Bt m → Af m) :=
  ⟨{ base with mindIndep := fun _ => False }, fun h => match h ⟨(), (), trivial⟩ with | ⟨_, hf⟩ => hf⟩

theorem FAULTNOFACT_can : ∃ m : Model, Fd m → ¬ Af m :=
  ⟨{ base with mindIndep := fun _ => False }, fun _ ⟨_, h⟩ => h⟩
theorem FAULTNOFACT_cannot : ∃ m : Model, ¬ (Fd m → ¬ Af m) :=
  ⟨base, fun h => h (fun _ => trivial) ⟨(), trivial⟩⟩

theorem BETTERFAULT_can : ∃ m : Model, Bt m → ¬ Fd m :=
  ⟨{ base with faultless := fun _ => False }, fun _ h => h ()⟩
theorem BETTERFAULT_cannot : ∃ m : Model, ¬ (Bt m → ¬ Fd m) :=
  ⟨base, fun h => h ⟨(), (), trivial⟩ (fun _ => trivial)⟩

theorem AESTHNONNAT_can : ∃ m : Model, Af m → Z m := ⟨base, fun _ => trivial⟩
theorem AESTHNONNAT_cannot : ∃ m : Model, ¬ (Af m → Z m) :=
  ⟨{ base with nonNatural := False }, fun h => h ⟨(), trivial⟩⟩

theorem SPECIALSTATE_can : ∃ m : Model, Ax m → ¬ Nq m :=
  ⟨base, fun _ h => h ⟨(), trivial, base_Distinctive⟩⟩
theorem SPECIALSTATE_cannot : ∃ m : Model, ¬ (Ax m → ¬ Nq m) :=
  ⟨{ base with introspectable := fun _ => False },
    fun h => h ⟨(), fun _ => ⟨fun _ => trivial, fun _ => trivial⟩⟩ (fun ⟨_, hi, _⟩ => hi)⟩

theorem PLURALINDETERMINATE_atoms : (∃ m : Model, Cz m) ∧ (∃ m : Model, Mw m) :=
  ⟨⟨oneUniverse, Or.inl fun _ _ => trivial⟩, ⟨base, base_Mw⟩⟩

end SciMain

namespace SciFound

/-- Primitives. Mathematical statements and objects (`Math.Model`); which
objects are sets and which are places in a structure; which statements
have a constructive proof; the statement "infinitely many things exist";
a language for logic (`Truth.Model`); admissible interpretations of the
numerals. No meaning postulates beyond those of `Math.Model`. -/
structure Model where
  math : Math.Model
  isSet : math.Obj → Prop
  isPlace : math.Obj → Prop           -- a place in a structure
  constructive : math.Stmt → Prop     -- it has a constructive proof
  infinity : math.Stmt                -- "infinitely many things exist"
  logic : Truth.Model
  Interp : Type                       -- ways to assign objects to numerals
  admissible : Interp → Prop          -- consistent with all the facts
  ref : Interp → Nat → math.Obj       -- the object numeral k names under i

/-- La: arithmetic follows from logic and definitions alone. -/
def La (m : Model) : Prop := Math.La m.math
/-- Fg: mathematics is a game and its statements are about nothing. -/
def Fg (m : Model) : Prop := Math.Fg m.math
/-- El: excluded middle is a law of logic. -/
def El (m : Model) : Prop := Truth.El m.logic
/-- Lo: logic alone proves that infinitely many things exist. -/
def Lo (m : Model) : Prop := m.math.FromLogic m.infinity
/-- Nt: mathematics is about something, and everything it is about is a set. -/
def Nt (m : Model) : Prop :=
  (∃ s o, m.math.about s o) ∧ ∀ s o, m.math.about s o → m.isSet o
/-- Us: mathematics is about something, and everything it is about is a
place in a structure. -/
def Us (m : Model) : Prop :=
  (∃ s o, m.math.about s o) ∧ ∀ s o, m.math.about s o → m.isPlace o
/-- Ko: a mathematical statement is (literally) true only if it has a
constructive proof. -/
def Ko (m : Model) : Prop := ∀ s, Math.LitTrue m.math s → m.constructive s
/-- Wo: all admissible interpretations give each numeral the same object. -/
def Wo (m : Model) : Prop :=
  ∀ i j, m.admissible i → m.admissible j → ∀ k, m.ref i k = m.ref j k

/-! ### Proven -/

theorem LOGICNOTGAME (m : Model) : ¬ (La m ∧ Fg m) := Math.LOGICNOTGAME m.math

/-! ### Models for independence -/

/-- Two statements (`true` is "2 + 2 = 4"), two objects, everything about
everything and true; only `true` is arithmetic and follows from logic. -/
def mathStd : Math.Model where
  Stmt := Bool
  Obj := Bool
  about _ _ := True
  says _ _ := True
  game := False
  Arith s := s = true
  FromLogic s := s = true
  Knows _ := True
  twoPlusTwo := true
  twoPlusTwo_arith := rfl
  fromLogic_true _ _ := ⟨true, trivial, trivial⟩
  factive _ _ := ⟨true, trivial, trivial⟩

/-- A game about nothing. -/
def mathGame : Math.Model where
  Stmt := Bool
  Obj := Bool
  about _ _ := False
  says _ _ := False
  game := True
  Arith s := s = true
  FromLogic _ := False
  Knows _ := False
  twoPlusTwo := true
  twoPlusTwo_arith := rfl
  fromLogic_true _ h := h.elim
  factive _ h := h.elim

/-- Sets, not places; constructive; logic does not prove infinity; one
interpretation of the numerals. -/
def base : Model where
  math := mathStd
  isSet _ := True
  isPlace _ := False
  constructive _ := True
  infinity := false
  logic := Truth.trivialModel
  Interp := Unit
  admissible _ := True
  ref _ _ := true

def game : Model where
  math := mathGame
  isSet _ := True
  isPlace _ := True
  constructive _ := True
  infinity := false
  logic := Truth.trivialModel
  Interp := Unit
  admissible _ := True
  ref _ _ := true

theorem base_La : La base := fun _ h => h
theorem base_not_Fg : ¬ Fg base := fun ⟨h, _⟩ => h
theorem game_Fg : Fg game := ⟨trivial, fun _ _ h => h⟩

theorem LOGICINFINITY_can : ∃ m : Model, La m → Lo m :=
  ⟨{ base with infinity := true }, fun _ => rfl⟩
theorem LOGICINFINITY_cannot : ∃ m : Model, ¬ (La m → Lo m) :=
  ⟨base, fun h => Bool.false_ne_true (h base_La)⟩

theorem FORMALISM_can : ∃ m : Model, Fg m ∧ ¬ Nt m ∧ ¬ Us m :=
  ⟨game, game_Fg, fun ⟨⟨_, _, h⟩, _⟩ => h, fun ⟨⟨_, _, h⟩, _⟩ => h⟩
theorem FORMALISM_cannot : ∃ m : Model, ¬ (Fg m ∧ ¬ Nt m ∧ ¬ Us m) :=
  ⟨base, fun ⟨h, _⟩ => base_not_Fg h⟩

theorem INTUITIONISM_can : ∃ m : Model, Ko m ∧ ¬ Fg m ∧ ¬ Nt m :=
  ⟨{ base with isSet := fun _ => False },
    fun _ _ => trivial, fun ⟨h, _⟩ => h, fun ⟨_, h⟩ => h true true trivial⟩
theorem INTUITIONISM_cannot : ∃ m : Model, ¬ (Ko m ∧ ¬ Fg m ∧ ¬ Nt m) :=
  ⟨game, fun ⟨_, h, _⟩ => h game_Fg⟩

theorem WHICHSETS_can : ∃ m : Model, Nt m → Wo m :=
  ⟨base, fun _ _ _ _ _ _ => rfl⟩
theorem WHICHSETS_cannot : ∃ m : Model, ¬ (Nt m → Wo m) :=
  ⟨{ base with Interp := Bool, admissible := fun _ => True, ref := fun i _ => i },
    fun h => Bool.false_ne_true
      (h ⟨⟨true, true, trivial⟩, fun _ _ _ => trivial⟩ false true trivial trivial 0)⟩

theorem STRUCTURALISM_can : ∃ m : Model, Us m ∧ ¬ Nt m ∧ ¬ Ko m :=
  ⟨{ base with isSet := fun _ => False, isPlace := fun _ => True, constructive := fun _ => False },
    ⟨⟨true, true, trivial⟩, fun _ _ _ => trivial⟩,
    fun ⟨_, h⟩ => h true true trivial,
    fun h => h true ⟨true, trivial, trivial⟩⟩
theorem STRUCTURALISM_cannot : ∃ m : Model, ¬ (Us m ∧ ¬ Nt m ∧ ¬ Ko m) :=
  ⟨base, fun ⟨⟨_, h⟩, _⟩ => h true true trivial⟩

theorem LOGICNOTSTRUCT_can : ∃ m : Model, ¬ (La m ∧ Us m) :=
  ⟨base, fun ⟨_, _, h⟩ => h true true trivial⟩
theorem LOGICNOTSTRUCT_cannot : ∃ m : Model, ¬ ¬ (La m ∧ Us m) :=
  ⟨{ base with isPlace := fun _ => True },
    fun h => h ⟨fun _ h => h, ⟨true, true, trivial⟩, fun _ _ _ => trivial⟩⟩

/-- INTUITIONISTLEM is independent: `Ko` (truth needs a constructive
proof) and `Truth.El` share no primitive. Here excluded middle fails. -/
theorem INTUITIONISTLEM_can : ∃ m : Model, Ko m → ¬ El m :=
  ⟨base, fun _ h => h () trivial⟩
/-- Every truth is constructive and excluded middle is still a law (the
four-valued language): the definitions do not make constructivism
refute excluded middle. -/
theorem INTUITIONISTLEM_cannot : ∃ m : Model, ¬ (Ko m → ¬ El m) :=
  ⟨{ base with logic := Truth.fde }, fun h => h (fun _ _ => trivial) Truth.fde_El⟩

end SciFound

namespace SciQuantum

/-- Primitives. A measurement set-up (`Quantum.Model`) and plain
propositions for the remaining interpretive claims. -/
structure Model where
  q : Quantum.Model
  hidden : Prop          -- particles have exact locations the wave function leaves out
  info : Prop            -- the wave function describes information or degrees of belief
  describesState : Prop  -- the wave function describes a physical state
  frame : Prop           -- a preferred frame of simultaneity exists
  frameSeen : Prop       -- some observation can reveal that frame
  realStates : Prop      -- the systems have real physical states
  prepIndep : Prop       -- independently prepared systems have independent physical states
  chance : Prop          -- atom Qr, owned elsewhere
  genuineProb : Prop     -- the Born probabilities are of what will happen

/-- Wq: the wave function describes all physical properties. -/
def Wq (m : Model) : Prop := Quantum.Wq m.q
/-- Lq: the wave function always evolves linearly. -/
def Lq (m : Model) : Prop := Quantum.Lq m.q
/-- Dq: the measurement has a single determinate outcome. -/
def Dq (m : Model) : Prop := Quantum.Dq m.q
/-- Hq: particles have exact locations the wave function does not describe. -/
def Hq (m : Model) : Prop := m.hidden
/-- We: the wave function describes information, not a physical state. -/
def We (m : Model) : Prop := m.info ∧ ¬ m.describesState
/-- Fv: a preferred frame exists, and no observation can reveal it. -/
def Fv (m : Model) : Prop := m.frame ∧ ¬ m.frameSeen
/-- Os: the systems have real physical states. -/
def Os (m : Model) : Prop := m.realStates
/-- Qd: preparation independence (bare primitive: an assumption of the PBR theorem). -/
def Qd (m : Model) : Prop := m.prepIndep
/-- Qr: some outcomes happen by irreducible chance (bare primitive). -/
def Qr (m : Model) : Prop := m.chance
/-- Bq: the quantum probabilities are genuine probabilities of what will happen. -/
def Bq (m : Model) : Prop := m.genuineProb

/-! ### Models for independence -/

/-- Linear (identity) dynamics; the device shows `o` iff `sh o`. -/
def linQ (sh : Nat → Prop) : Quantum.Model where
  evolve := id
  up := Quantum.pointer 0
  down := Quantum.pointer 1
  oUp := 0
  oDown := 1
  shows := sh
  registers := ⟨rfl, rfl⟩

theorem sq_pointer (o : Nat) :
    (fun i => Quantum.pointer o i * Quantum.pointer o i) = Quantum.pointer o := by
  funext i
  simp only [Quantum.pointer]
  split <;> rfl

/-- Collapse-like dynamics: squares each amplitude, so it is not linear. -/
def collapseQ : Quantum.Model where
  evolve f := fun i => f i * f i
  up := Quantum.pointer 0
  down := Quantum.pointer 1
  oUp := 0
  oDown := 1
  shows _ := False
  registers := ⟨sq_pointer 0, sq_pointer 1⟩

theorem collapse_not_Lq : ¬ Quantum.Lq collapseQ := fun h => by
  have e := congrFun (h (Quantum.pointer 0) (Quantum.pointer 0)) 0
  simp [collapseQ, Quantum.add, Quantum.pointer] at e

/-- Linear dynamics, the device shows nothing; all other claims true. -/
def base : Model where
  q := linQ (fun _ => False)
  hidden := True
  info := True
  describesState := False
  frame := True
  frameSeen := False
  realStates := True
  prepIndep := True
  chance := True
  genuineProb := True

theorem base_not_Dq : ¬ Dq base := fun ⟨_, h, _⟩ => h

/-- The device shows every outcome: the wave function is incomplete. -/
theorem showsAll_not_Wq : ¬ Wq { base with q := linQ (fun _ => True) } := fun h =>
  Quantum.sum_not_pointer 0 1 0 ((h 0).1 trivial)

theorem INCOMPLETE_can : ∃ m : Model, ¬ Wq m → Hq m ∨ We m := ⟨base, fun _ => Or.inl trivial⟩
theorem INCOMPLETE_cannot : ∃ m : Model, ¬ (¬ Wq m → Hq m ∨ We m) :=
  ⟨{ base with q := linQ (fun _ => True), hidden := False, info := False },
    fun h => (h showsAll_not_Wq).elim id (fun ⟨hi, _⟩ => hi)⟩

theorem FOLIATION_can : ∃ m : Model, Hq m → Fv m := ⟨base, fun _ => ⟨trivial, id⟩⟩
theorem FOLIATION_cannot : ∃ m : Model, ¬ (Hq m → Fv m) :=
  ⟨{ base with frame := False }, fun h => (h trivial).1⟩

theorem PSIONTIC_can : ∃ m : Model, We m ∧ Qd m → ¬ Os m :=
  ⟨{ base with realStates := False }, fun _ h => h⟩
theorem PSIONTIC_cannot : ∃ m : Model, ¬ (We m ∧ Qd m → ¬ Os m) :=
  ⟨base, fun h => h ⟨⟨trivial, id⟩, trivial⟩ trivial⟩

theorem COLLAPSECHANCE_can : ∃ m : Model, ¬ Lq m → Qr m := ⟨base, fun _ => trivial⟩
theorem COLLAPSECHANCE_cannot : ∃ m : Model, ¬ (¬ Lq m → Qr m) :=
  ⟨{ base with q := collapseQ, chance := False }, fun h => h collapse_not_Lq⟩

theorem BRANCHPROBABILITY_can : ∃ m : Model, ¬ Dq m → ¬ Bq m :=
  ⟨{ base with genuineProb := False }, fun _ h => h⟩
theorem BRANCHPROBABILITY_cannot : ∃ m : Model, ¬ (¬ Dq m → ¬ Bq m) :=
  ⟨base, fun h => h base_not_Dq trivial⟩

end SciQuantum

namespace SciSelection

/-- Primitives: biological entities, which are genes and which organisms,
which ones selection acts on, and their properties. No meaning postulates. -/
structure Model where
  Entity : Type
  gene : Entity → Prop
  organism : Entity → Prop
  selectedOn : Entity → Prop       -- natural selection acts on it
  copied : Entity → Prop           -- passed on as exact copies over many generations
  contextDependent : Entity → Prop -- its fitness effect depends on the other genes present
  spreads : Entity → Prop
  harmsCarrier : Entity → Prop     -- lowers survival and reproduction of its carriers

/-- Gj: selection acts on some gene. -/
def Gj (m : Model) : Prop := ∃ e, m.gene e ∧ m.selectedOn e
/-- Ok: selection acts on some whole organism. -/
def Ok (m : Model) : Prop := ∃ e, m.organism e ∧ m.selectedOn e
/-- Ru: only things passed on as exact copies are units of selection. -/
def Ru (m : Model) : Prop := ∀ e, m.selectedOn e → m.copied e
/-- Gh: a gene's fitness effect depends on the genes it is combined with. -/
def Gh (m : Model) : Prop := ∀ e, m.gene e → m.contextDependent e
/-- Ox: some gene spreads while it harms its carriers. -/
def Ox (m : Model) : Prop := ∃ e, m.gene e ∧ m.spreads e ∧ m.harmsCarrier e

/-- Entity `true` is a gene, `false` an organism; everything else true. -/
def base : Model where
  Entity := Bool
  gene e := e = true
  organism e := e = false
  selectedOn _ := True
  copied _ := True
  contextDependent _ := True
  spreads _ := True
  harmsCarrier _ := True

def noSelection : Model := { base with selectedOn := fun _ => False }

theorem SOMEUNIT_can : ∃ m : Model, Gj m ∨ Ok m := ⟨base, Or.inl ⟨true, rfl, trivial⟩⟩
theorem SOMEUNIT_cannot : ∃ m : Model, ¬ (Gj m ∨ Ok m) :=
  ⟨noSelection, fun h => h.elim (fun ⟨_, _, h⟩ => h) (fun ⟨_, _, h⟩ => h)⟩

theorem ORGANISMSNOTCOPIED_can : ∃ m : Model, Ru m → ¬ Ok m :=
  ⟨noSelection, fun _ ⟨_, _, h⟩ => h⟩
theorem ORGANISMSNOTCOPIED_cannot : ∃ m : Model, ¬ (Ru m → ¬ Ok m) :=
  ⟨base, fun h => h (fun _ _ => trivial) ⟨false, rfl, trivial⟩⟩

theorem BOOKKEEPING_can : ∃ m : Model, Gh m → Ok m :=
  ⟨base, fun _ => ⟨false, rfl, trivial⟩⟩
theorem BOOKKEEPING_cannot : ∃ m : Model, ¬ (Gh m → Ok m) :=
  ⟨noSelection, fun h => (h fun _ _ => trivial).elim fun _ ⟨_, h⟩ => h⟩

theorem OUTLAWSELECTION_can : ∃ m : Model, Ox m → Gj m :=
  ⟨base, fun _ => ⟨true, rfl, trivial⟩⟩
theorem OUTLAWSELECTION_cannot : ∃ m : Model, ¬ (Ox m → Gj m) :=
  ⟨noSelection, fun h => (h ⟨true, rfl, trivial, trivial⟩).elim fun _ ⟨_, h⟩ => h⟩

end SciSelection

namespace SciValues

/-- Primitives: scientific hypotheses and which ones non-epistemic values
properly affect (`Values.Model`), and properties of hypotheses. -/
structure Model where
  v : Values.Model
  acceptsOrRejects : Prop        -- scientists, as scientists, accept or reject hypotheses
  harmless : v.Hyp → Prop        -- a wrong acceptance would do no practical harm
  toxicological : v.Hyp → Prop   -- "this chemical is safe"
  harmThreshold : v.Hyp → Prop   -- enough evidence for it depends on how bad a wrong acceptance is

/-- Lv: values properly affect the acceptance of every hypothesis. -/
def Lv (m : Model) : Prop := Values.Lv m.v
/-- Vl: values properly affect the acceptance of some hypothesis. -/
def Vl (m : Model) : Prop := Values.Vl m.v
/-- Ha: scientists, as scientists, accept or reject hypotheses. -/
def Ha (m : Model) : Prop := m.acceptsOrRejects
/-- Pu: some hypothesis would do no practical harm if wrongly accepted. -/
def Pu (m : Model) : Prop := ∃ h, m.harmless h
/-- Tz: for some toxicological hypothesis, enough evidence depends on harm. -/
def Tz (m : Model) : Prop := ∃ h, m.toxicological h ∧ m.harmThreshold h

/-- One hypothesis; values affect it iff `aff`; harmless iff `pu`. -/
def mk (aff pu : Prop) : Model where
  v := { Hyp := Unit, some := (), affects := fun _ => aff }
  acceptsOrRejects := True
  harmless _ := pu
  toxicological _ := True
  harmThreshold _ := True

theorem INDUCTIVERISK_can : ∃ m : Model, Ha m ∧ ¬ Pu m → Lv m := ⟨mk True False, fun _ _ => trivial⟩
theorem INDUCTIVERISK_cannot : ∃ m : Model, ¬ (Ha m ∧ ¬ Pu m → Lv m) :=
  ⟨mk False False, fun h => h ⟨trivial, fun ⟨_, h⟩ => h⟩ ()⟩

theorem PUREFREE_can : ∃ m : Model, Pu m → ¬ Lv m := ⟨mk False True, fun _ h => h ()⟩
theorem PUREFREE_cannot : ∃ m : Model, ¬ (Pu m → ¬ Lv m) :=
  ⟨mk True True, fun h => h ⟨(), trivial⟩ (fun _ => trivial)⟩

theorem TOXICLADEN_can : ∃ m : Model, Tz m → Vl m := ⟨mk True False, fun _ => ⟨(), trivial⟩⟩
theorem TOXICLADEN_cannot : ∃ m : Model, ¬ (Tz m → Vl m) :=
  ⟨mk False False, fun h => (h ⟨(), trivial, trivial⟩).elim fun _ h => h⟩

end SciValues

/-! ## Kinds of aesthetic experience -/

namespace SciAesthetic

/-- Primitives: aesthetic experiences (`Aesthetic.Model`) and qualities of
experience, as in `SciMain`. No meaning postulates. -/
structure Model where
  aes : Aesthetic.Model
  Quality : Type
  has : aes.Exp → Quality → Prop

/-- The `SciMain` view of the same experiences (its other primitives are
those of `SciMain.base`; `Ax` does not read them). -/
def sci (m : Model) : SciMain.Model :=
  { SciMain.base with Exp := m.aes.Exp, aesthetic := m.aes.aesthetic, Quality := m.Quality,
                      has := m.has, introspectable := fun _ => True }

def Ae (m : Model) : Prop := Aesthetic.Ae m.aes
def Av (m : Model) : Prop := Aesthetic.Av m.aes
def Ax (m : Model) : Prop := SciMain.Ax (sci m)

/-- One aesthetic experience: neither pleasant, nor perceptual, nor
attending for its own sake or to form; and no quality of experience. -/
def noKind : Aesthetic.Model :=
  { Exp := Unit, aesthetic := fun _ => True, pleasant := fun _ => False,
    painful := fun _ => True, forOwnSake := fun _ => False, toForm := fun _ => False,
    perceivesSensible := fun _ => False }

/-- Pleasure in attention for its own sake (the hedonist account holds). -/
theorem AESTHETICKINDS_can : ∃ m : Model, Ae m ∨ Av m ∨ Ax m :=
  ⟨⟨{ noKind with pleasant := fun _ => True, forOwnSake := fun _ => True }, Empty, fun _ q => q.elim⟩,
   Or.inl fun _ _ => ⟨trivial, trivial⟩⟩

/-- Pluralism or eliminativism: aesthetic experience has none of the three
natures (Dickie 1964). -/
theorem AESTHETICKINDS_cannot : ∃ m : Model, ¬ (Ae m ∨ Av m ∨ Ax m) :=
  ⟨⟨noKind, Empty, fun _ q => q.elim⟩, fun h => h.elim (fun h => (h () trivial).1)
    (fun h => h.elim (fun h => (h () trivial).1) (fun ⟨q, _⟩ => q.elim))⟩

end SciAesthetic
