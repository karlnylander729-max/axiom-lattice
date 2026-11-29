import Metaphysics
import NoChoice
import Logic
import Theology

/-!
# Premise audit: metaphysics bridges

One namespace `MetaAudit`, so that each atlas atom has exactly one `def`.
Atoms already defined elsewhere are delegated to sub-models:
`Mereology` (Ab, So, Se, Oc), `Fission` (Ib, On), `Time` (Et, Pz),
`Truth` (Bi, Gb, Hp, Sh, Cl), `Causation` (Cf, Ww), `Laws` (Hl, Gv),
`Universals` (Ub, Uu), `Theism` (Y), NoChoice's `World` (Kl).

The atoms owned by `Experience` (Ps, Tv, Kd, Kk, Id, Vd, Ms) are bare
primitive fields here (written when `Experience` and `Metaphysics` could
not be imported together; that namespace clash is now fixed).
Atoms owned by other audit agents (Dp, Mv, N, Nj, Pr, Z) are bare fields too.

Decomposed atoms: R and S (responsibility and what it needs), Rs and St (mereology), Ua and Fs (universals), Gk and Gu ('can'
relative to the facts held fixed).

Meaning postulate (one): `canAll_rel`: an act compossible with all the facts
is compossible with some of them.

Classification: every premise is independent (two concrete models), except
- NEEDSRC: proven (S is defined as what responsibility needs);
- OCCUPANCY: proven, vacuously, because `Fission.Ib` is refuted (ONEONE);
- BIVSHARP: proven (a least-number argument down the sorites series,
  from bivalence of each heap sentence and "0 grains is no heap");
  ID_atoms shows that Cl, Gb and Hp can each be true;
- GAPSHARP: independent (Sb is a bare primitive here);
- NOINCOMPAT: proven (incompatible A-properties are defined as never had
  together; McTaggart's argument is MCTAGGART, As → Xa, independent).
IDENTITYREDUCES is not here: it is `Levels.IDENTITYREDUCES` in Experience.lean.
-/

namespace MetaAudit

structure Model where
  -- delegated sub-models
  mer : Mereology.Model
  fis : Fission.Model
  time : Time.Model
  truth : Truth.Model
  caus : Causation.Model
  laws : Laws.Model
  univ : Universals.Model
  theism : Theism.Model
  nc : World                       -- actions, past and laws (NoChoice)
  -- responsibility and source freedom: possibilities, and conditions on how
  -- acts issue from the agent
  W : Type
  act : W                          -- the actual situation
  resp : W → Prop                  -- we are morally responsible there
  Cond : Type
  sourcey : Cond → Prop            -- c is a condition on how acts issue from us
  holds : Cond → W → Prop
  -- 'can' relative to the facts held fixed (grandfather paradox)
  canRel : Prop     -- killing is compossible with his gun, skill and chance
  canAll : Prop     -- killing is compossible with all the facts
  lived : Prop      -- the grandfather in fact lived to have children
  /-- Meaning postulate: compossible with all the facts implies compossible
  with some of them. -/
  canAll_rel : canAll → canRel
  -- events and their A-properties (McTaggart)
  Evt : Type
  AProp : Type
  hasA : Evt → AProp → Prop
  -- bare primitives (atoms of this audit)
  pL : Prop
  pUl : Prop
  pRr : Prop
  pFi : Prop
  pFk : Prop
  pMt : Prop
  pDb : Prop
  pEd : Prop
  pHx : Prop
  pPb : Prop
  pIg : Prop
  pVe : Prop
  pSb : Prop
  pCh : Prop
  pTp : Prop
  pSc : Prop
  pPw : Prop
  pEf : Prop
  pLr : Prop
  pWb : Prop
  pHu : Prop
  pAs : Prop
  pTr : Prop
  pTg : Prop
  pPx : Prop
  pTo : Prop
  pCy : Prop
  pIr : Prop
  pRm : Prop
  pHk : Prop
  pWh : Prop
  pPd : Prop
  pXn : Prop
  pCu : Prop
  pNb : Prop
  pQr : Prop
  pRw : Prop
  pSs : Prop
  pHh : Prop
  pGy : Prop
  pTt : Prop
  pSm : Prop
  pQv : Prop
  pHv : Prop
  pEy : Prop
  pEv : Prop
  pUk : Prop
  pUe : Prop
  pUg : Prop
  pNa : Prop
  pIo : Prop
  pNz : Prop
  pVs : Prop
  pVz : Prop
  pVn : Prop
  pBv : Prop
  pTh : Prop
  pOt : Prop
  pHb : Prop
  -- bare primitives: owned by other audits
  pDp : Prop
  pMv : Prop
  pN : Prop
  pNj : Prop
  pPr : Prop
  pZ : Prop
  -- bare primitives: defined in Experience.lean, which cannot be imported here
  pPs : Prop
  pTv : Prop
  pKd : Prop
  pKk : Prop
  pId : Prop
  pVd : Prop
  pMs : Prop

/-! ### Delegated atoms -/

def Ab (m : Model) : Prop := Mereology.Ab m.mer
def So (m : Model) : Prop := Mereology.So m.mer
def Se (m : Model) : Prop := Mereology.Se m.mer
def Oc (m : Model) : Prop := Mereology.Oc m.mer
def Ib (m : Model) : Prop := Fission.Ib m.fis
def On (m : Model) : Prop := Fission.On m.fis
def Et (m : Model) : Prop := Time.Et m.time
def Pz (m : Model) : Prop := Time.Pz m.time
def Bi (m : Model) : Prop := Truth.Bi m.truth
def Gb (m : Model) : Prop := Truth.Gb m.truth
def Hp (m : Model) : Prop := Truth.Hp m.truth
def Sh (m : Model) : Prop := Truth.Sh m.truth
def Cl (m : Model) : Prop := Truth.Cl m.truth
def Cf (m : Model) : Prop := Causation.Cf m.caus
def Ww (m : Model) : Prop := Causation.Ww m.caus
def Hl (m : Model) : Prop := Laws.Hl m.laws
def Gv (m : Model) : Prop := Laws.Gv m.laws
def Ub (m : Model) : Prop := Universals.Ub m.univ
def Uu (m : Model) : Prop := Universals.Uu m.univ
def Y (m : Model) : Prop := Theism.Y m.theism
/-- Kl: no available act leads to a world where our laws of nature fail. -/
def Kl (m : Model) : Prop := World.KeepLaws m.nc

/-! ### Decomposed atoms -/

/-- R: we are morally responsible (in the actual situation). -/
def R (m : Model) : Prop := m.resp m.act

/-- S: our acts issue from us in the way responsibility needs: every
source condition that holds wherever we are responsible holds actually. -/
def S (m : Model) : Prop :=
  ∀ c, m.sourcey c → (∀ w, m.resp w → m.holds c w) → m.holds c m.act

/-- Rs: composition is restricted: some two things have no fusion (nothing
has both as parts). -/
def Rs (m : Model) : Prop := ∃ a b, ¬ ∃ x, m.mer.part a x ∧ m.mer.part b x

/-- St: the statue and the lump of clay are one and the same object. -/
def St (m : Model) : Prop := ∀ s l, m.mer.statue s → m.mer.lump l → s = l

/-- Ua: universals exist. -/
def Ua (m : Model) : Prop := ∃ u, m.univ.universal u

/-- Fs: each transcendent universal has the property it is (self-predication). -/
def Fs (m : Model) : Prop := ∀ u, Universals.Transcendent m.univ u → m.univ.instantiates u u

/-- Gk: the time traveller can kill his grandfather (compossible with his
gun, skill and chance). -/
def Gk (m : Model) : Prop := m.canRel

/-- Gu: he cannot, since the grandfather in fact lived: killing is not
compossible with all the facts. -/
def Gu (m : Model) : Prop := m.lived ∧ ¬ m.canAll

/-- Xa: some event has incompatible A-properties: two A-properties that nothing has
together, and the event has both. -/
def Xa (m : Model) : Prop :=
  ∃ e P Q, (¬ ∃ x, m.hasA x P ∧ m.hasA x Q) ∧ m.hasA e P ∧ m.hasA e Q

/-! ### Primitive atoms -/

def L (m : Model) : Prop := m.pL
def Ul (m : Model) : Prop := m.pUl
def Rr (m : Model) : Prop := m.pRr
def Fi (m : Model) : Prop := m.pFi
def Fk (m : Model) : Prop := m.pFk
def Mt (m : Model) : Prop := m.pMt
def Db (m : Model) : Prop := m.pDb
def Ed (m : Model) : Prop := m.pEd
def Hx (m : Model) : Prop := m.pHx
def Pb (m : Model) : Prop := m.pPb
def Ig (m : Model) : Prop := m.pIg
def Ve (m : Model) : Prop := m.pVe
def Sb (m : Model) : Prop := m.pSb
def Ch (m : Model) : Prop := m.pCh
def Tp (m : Model) : Prop := m.pTp
def Sc (m : Model) : Prop := m.pSc
def Pw (m : Model) : Prop := m.pPw
def Ef (m : Model) : Prop := m.pEf
def Lr (m : Model) : Prop := m.pLr
def Wb (m : Model) : Prop := m.pWb
def Hu (m : Model) : Prop := m.pHu
def As (m : Model) : Prop := m.pAs
def Tr (m : Model) : Prop := m.pTr
def Tg (m : Model) : Prop := m.pTg
def Px (m : Model) : Prop := m.pPx
def To (m : Model) : Prop := m.pTo
def Cy (m : Model) : Prop := m.pCy
def Ir (m : Model) : Prop := m.pIr
def Rm (m : Model) : Prop := m.pRm
def Hk (m : Model) : Prop := m.pHk
def Wh (m : Model) : Prop := m.pWh
def Pd (m : Model) : Prop := m.pPd
def Xn (m : Model) : Prop := m.pXn
def Cu (m : Model) : Prop := m.pCu
def Nb (m : Model) : Prop := m.pNb
def Qr (m : Model) : Prop := m.pQr
def Rw (m : Model) : Prop := m.pRw
def Ss (m : Model) : Prop := m.pSs
def Hh (m : Model) : Prop := m.pHh
def Gy (m : Model) : Prop := m.pGy
def Tt (m : Model) : Prop := m.pTt
def Sm (m : Model) : Prop := m.pSm
def Qv (m : Model) : Prop := m.pQv
def Hv (m : Model) : Prop := m.pHv
def Ey (m : Model) : Prop := m.pEy
def Ev (m : Model) : Prop := m.pEv
def Uk (m : Model) : Prop := m.pUk
def Ue (m : Model) : Prop := m.pUe
def Ug (m : Model) : Prop := m.pUg
def Na (m : Model) : Prop := m.pNa
def Io (m : Model) : Prop := m.pIo
def Nz (m : Model) : Prop := m.pNz
def Vs (m : Model) : Prop := m.pVs
def Vz (m : Model) : Prop := m.pVz
def Vn (m : Model) : Prop := m.pVn
def Bv (m : Model) : Prop := m.pBv
def Th (m : Model) : Prop := m.pTh
def Ot (m : Model) : Prop := m.pOt
/-- Hb is defined in NoChoice (World.AboutPast of God's belief); a bare primitive here. -/
def Hb (m : Model) : Prop := m.pHb
def Dp (m : Model) : Prop := m.pDp
def Mv (m : Model) : Prop := m.pMv
def N (m : Model) : Prop := m.pN
def Nj (m : Model) : Prop := m.pNj
def Pr (m : Model) : Prop := m.pPr
def Z (m : Model) : Prop := m.pZ
def Ps (m : Model) : Prop := m.pPs
def Tv (m : Model) : Prop := m.pTv
def Kd (m : Model) : Prop := m.pKd
def Kk (m : Model) : Prop := m.pKk
def Id (m : Model) : Prop := m.pId
def Vd (m : Model) : Prop := m.pVd
def Ms (m : Model) : Prop := m.pMs

/-! ### A fact the delegated definitions force -/

/-- Ib is refuted by its definition (Fission.ONEONE). -/
theorem ib_false (m : Model) : ¬ Ib m := Fission.ONEONE m.fis

/-! ### Proven premises -/

/-- NEEDSRC: S is defined as what responsibility needs, so it holds whenever
responsibility does. -/
theorem NEEDSRC (m : Model) : R m → S m := fun hr _ _ hn => hn _ hr

/-- OCCUPANCY: vacuous, since Ib is refuted. -/
theorem OCCUPANCY (m : Model) : Ib m → Tp m := fun h => (ib_false m h).elim

/-- Walking down the series from a heap: each heap sentence is bivalent,
so the first one that is not true is false, and the next one is true. -/
theorem bivalent_cutoff (t : Truth.Model) (hgb : Truth.Gb t) :
    ∀ K, t.Tr (t.heap K) → Truth.Cl t
  | 0, h => absurd h t.heap_zero
  | K + 1, h => by
    have ⟨hor, _⟩ := hgb _ (t.heap_meaningful K)
    cases hor with
    | inl tk => exact bivalent_cutoff t hgb K tk
    | inr fk => exact ⟨K, fk, h⟩

/-- BIVSHARP: bivalence and a heap give a true cutoff instance. -/
theorem BIVSHARP (m : Model) : Gb m ∧ Hp m → Cl m :=
  fun ⟨hgb, K, h⟩ => bivalent_cutoff m.truth hgb K h

/-- NOINCOMPAT: incompatible A-properties are, by definition, never had together. -/
theorem NOINCOMPAT (m : Model) : ¬Xa m :=
  fun ⟨e, _, _, hno, hp, hq⟩ => hno ⟨e, hp, hq⟩

/-! ### Concrete sub-models -/

/-- A one-sentence language with nothing true; every sentence is a future
contingent, so Bi fails. -/
def truth0 : Truth.Model where
  Sent := Unit
  Meaningful := fun _ => True
  Tr := fun _ => False
  Fa := fun _ => False
  neg := id
  conj := fun a _ => a
  disj := fun a _ => a
  trueOf := id
  bot := ()
  diag := fun _ => ()
  Valid := fun _ => False
  Entails := fun _ _ => False
  FutCont := fun _ => True
  heap := fun _ => ()
  someCutoff := ()
  Expressible := fun _ => True
  selfRef := True
  tr_neg := fun _ => Iff.rfl
  fa_neg := fun _ => Iff.rfl
  tr_conj := fun _ _ => ⟨False.elim, fun h => h.1⟩
  tr_disj := fun _ _ => ⟨False.elim, fun h => h.elim id id⟩
  tr_bot := id
  diag_eq := fun _ _ _ => rfl
  expr_liar := trivial
  valid_sound := fun _ => False.elim
  entails_sound := fun _ _ => False.elim
  heap_zero := id
  heap_meaningful := fun _ => trivial
  cutoff_intro := fun _ h _ => h.elim

theorem bi_false : ¬ Truth.Bi truth0 := fun h => (h () trivial trivial).1.elim id id

/-- The same language with no statement about a future contingent: Bi holds vacuously. -/
def truthNoFuture : Truth.Model := { truth0 with FutCont := fun _ => False }

theorem bi_truthNoFuture : Truth.Bi truthNoFuture := fun _ _ h => h.elim

/-- Two times, now and later; nothing exists (so presentism holds). -/
def time0 : Time.Model where
  Thing := Unit
  Time := Bool
  before := fun a b => a = false ∧ b = true
  now := false
  when := fun _ => true
  exists_ := fun _ => False
  irrefl := fun _ h => Bool.noConfusion (h.1.symm.trans h.2)

/-- The same, but a later thing exists (eternalism, not presentism). -/
def timeE : Time.Model := { time0 with exists_ := fun _ => True }

theorem et_timeE : Time.Et timeE := ⟨(), ⟨rfl, rfl⟩, trivial⟩
theorem pz_timeE : ¬ Time.Pz timeE := fun h => Bool.noConfusion (h () trivial)

/-- One thing, no parts, nothing a statue, lump, animal or thinker. -/
def mer0 : Mereology.Model where
  Thing := Unit
  part := fun _ _ => False
  we := ()
  human := fun _ => False
  animal := fun _ => False
  cell := fun _ => False
  material := fun _ => True
  thinks := fun _ => False
  statue := fun _ => False
  lump := fun _ => False
  animal_material := fun _ _ => trivial
  animal_cells := fun _ h => h.elim
  lump_bits := fun _ h => h.elim

/-- We are a human animal made of cells 1 and 2. -/
def merAnimal : Mereology.Model where
  Thing := Nat
  part := fun _ _ => True
  we := 0
  human := fun _ => True
  animal := fun x => x = 0
  cell := fun x => x ≠ 0
  material := fun _ => True
  thinks := fun _ => True
  statue := fun _ => False
  lump := fun _ => False
  animal_material := fun _ _ => trivial
  animal_cells := fun _ _ => ⟨1, 2, by decide, by decide, by decide, trivial, trivial⟩
  lump_bits := fun _ h => h.elim

/-- We are a thinking immaterial thing. -/
def merSoul : Mereology.Model :=
  { mer0 with
    thinks := fun _ => True
    material := fun _ => False
    animal_material := fun _ h => h.elim }

/-- A statue and a lump of clay, the same object (0). -/
def merClayOne : Mereology.Model where
  Thing := Nat
  part := fun _ _ => True
  we := 0
  human := fun _ => False
  animal := fun _ => False
  cell := fun _ => False
  material := fun _ => True
  thinks := fun _ => False
  statue := fun x => x = 0
  lump := fun x => x = 0
  animal_material := fun _ _ => trivial
  animal_cells := fun _ h => h.elim
  lump_bits := fun _ _ => ⟨(0 : Nat), 1, by decide, trivial, trivial⟩

/-- A statue (0) and a lump of clay (1), two objects. -/
def merClayTwo : Mereology.Model where
  Thing := Nat
  part := fun _ _ => True
  we := 0
  human := fun _ => False
  animal := fun _ => False
  cell := fun _ => False
  material := fun _ => True
  thinks := fun _ => False
  statue := fun x => x = 0
  lump := fun x => x = 1
  animal_material := fun _ _ => trivial
  animal_cells := fun _ h => h.elim
  lump_bits := fun _ _ => ⟨(0 : Nat), 1, by decide, trivial, trivial⟩

theorem se_clayOne : Mereology.Se merClayOne := ⟨⟨(0 : Nat), rfl⟩, ⟨(0 : Nat), rfl⟩⟩
theorem st_clayOne : ∀ s l, merClayOne.statue s → merClayOne.lump l → s = l :=
  fun _ _ hs hl => hs.trans hl.symm
theorem se_clayTwo : Mereology.Se merClayTwo := ⟨⟨(0 : Nat), rfl⟩, ⟨(1 : Nat), rfl⟩⟩
theorem st_clayTwo : ¬ ∀ s l, merClayTwo.statue s → merClayTwo.lump l → s = l :=
  fun h => Nat.noConfusion (h (0 : Nat) (1 : Nat) rfl rfl)

/-- 0 is a proper part of 1; 2 and 3 have no fusion. -/
def merComp : Mereology.Model where
  Thing := Nat
  part := fun a x => a = x ∨ (a = 0 ∧ x = 1)
  we := 0
  human := fun _ => False
  animal := fun _ => False
  cell := fun _ => False
  material := fun _ => True
  thinks := fun _ => False
  statue := fun _ => False
  lump := fun _ => False
  animal_material := fun _ _ => trivial
  animal_cells := fun _ h => h.elim
  lump_bits := fun _ h => h.elim

def fis0 : Fission.Model where
  Person := Bool
  original := true
  left := true
  right := false
  before := fun x => x = true
  two := Bool.noConfusion

/-- Both people exist before the fission (multiple occupancy). -/
def fisTwo : Fission.Model := { fis0 with before := fun _ => True }

theorem on_fis0 : Fission.On fis0 := fun _ h => h
theorem not_on_fisTwo : ¬ Fission.On fisTwo := fun h => Bool.noConfusion (h false trivial)

/-- No events: causation is (vacuously) difference-making. -/
def caus0 : Causation.Model where
  World := Unit
  Event := Empty
  occurs := fun e _ => e.elim
  causes := fun e _ => e.elim
  preemption := fun e _ => e.elim
  without := fun _ => ()
  differsUnder := fun _ _ => False
  simple_under := fun e _ _ => e.elim

/-- No universals. -/
def univ0 : Universals.Model where
  Entity := Unit
  Place := Unit
  universal := fun _ => False
  instantiates := fun _ _ => False
  at_ := fun _ _ => False

/-- An immanent universal, located where its instance is. -/
def univImm : Universals.Model :=
  { univ0 with universal := fun _ => True, instantiates := fun _ _ => True, at_ := fun _ _ => True }

/-- A transcendent universal that instantiates itself. -/
def univTrans : Universals.Model :=
  { univ0 with universal := fun _ => True, instantiates := fun _ _ => True }

/-- A universal with no instances. -/
def univUninst : Universals.Model := { univ0 with universal := fun _ => True }

theorem ub_univTrans : Universals.Ub univTrans := ⟨(), trivial, fun _ ⟨_, _, h⟩ => h⟩
theorem ub_univImm : ¬ Universals.Ub univImm := fun ⟨_, _, h⟩ => h () ⟨(), trivial, trivial⟩

def creation0 : Creation where
  W := Unit
  actual := ()
  better := fun _ _ => False
  evil := fun _ => False
  feasible := fun _ => True

/-- No beings: God does not exist. -/
def theism0 : Theism.Model where
  C := creation0
  Ev := Empty
  occurs := fun e _ => e.elim
  natural := fun e => e.elim
  evil_iff := fun _ => ⟨False.elim, fun ⟨e, _⟩ => e.elim⟩
  Being := Empty
  exists_ := fun b _ => b.elim
  omnipotent := fun b _ => b.elim
  omniscient := fun b _ => b.elim
  good := fun b _ => b.elim
  R := fun _ _ => True
  refl := fun _ => trivial
  symm := fun _ _ _ => trivial
  trans := fun _ _ _ _ _ => trivial
  Act := Empty
  obligatory := fun a _ => a.elim
  commands := fun _ a _ => a.elim

/-- One being, God. -/
def theismGod : Theism.Model where
  C := creation0
  Ev := Empty
  occurs := fun e _ => e.elim
  natural := fun e => e.elim
  evil_iff := fun _ => ⟨False.elim, fun ⟨e, _⟩ => e.elim⟩
  Being := Unit
  exists_ := fun _ _ => True
  omnipotent := fun _ _ => True
  omniscient := fun _ _ => True
  good := fun _ _ => True
  R := fun _ _ => True
  refl := fun _ => trivial
  symm := fun _ _ _ => trivial
  trans := fun _ _ _ _ _ => trivial
  Act := Empty
  obligatory := fun a _ => a.elim
  commands := fun _ a _ => a.elim

theorem y_theismGod : Theism.Y theismGod := ⟨(), trivial, trivial, trivial, trivial⟩

/-- No actions: the agent trivially keeps past and laws. -/
def nc0 : World where
  W := Unit
  Act := Empty
  actual := ()
  out := fun a _ => a.elim
  nonempty := fun a => a.elim
  past := fun _ => True
  laws := fun _ => True
  past_actual := trivial
  laws_actual := trivial

/-- The base model: every bare primitive false. -/
def base : Model where
  mer := mer0
  fis := fis0
  time := time0
  truth := truth0
  caus := caus0
  laws := ⟨False, False⟩
  univ := univ0
  theism := theism0
  nc := nc0
  W := Unit
  act := ()
  resp := fun _ => False
  Cond := Unit
  sourcey := fun _ => True
  holds := fun _ _ => False
  canRel := False
  canAll := False
  lived := False
  canAll_rel := id
  Evt := Unit
  AProp := Unit
  hasA := fun _ _ => False
  pL := False
  pUl := False
  pRr := False
  pFi := False
  pFk := False
  pMt := False
  pDb := False
  pEd := False
  pHx := False
  pPb := False
  pIg := False
  pVe := False
  pSb := False
  pCh := False
  pTp := False
  pSc := False
  pPw := False
  pEf := False
  pLr := False
  pWb := False
  pHu := False
  pAs := False
  pTr := False
  pTg := False
  pPx := False
  pTo := False
  pCy := False
  pIr := False
  pRm := False
  pHk := False
  pWh := False
  pPd := False
  pXn := False
  pCu := False
  pNb := False
  pQr := False
  pRw := False
  pSs := False
  pHh := False
  pGy := False
  pTt := False
  pSm := False
  pQv := False
  pHv := False
  pEy := False
  pEv := False
  pUk := False
  pUe := False
  pUg := False
  pNa := False
  pIo := False
  pNz := False
  pVs := False
  pVz := False
  pVn := False
  pBv := False
  pTh := False
  pOt := False
  pHb := False
  pDp := False
  pMv := False
  pN := False
  pNj := False
  pPr := False
  pZ := False
  pPs := False
  pTv := False
  pKd := False
  pKk := False
  pId := False
  pVd := False
  pMs := False

theorem s_base : ¬ S base := fun h => h () trivial (fun _ h => h.elim)
theorem ua_base : ¬ Ua base := fun ⟨_, h⟩ => h
theorem so_base : ¬ So base := fun h => h.1
theorem pz_base : Pz base := fun _ h => h.elim
theorem st_base : St base := fun _ _ h => h.elim
theorem kl_base : Kl base := fun a _ _ => a.elim

/-! ### Independent premises: free will -/

theorem PAP_can : ∃ m : Model, R m → L m := ⟨base, False.elim⟩
theorem PAP_cannot : ∃ m : Model, ¬(R m → L m) :=
  ⟨{ base with resp := fun _ => True }, fun h => h trivial⟩

theorem SOURCEULT_can : ∃ m : Model, S m → Ul m := ⟨base, fun h => (s_base h).elim⟩
theorem SOURCEULT_cannot : ∃ m : Model, ¬(S m → Ul m) :=
  ⟨{ base with holds := fun _ _ => True }, fun h => h (fun _ _ _ => trivial)⟩

theorem SOURCERR_can : ∃ m : Model, Rr m → S m := ⟨base, False.elim⟩
theorem SOURCERR_cannot : ∃ m : Model, ¬(Rr m → S m) :=
  ⟨{ base with pRr := True }, fun h => s_base (h trivial)⟩

/-! ### Time, fatalism, foreknowledge -/

theorem ETERNALBIV_can : ∃ m : Model, Et m → Bi m :=
  ⟨base, fun ⟨_, _, h⟩ => h.elim⟩
theorem ETERNALBIV_cannot : ∃ m : Model, ¬(Et m → Bi m) :=
  ⟨{ base with time := timeE }, fun h => bi_false (h et_timeE)⟩

theorem INTIME_can : ∃ m : Model, Y m → Ot m := ⟨base, fun ⟨b, _⟩ => b.elim⟩
theorem INTIME_cannot : ∃ m : Model, ¬(Y m → Ot m) :=
  ⟨{ base with theism := theismGod }, fun h => h y_theismGod⟩

theorem PASTBELIEF_can : ∃ m : Model, Ot m → Hb m := ⟨base, False.elim⟩
theorem PASTBELIEF_cannot : ∃ m : Model, ¬(Ot m → Hb m) :=
  ⟨{ base with pOt := True }, fun h => h trivial⟩

theorem OMNISCIENT_can : ∃ m : Model, Y m ∧ Bi m → Fk m := ⟨base, fun h => bi_false h.2⟩
theorem OMNISCIENT_cannot : ∃ m : Model, ¬(Y m ∧ Bi m → Fk m) :=
  ⟨{ base with theism := theismGod, truth := truthNoFuture },
   fun h => h ⟨y_theismGod, bi_truthNoFuture⟩⟩

/-! ### Personal identity and death -/

theorem BRANCH_can : ∃ m : Model, Ps m ∧ Fi m ∧ On m → Ib m := ⟨base, fun h => h.1.elim⟩
theorem BRANCH_cannot : ∃ m : Model, ¬(Ps m ∧ Fi m ∧ On m → Ib m) :=
  ⟨{ base with pPs := True, pFi := True }, fun h => ib_false _ (h ⟨trivial, trivial, on_fis0⟩)⟩

theorem IDMATTERS_can : ∃ m : Model, Mt m ∧ On m → Ib m := ⟨base, fun h => h.1.elim⟩
theorem IDMATTERS_cannot : ∃ m : Model, ¬(Mt m ∧ On m → Ib m) :=
  ⟨{ base with pMt := True }, fun h => ib_false _ (h ⟨trivial, on_fis0⟩)⟩

theorem SHAREDSTAGES_can : ∃ m : Model, ¬On m → Tp m := ⟨base, fun h => (h on_fis0).elim⟩
theorem SHAREDSTAGES_cannot : ∃ m : Model, ¬(¬On m → Tp m) :=
  ⟨{ base with fis := fisTwo }, fun h => h not_on_fisTwo⟩

theorem BRAINPSY_can : ∃ m : Model, Bv m → ¬Ps m := ⟨base, fun h => h.elim⟩
theorem BRAINPSY_cannot : ∃ m : Model, ¬(Bv m → ¬Ps m) :=
  ⟨{ base with pBv := True, pPs := True }, fun h => h trivial trivial⟩

theorem ANIMALBRAIN_can : ∃ m : Model, Ab m → ¬Bv m := ⟨base, fun h => h.1.elim⟩
theorem ANIMALBRAIN_cannot : ∃ m : Model, ¬(Ab m → ¬Bv m) :=
  ⟨{ base with mer := merAnimal, pBv := True }, fun h => h ⟨trivial, rfl⟩ trivial⟩

theorem SOULBRAIN_can : ∃ m : Model, So m → ¬Bv m := ⟨base, fun h => (so_base h).elim⟩
theorem SOULBRAIN_cannot : ∃ m : Model, ¬(So m → ¬Bv m) :=
  ⟨{ base with mer := merSoul, pBv := True }, fun h => h ⟨trivial, id⟩ trivial⟩

theorem ANIMALBIO_can : ∃ m : Model, Ab m → ¬Ps m := ⟨base, fun h => h.1.elim⟩
theorem ANIMALBIO_cannot : ∃ m : Model, ¬(Ab m → ¬Ps m) :=
  ⟨{ base with mer := merAnimal, pPs := True }, fun h => h ⟨trivial, rfl⟩ trivial⟩

theorem SOULNOTPSY_can : ∃ m : Model, So m → ¬Ps m := ⟨base, fun h => (so_base h).elim⟩
theorem SOULNOTPSY_cannot : ∃ m : Model, ¬(So m → ¬Ps m) :=
  ⟨{ base with mer := merSoul, pPs := True }, fun h => h ⟨trivial, id⟩ trivial⟩

theorem SOULNONPHYS_can : ∃ m : Model, So m → N m := ⟨base, fun h => (so_base h).elim⟩
theorem SOULNONPHYS_cannot : ∃ m : Model, ¬(So m → N m) :=
  ⟨{ base with mer := merSoul }, fun h => h ⟨trivial, id⟩⟩

theorem HARMNEEDSSUBJ_can : ∃ m : Model, Db m → Hx m := ⟨base, False.elim⟩
theorem HARMNEEDSSUBJ_cannot : ∃ m : Model, ¬(Db m → Hx m) :=
  ⟨{ base with pDb := True }, fun h => h trivial⟩

theorem NOSOULENDS_can : ∃ m : Model, ¬So m → Ed m := ⟨{ base with pEd := True }, fun _ => trivial⟩
theorem NOSOULENDS_cannot : ∃ m : Model, ¬(¬So m → Ed m) := ⟨base, fun h => h so_base⟩

theorem NOSUBJECT_can : ∃ m : Model, Ed m → ¬Hx m := ⟨base, fun h => h.elim⟩
theorem NOSUBJECT_cannot : ∃ m : Model, ¬(Ed m → ¬Hx m) :=
  ⟨{ base with pEd := True, pHx := True }, fun h => h trivial trivial⟩

theorem SYMMETRY_can : ∃ m : Model, Db m → Pb m := ⟨base, False.elim⟩
theorem SYMMETRY_cannot : ∃ m : Model, ¬(Db m → Pb m) :=
  ⟨{ base with pDb := True }, fun h => h trivial⟩

theorem SOULSURVIVE_can : ∃ m : Model, So m → ¬Ed m := ⟨base, fun h => (so_base h).elim⟩
theorem SOULSURVIVE_cannot : ∃ m : Model, ¬(So m → ¬Ed m) :=
  ⟨{ base with mer := merSoul, pEd := True }, fun h => h ⟨trivial, id⟩ trivial⟩

theorem MORELIFE_can : ∃ m : Model, Db m → Ig m := ⟨base, False.elim⟩
theorem MORELIFE_cannot : ∃ m : Model, ¬(Db m → Ig m) :=
  ⟨{ base with pDb := True }, fun h => h trivial⟩

/-! ### Laws, composition, causation -/

theorem SUMMARYCHOICE_can : ∃ m : Model, Hl m → ¬Kl m := ⟨base, fun h => h.1.elim⟩
theorem SUMMARYCHOICE_cannot : ∃ m : Model, ¬(Hl m → ¬Kl m) :=
  ⟨{ base with laws := ⟨True, False⟩ }, fun h => h ⟨trivial, id⟩ kl_base⟩

theorem GOVKEEP_can : ∃ m : Model, Gv m → Kl m := ⟨base, fun _ => kl_base⟩
theorem GOVKEEP_cannot : ∃ m : Model, ¬(Gv m → Kl m) :=
  ⟨{ base with laws := ⟨False, True⟩, nc := miracle },
   fun h => Bool.noConfusion (h trivial false false rfl)⟩

theorem VAGUECOMP_can : ∃ m : Model, Rs m ∧ Oc m → Ve m :=
  ⟨base, fun ⟨_, _, _, h, _⟩ => h.elim⟩
theorem rs_comp : ∃ a b, ¬ ∃ x, merComp.part a x ∧ merComp.part b x := by
  refine ⟨(2 : Nat), (3 : Nat), fun ⟨x, h2, h3⟩ => ?_⟩
  simp only [merComp] at h2 h3
  omega

theorem oc_comp : Mereology.Oc merComp := ⟨(1 : Nat), (0 : Nat), Or.inr ⟨rfl, rfl⟩, Nat.noConfusion⟩

theorem VAGUECOMP_cannot : ∃ m : Model, ¬(Rs m ∧ Oc m → Ve m) :=
  ⟨{ base with mer := merComp }, fun h => h ⟨rs_comp, oc_comp⟩⟩

theorem ww_base : Ww base := fun c => c.elim

theorem NOCOMPETE_can : ∃ m : Model, Ww m → ¬Pr m := ⟨base, fun _ h => h⟩
theorem NOCOMPETE_cannot : ∃ m : Model, ¬(Ww m → ¬Pr m) :=
  ⟨{ base with pPr := True }, fun h => h ww_base trivial⟩

theorem PROCESSNOTDIFF_can : ∃ m : Model, Th m → ¬Ww m := ⟨base, fun h => h.elim⟩
theorem PROCESSNOTDIFF_cannot : ∃ m : Model, ¬(Th m → ¬Ww m) :=
  ⟨{ base with pTh := True }, fun h => h trivial ww_base⟩

/-! ### Persistence and change -/

theorem TEMPINTR_can : ∃ m : Model, Ch m → Tp m ∨ Pz m := ⟨base, fun _ => Or.inr pz_base⟩
theorem TEMPINTR_cannot : ∃ m : Model, ¬(Ch m → Tp m ∨ Pz m) :=
  ⟨{ base with pCh := True, time := timeE }, fun h => (h trivial).elim id pz_timeE⟩

theorem GENUINECHANGE_can : ∃ m : Model, Ch m → Sc m := ⟨base, False.elim⟩
theorem GENUINECHANGE_cannot : ∃ m : Model, ¬(Ch m → Sc m) :=
  ⟨{ base with pCh := True }, fun h => h trivial⟩

theorem PARTSCHANGE_can : ∃ m : Model, Tp m → ¬Sc m := ⟨base, fun h => h.elim⟩
theorem PARTSCHANGE_cannot : ∃ m : Model, ¬(Tp m → ¬Sc m) :=
  ⟨{ base with pTp := True, pSc := True }, fun h => h trivial trivial⟩

/-! ### Modality -/

theorem CONCRETEWORLDS_can : ∃ m : Model, Pw m ∧ Ef m → Lr m := ⟨base, fun h => h.1.elim⟩
theorem CONCRETEWORLDS_cannot : ∃ m : Model, ¬(Pw m ∧ Ef m → Lr m) :=
  ⟨{ base with pPw := True, pEf := True }, fun h => h ⟨trivial, trivial⟩⟩

theorem MRMULTIVERSE_can : ∃ m : Model, Lr m → Mv m := ⟨base, False.elim⟩
theorem MRMULTIVERSE_cannot : ∃ m : Model, ¬(Lr m → Mv m) :=
  ⟨{ base with pLr := True }, fun h => h trivial⟩

theorem WORLDBOUND_can : ∃ m : Model, Lr m → Wb m := ⟨base, False.elim⟩
theorem WORLDBOUND_cannot : ∃ m : Model, ¬(Lr m → Wb m) :=
  ⟨{ base with pLr := True }, fun h => h trivial⟩

theorem COUNTERPARTNOTSELF_can : ∃ m : Model, Wb m → ¬Hu m := ⟨base, fun h => h.elim⟩
theorem COUNTERPARTNOTSELF_cannot : ∃ m : Model, ¬(Wb m → ¬Hu m) :=
  ⟨{ base with pWb := True, pHu := True }, fun h => h trivial trivial⟩

/-! ### McTaggart and the A-series -/

theorem NEEDSA_can : ∃ m : Model, Tr m → As m := ⟨base, False.elim⟩
theorem NEEDSA_cannot : ∃ m : Model, ¬(Tr m → As m) :=
  ⟨{ base with pTr := True }, fun h => h trivial⟩

theorem BETERNAL_can : ∃ m : Model, ¬As m → Et m := ⟨{ base with time := timeE }, fun _ => et_timeE⟩
theorem BETERNAL_cannot : ∃ m : Model, ¬(¬As m → Et m) :=
  ⟨base, fun h => (h id).elim fun _ h => h.2⟩

theorem APRESENT_can : ∃ m : Model, As m → ¬Et m := ⟨base, False.elim⟩
theorem APRESENT_cannot : ∃ m : Model, ¬(As m → ¬Et m) :=
  ⟨{ base with pAs := True, time := timeE }, fun h => h trivial et_timeE⟩

theorem MCTAGGART_can : ∃ m : Model, As m → Xa m := ⟨base, False.elim⟩
theorem MCTAGGART_cannot : ∃ m : Model, ¬(As m → Xa m) :=
  ⟨{ base with pAs := True }, fun h => NOINCOMPAT _ (h trivial)⟩

theorem THANKGOODNESS_can : ∃ m : Model, Tg m → As m := ⟨base, False.elim⟩
theorem THANKGOODNESS_cannot : ∃ m : Model, ¬(Tg m → As m) :=
  ⟨{ base with pTg := True }, fun h => h trivial⟩

/-! ### Properties and universals -/

theorem PROPKINDS_can : ∃ m : Model, Px m → Ua m ∨ To m ∨ Cy m := ⟨base, False.elim⟩
theorem PROPKINDS_cannot : ∃ m : Model, ¬(Px m → Ua m ∨ To m ∨ Cy m) :=
  ⟨{ base with pPx := True }, fun h => (h trivial).elim ua_base (fun h => h.elim id id)⟩

theorem INSTRELATION_can : ∃ m : Model, Ua m → Ir m := ⟨base, fun h => (ua_base h).elim⟩
theorem INSTRELATION_cannot : ∃ m : Model, ¬(Ua m → Ir m) :=
  ⟨{ base with univ := univImm }, fun h => h ⟨(), trivial⟩⟩

theorem TROPELIKENESS_can : ∃ m : Model, To m ∧ ¬Ua m → Rm m := ⟨base, fun h => h.1.elim⟩
theorem TROPELIKENESS_cannot : ∃ m : Model, ¬(To m ∧ ¬Ua m → Rm m) :=
  ⟨{ base with pTo := True }, fun h => h ⟨trivial, ua_base⟩⟩

theorem CLASSLIKENESS_can : ∃ m : Model, Cy m ∧ ¬Ua m → Rm m := ⟨base, fun h => h.1.elim⟩
theorem CLASSLIKENESS_cannot : ∃ m : Model, ¬(Cy m ∧ ¬Ua m → Rm m) :=
  ⟨{ base with pCy := True }, fun h => h ⟨trivial, ua_base⟩⟩

theorem RESEMBLANCEREGRESS_can : ∃ m : Model, Rm m → Ua m := ⟨base, False.elim⟩
theorem RESEMBLANCEREGRESS_cannot : ∃ m : Model, ¬(Rm m → Ua m) :=
  ⟨{ base with pRm := True }, fun h => ua_base (h trivial)⟩

theorem CLASSPOSSIBLE_can : ∃ m : Model, Cy m ∧ Hk m → Lr m := ⟨base, fun h => h.1.elim⟩
theorem CLASSPOSSIBLE_cannot : ∃ m : Model, ¬(Cy m ∧ Hk m → Lr m) :=
  ⟨{ base with pCy := True, pHk := True }, fun h => h ⟨trivial, trivial⟩⟩

theorem UNINSTANTIATED_can : ∃ m : Model, Ua m ∧ Uu m :=
  ⟨{ base with univ := univUninst }, ⟨(), trivial⟩, (), trivial, fun _ h => h⟩
theorem UNINSTANTIATED_cannot : ∃ m : Model, ¬(Ua m ∧ Uu m) := ⟨base, fun h => ua_base h.1⟩

theorem IMMANENTLOCATION_can : ∃ m : Model, Ua m ∧ ¬Ub m → Wh m :=
  ⟨base, fun h => (ua_base h.1).elim⟩
theorem IMMANENTLOCATION_cannot : ∃ m : Model, ¬(Ua m ∧ ¬Ub m → Wh m) :=
  ⟨{ base with univ := univImm }, fun h => h ⟨⟨(), trivial⟩, ub_univImm⟩⟩

theorem ABSTRACTNONNATURAL_can : ∃ m : Model, Ub m → Z m :=
  ⟨base, fun ⟨_, h, _⟩ => h.elim⟩
theorem ABSTRACTNONNATURAL_cannot : ∃ m : Model, ¬(Ub m → Z m) :=
  ⟨{ base with univ := univTrans }, fun h => h ub_univTrans⟩

theorem THIRDMAN_can : ∃ m : Model, ¬(Ub m ∧ Fs m) := ⟨base, fun ⟨⟨_, h, _⟩, _⟩ => h⟩
theorem THIRDMAN_cannot : ∃ m : Model, ¬¬(Ub m ∧ Fs m) :=
  ⟨{ base with univ := univTrans }, fun h => h ⟨ub_univTrans, fun _ _ => trivial⟩⟩

/-! ### Sufficient reason and spacetime -/

theorem MODALCOLLAPSE_can : ∃ m : Model, Pd m ∧ Xn m → ¬Cu m := ⟨base, fun h => h.1.elim⟩
theorem MODALCOLLAPSE_cannot : ∃ m : Model, ¬(Pd m ∧ Xn m → ¬Cu m) :=
  ⟨{ base with pPd := True, pXn := True, pCu := True }, fun h => h ⟨trivial, trivial⟩ trivial⟩

theorem COSMOLOGICAL_can : ∃ m : Model, Pd m ∧ Cu m → Nb m := ⟨base, fun h => h.1.elim⟩
theorem COSMOLOGICAL_cannot : ∃ m : Model, ¬(Pd m ∧ Cu m → Nb m) :=
  ⟨{ base with pPd := True, pCu := True }, fun h => h ⟨trivial, trivial⟩⟩

theorem CHANCEBRUTE_can : ∃ m : Model, Qr m ∧ Xn m → ¬Pd m := ⟨base, fun h => h.1.elim⟩
theorem CHANCEBRUTE_cannot : ∃ m : Model, ¬(Qr m ∧ Xn m → ¬Pd m) :=
  ⟨{ base with pQr := True, pXn := True, pPd := True }, fun h => h ⟨trivial, trivial⟩ trivial⟩

theorem BUCKET_can : ∃ m : Model, Rw m → Ss m := ⟨base, False.elim⟩
theorem BUCKET_cannot : ∃ m : Model, ¬(Rw m → Ss m) :=
  ⟨{ base with pRw := True }, fun h => h trivial⟩

theorem SHIFTDISTINCT_can : ∃ m : Model, Ss m → Hh m := ⟨base, False.elim⟩
theorem SHIFTDISTINCT_cannot : ∃ m : Model, ¬(Ss m → Hh m) :=
  ⟨{ base with pSs := True }, fun h => h trivial⟩

theorem SHIFTNOREASON_can : ∃ m : Model, Pd m → ¬Hh m := ⟨base, fun h => h.elim⟩
theorem SHIFTNOREASON_cannot : ∃ m : Model, ¬(Pd m → ¬Hh m) :=
  ⟨{ base with pPd := True, pHh := True }, fun h => h trivial trivial⟩

theorem HOLE_can : ∃ m : Model, Hh m → ¬Gy m := ⟨base, fun h => h.elim⟩
theorem HOLE_cannot : ∃ m : Model, ¬(Hh m → ¬Gy m) :=
  ⟨{ base with pHh := True, pGy := True }, fun h => h trivial trivial⟩

/-! ### Time travel -/

theorem CANKILL_can : ∃ m : Model, Tt m → Gk m := ⟨base, False.elim⟩
theorem CANKILL_cannot : ∃ m : Model, ¬(Tt m → Gk m) :=
  ⟨{ base with pTt := True }, fun h => h trivial⟩

theorem CANNOTKILL_can : ∃ m : Model, Tt m → Gu m := ⟨base, False.elim⟩
theorem CANNOTKILL_cannot : ∃ m : Model, ¬(Tt m → Gu m) :=
  ⟨{ base with pTt := True }, fun h => (h trivial).1⟩

theorem NOBOTH_can : ∃ m : Model, ¬(Gk m ∧ Gu m) := ⟨base, fun h => h.1⟩
theorem NOBOTH_cannot : ∃ m : Model, ¬¬(Gk m ∧ Gu m) :=
  ⟨{ base with canRel := True, lived := True, canAll_rel := fun _ => trivial },
    fun h => h ⟨trivial, trivial, id⟩⟩

theorem NOPASTTOVISIT_can : ∃ m : Model, Pz m → ¬Tt m := ⟨base, fun _ h => h.elim⟩
theorem NOPASTTOVISIT_cannot : ∃ m : Model, ¬(Pz m → ¬Tt m) :=
  ⟨{ base with pTt := True }, fun h => h (fun _ h => h.elim) trivial⟩

/-! ### Coincidence -/

theorem MODALINDISCERNIBLE_can : ∃ m : Model, St m ∧ Sm m → Wb m := ⟨base, fun h => h.2.elim⟩
theorem MODALINDISCERNIBLE_cannot : ∃ m : Model, ¬(St m ∧ Sm m → Wb m) :=
  ⟨{ base with pSm := True }, fun h => h ⟨st_base, trivial⟩⟩

theorem NOCOINCIDENCE_can : ∃ m : Model, Se m → St m := ⟨base, fun _ => st_base⟩
theorem NOCOINCIDENCE_cannot : ∃ m : Model, ¬(Se m → St m) :=
  ⟨{ base with mer := merClayTwo }, fun h => st_clayTwo (h se_clayTwo)⟩

theorem OVERLAPPINGWORMS_can : ∃ m : Model, Tp m ∧ Se m → ¬St m := ⟨base, fun h => h.1.elim⟩
theorem OVERLAPPINGWORMS_cannot : ∃ m : Model, ¬(Tp m ∧ Se m → ¬St m) :=
  ⟨{ base with pTp := True, mer := merClayOne }, fun h =>
    h ⟨trivial, se_clayOne⟩ st_clayOne⟩

/-! ### Metaontology -/

theorem VARIANCE_can : ∃ m : Model, Qv m ∧ ¬Hv m := ⟨{ base with pQv := True }, trivial, id⟩
theorem VARIANCE_cannot : ∃ m : Model, ¬(Qv m ∧ ¬Hv m) := ⟨base, fun h => h.1⟩

theorem EASY_can : ∃ m : Model, Ey m ∧ ¬Hv m := ⟨{ base with pEy := True }, trivial, id⟩
theorem EASY_cannot : ∃ m : Model, ¬(Ey m ∧ ¬Hv m) := ⟨base, fun h => h.1⟩

theorem EASYCOMPOSITES_can : ∃ m : Model, Ey m → Oc m := ⟨base, False.elim⟩
theorem EASYCOMPOSITES_cannot : ∃ m : Model, ¬(Ey m → Oc m) :=
  ⟨{ base with pEy := True }, fun h => let ⟨_, _, h, _⟩ := h trivial; h⟩

theorem VERIFICATION_can : ∃ m : Model, Ev m → ¬Hv m ∧ ¬Ey m := ⟨base, False.elim⟩
theorem VERIFICATION_cannot : ∃ m : Model, ¬(Ev m → ¬Hv m ∧ ¬Ey m) :=
  ⟨{ base with pEv := True, pHv := True }, fun h => (h trivial).1 trivial⟩

/-! ### Survival and uploading -/

theorem ANIMALTELE_can : ∃ m : Model, Ab m → ¬Tv m := ⟨base, fun h => h.1.elim⟩
theorem ANIMALTELE_cannot : ∃ m : Model, ¬(Ab m → ¬Tv m) :=
  ⟨{ base with mer := merAnimal, pTv := True }, fun h => h ⟨trivial, rfl⟩ trivial⟩

theorem UPLOADPSYCH_can : ∃ m : Model, Ps m ∧ Uk m → Ue m := ⟨base, fun h => h.1.elim⟩
theorem UPLOADPSYCH_cannot : ∃ m : Model, ¬(Ps m ∧ Uk m → Ue m) :=
  ⟨{ base with pPs := True, pUk := True }, fun h => h ⟨trivial, trivial⟩⟩

theorem UPLOADTELE_can : ∃ m : Model, Ue m → Tv m := ⟨base, False.elim⟩
theorem UPLOADTELE_cannot : ∃ m : Model, ¬(Ue m → Tv m) :=
  ⟨{ base with pUe := True }, fun h => h trivial⟩

theorem GRADUAL_can : ∃ m : Model, Uk m → Ug m := ⟨base, False.elim⟩
theorem GRADUAL_cannot : ∃ m : Model, ¬(Uk m → Ug m) :=
  ⟨{ base with pUk := True }, fun h => h trivial⟩

theorem SAMEEND_can : ∃ m : Model, Ug m → Ue m := ⟨base, False.elim⟩
theorem SAMEEND_cannot : ∃ m : Model, ¬(Ug m → Ue m) :=
  ⟨{ base with pUg := True }, fun h => h trivial⟩

theorem ANIMALUPLOAD_can : ∃ m : Model, Ab m → ¬Ug m := ⟨base, fun h => h.1.elim⟩
theorem ANIMALUPLOAD_cannot : ∃ m : Model, ¬(Ab m → ¬Ug m) :=
  ⟨{ base with mer := merAnimal, pUg := True }, fun h => h ⟨trivial, rfl⟩ trivial⟩

theorem EMULATIONDIGITAL_can : ∃ m : Model, Uk m → Kd m := ⟨base, False.elim⟩
theorem EMULATIONDIGITAL_cannot : ∃ m : Model, ¬(Uk m → Kd m) :=
  ⟨{ base with pUk := True }, fun h => h trivial⟩

/-! ### Necessary connection -/

theorem KNOWABLENECESSITY_can : ∃ m : Model, Na m → Kk m := ⟨base, False.elim⟩
theorem KNOWABLENECESSITY_cannot : ∃ m : Model, ¬(Na m → Kk m) :=
  ⟨{ base with pNa := True }, fun h => h trivial⟩

theorem COPYPRINCIPLE_can : ∃ m : Model, Id m → Io m := ⟨base, False.elim⟩
theorem COPYPRINCIPLE_cannot : ∃ m : Model, ¬(Id m → Io m) :=
  ⟨{ base with pId := True }, fun h => h trivial⟩

theorem NECESSITYGOVERNS_can : ∃ m : Model, Na m → ¬Hl m := ⟨base, fun _ h => h.1⟩
theorem NECESSITYGOVERNS_cannot : ∃ m : Model, ¬(Na m → ¬Hl m) :=
  ⟨{ base with pNa := True, laws := ⟨True, False⟩ }, fun h => h trivial ⟨trivial, id⟩⟩

theorem NECESSITYINDUCTION_can : ∃ m : Model, Kk m → Nj m := ⟨base, False.elim⟩
theorem NECESSITYINDUCTION_cannot : ∃ m : Model, ¬(Kk m → Nj m) :=
  ⟨{ base with pKk := True }, fun h => h trivial⟩

/-! ### Levels -/

theorem IDENTITYMIND_can : ∃ m : Model, Vd m → ¬Dp m := ⟨base, fun h => h.elim⟩
theorem IDENTITYMIND_cannot : ∃ m : Model, ¬(Vd m → ¬Dp m) :=
  ⟨{ base with pVd := True, pDp := True }, fun h => h trivial trivial⟩

theorem ONERELATION_can : ∃ m : Model, Vs m ∨ Vd m ∨ Vz m ∨ Vn m :=
  ⟨{ base with pVs := True }, Or.inl trivial⟩
theorem ONERELATION_cannot : ∃ m : Model, ¬(Vs m ∨ Vd m ∨ Vz m ∨ Vn m) :=
  ⟨base, fun h => h.elim id fun h => h.elim id fun h => h.elim id id⟩

theorem REALIZATIONROLES_can : ∃ m : Model, Vz m → ¬Nz m := ⟨base, fun h => h.elim⟩
theorem REALIZATIONROLES_cannot : ∃ m : Model, ¬(Vz m → ¬Nz m) :=
  ⟨{ base with pVz := True, pNz := True }, fun h => h trivial trivial⟩

/-! ### Repaired after the Truth.Model fix -/

/-- NEEDSRC: responsibility and its source condition can each hold. -/
theorem NEEDSRC_atoms : (∃ m : Model, R m) ∧ (∃ m : Model, S m) :=
  ⟨⟨{ base with resp := fun _ => True }, trivial⟩,
   ⟨{ base with resp := fun _ => True }, fun _ _ h => h () trivial⟩⟩

/-- A classical language: every heap sentence is bivalent, heap 1 is true. -/
def classicalM : Model := { base with truth := Truth.classical }

theorem BIVSHARP_atoms : (∃ m : Model, Cl m) ∧ (∃ m : Model, Gb m) ∧ (∃ m : Model, Hp m) :=
  ⟨⟨classicalM, 0, rfl, rfl⟩, ⟨classicalM, Truth.classical_Gb⟩, ⟨classicalM, 1, rfl⟩⟩

theorem GAPSHARP_can : ∃ m : Model, ¬Gb m ∧ Hp m → Sb m :=
  ⟨classicalM, fun h => (h.1 Truth.classical_Gb).elim⟩
/-- The four-valued language: the liar glut is meaningful but not bivalent,
heap 1 is true, and the bare boundary atom Sb is false. -/
theorem GAPSHARP_cannot : ∃ m : Model, ¬(¬Gb m ∧ Hp m → Sb m) :=
  ⟨{ base with truth := Truth.fde },
   fun h => h ⟨fun hgb => (hgb (true, true) rfl).2 ⟨rfl, rfl⟩, 1, rfl⟩⟩

end MetaAudit
