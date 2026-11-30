import Reasons
import Logic

/-!
# Premise audit: social and political philosophy

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Justice`: desert, the veil, patterns, self-ownership, socialism.
- `Politics`: authority, autonomy, consent.
- `Law`: positivism, principles, unjust law.
- `Gender`: views of what a woman is; the hierarchy analysis (delegated
  to `Hierarchy`).
- `Race`: races, essences, keeping racial categories.
- `Ideal`: ideal theory, comparisons, feasibility (Oi delegated to `Dilemma`).

Normative atoms (ought, just, legitimate, deserve) stay primitive.
The only meaning postulate is `Ideal.Model.some_reform`.
-/

/-! ## Justice -/

namespace Justice

/-- `Opt`: candidate principles of distribution (with the outcome each gives). -/
structure Model where
  dd : Prop                 -- people deserve their market income
  dt : Prop                 -- people deserve their innate talents
  de : Prop                 -- basic desert exists (owned by AuditEthics)
  Opt : Type
  justOpt : Opt → Prop      -- what justice requires
  veilOpt : Opt → Prop      -- what the parties behind the veil choose
  bestOpt : Opt → Prop      -- the best outcome
  patterned : Opt → Prop    -- the principle is a pattern of distribution
  minW : Opt → Nat          -- well-being of the worst off
  sumW : Opt → Nat          -- aggregate well-being
  li : Prop                 -- people may freely transfer what they justly possess
  inter : Prop              -- keeping the pattern needs continual interference
  ac : Prop                 -- act consequentialism (owned by AuditEthics)
  pk : Prop                 -- parties cannot assign probabilities to positions
  ca : Prop                 -- talents are a common asset
  cm : Prop                 -- constitutive attachments
  rg : Prop                 -- priority of the right over the good
  rd : Prop                 -- justice needs redistributive taxation
  ownBody : Prop
  ownTalents : Prop
  ownLabour : Prop
  xp : Prop                 -- capitalists take part of the value workers produce
  sl : Prop                 -- we ought to prefer socialism
  ay : Prop                 -- socialism is achievable on a large scale
  sd : Prop                 -- socialist principles are desirable
  bs : Prop := False        -- the principles of justice govern the basic structure

def Dd (m : Model) : Prop := m.dd
def Dt (m : Model) : Prop := m.dt
def De (m : Model) : Prop := m.de
/-- Justice needs a pattern: every principle justice requires is patterned. -/
def Pp (m : Model) : Prop := ∀ o, m.justOpt o → m.patterned o
def Li (m : Model) : Prop := m.li
def In (m : Model) : Prop := m.inter
/-- The principles of justice are exactly those chosen behind the veil. -/
def Vi (m : Model) : Prop := ∀ o, m.justOpt o ↔ m.veilOpt o
/-- Maximin is the rule of rational choice behind the veil: what the parties
choose maximizes the position of the worst off. -/
def Mx (m : Model) : Prop := ∀ o, m.veilOpt o → ∀ o', m.minW o' ≤ m.minW o
/-- Justice needs us to maximize aggregate well-being. -/
def Ut (m : Model) : Prop := ∀ o, m.justOpt o → ∀ o', m.sumW o' ≤ m.sumW o
/-- Welfarism plus summing: the best outcome is the one with most aggregate well-being. -/
def Wf (m : Model) : Prop := ∀ o, m.bestOpt o ↔ ∀ o', m.sumW o' ≤ m.sumW o
def Ac (m : Model) : Prop := m.ac
def Pk (m : Model) : Prop := m.pk
def Ca (m : Model) : Prop := m.ca
def Cm (m : Model) : Prop := m.cm
def Rg (m : Model) : Prop := m.rg
def Rd (m : Model) : Prop := m.rd
/-- Self-ownership: each person completely owns body, talents and labour. -/
def Ow (m : Model) : Prop := m.ownBody ∧ m.ownTalents ∧ m.ownLabour
def Xp (m : Model) : Prop := m.xp
def Sl (m : Model) : Prop := m.sl
def Ay (m : Model) : Prop := m.ay
def Sd (m : Model) : Prop := m.sd
/-- The principles of justice govern the basic structure of society (primitive). -/
def Bj (m : Model) : Prop := m.bs

/-- Everything false, one principle that justice does not require. -/
def base : Model :=
  { dd := False, dt := False, de := False, Opt := Unit,
    justOpt := fun _ => False, veilOpt := fun _ => False,
    bestOpt := fun _ => False, patterned := fun _ => False,
    minW := fun _ => 0, sumW := fun _ => 0,
    li := False, inter := False, ac := False, pk := False, ca := False,
    cm := False, rg := False, rd := False,
    ownBody := False, ownTalents := False, ownLabour := False,
    xp := False, sl := False, ay := False, sd := False }

/-- Self-owners. -/
def owners : Model := { base with ownBody := True, ownTalents := True, ownLabour := True }

theorem BASES_can : ∃ m : Model, Dd m → Dt m := ⟨base, fun h => False.elim h⟩
theorem BASES_cannot : ∃ m : Model, ¬(Dd m → Dt m) :=
  ⟨{ base with dd := True }, fun h => h trivial⟩

theorem INCOMEDESERT_can : ∃ m : Model, Dd m → De m := ⟨base, fun h => False.elim h⟩
theorem INCOMEDESERT_cannot : ∃ m : Model, ¬(Dd m → De m) :=
  ⟨{ base with dd := True }, fun h => h trivial⟩

theorem LIBERTYUPSETS_can : ∃ m : Model, Pp m ∧ Li m → In m :=
  ⟨{ base with inter := True }, fun _ => trivial⟩
theorem LIBERTYUPSETS_cannot : ∃ m : Model, ¬(Pp m ∧ Li m → In m) :=
  ⟨{ base with li := True }, fun h => h ⟨fun _ hj => False.elim hj, trivial⟩⟩

theorem VEILSTRUCTURE_can : ∃ m : Model, Vi m → Bj m :=
  ⟨{ base with bs := True }, fun _ => trivial⟩
theorem VEILSTRUCTURE_cannot : ∃ m : Model, ¬(Vi m → Bj m) :=
  ⟨base, fun h => h (fun _ => Iff.rfl)⟩

theorem STRUCTUREPATTERN_can : ∃ m : Model, Bj m → Pp m :=
  ⟨base, fun _ _ hj => False.elim hj⟩
theorem STRUCTUREPATTERN_cannot : ∃ m : Model, ¬(Bj m → Pp m) :=
  ⟨{ base with bs := True, justOpt := fun _ => True },
   fun h => h trivial () trivial⟩

/-- Two principles: one is best for the worst off, the other has more in total. -/
def diverge : Model :=
  { Opt := Bool, justOpt := fun o => o = true, veilOpt := fun o => o = true,
    bestOpt := fun _ => False, patterned := fun _ => False,
    minW := fun o => if o then 1 else 0, sumW := fun o => if o then 1 else 5,
    ac := False, li := False, inter := False, pk := False, ca := False,
    cm := False, rg := False, rd := False, dd := False, dt := False, de := False,
    ownBody := False, ownTalents := False, ownLabour := False,
    xp := False, sl := False, ay := False, sd := False }

theorem VEILMAX_can : ∃ m : Model, Vi m ∧ Mx m → ¬Ut m :=
  ⟨diverge, fun _ hu => absurd (hu true rfl false) (by decide)⟩
theorem VEILMAX_cannot : ∃ m : Model, ¬(Vi m ∧ Mx m → ¬Ut m) :=
  ⟨{ base with justOpt := fun _ => True, veilOpt := fun _ => True },
   fun h => h ⟨fun _ => Iff.rfl, fun _ _ _ => Nat.le_refl _⟩ (fun _ _ _ => Nat.le_refl _)⟩

theorem CONSJUST_can : ∃ m : Model, Ac m ∧ Wf m → Ut m :=
  ⟨base, fun h => False.elim h.1⟩
/-- Consequentialist welfarism about the good, while justice requires the
principle with less aggregate well-being. -/
def welfarist : Model :=
  { Opt := Bool, ac := True, li := False, inter := False, pk := False, ca := False,
    cm := False, rg := False, rd := False, dd := False, dt := False, de := False,
    ownBody := False, ownTalents := False, ownLabour := False,
    xp := False, sl := False, ay := False, sd := False, justOpt := fun o => o = false,
    veilOpt := fun _ => False, patterned := fun _ => False,
    minW := fun _ => 0, sumW := fun o => if o then 1 else 0,
    bestOpt := fun o => ∀ o' : Bool, (if o' then 1 else 0) ≤ (if o then 1 else 0) }
theorem CONSJUST_cannot : ∃ m : Model, ¬(Ac m ∧ Wf m → Ut m) :=
  ⟨welfarist, fun h => absurd (h ⟨trivial, fun _ => Iff.rfl⟩ false rfl true) (by decide)⟩

theorem MAXIMINCOND_can : ∃ m : Model, Mx m → Pk m := ⟨{ base with pk := True }, fun _ => trivial⟩
theorem MAXIMINCOND_cannot : ∃ m : Model, ¬(Mx m → Pk m) :=
  ⟨base, fun h => h (fun _ hv => False.elim hv)⟩

theorem UNENCUMBERED_can : ∃ m : Model, Rg m → ¬Cm m := ⟨base, fun h => False.elim h⟩
theorem UNENCUMBERED_cannot : ∃ m : Model, ¬(Rg m → ¬Cm m) :=
  ⟨{ base with rg := True, cm := True }, fun h => h trivial trivial⟩

theorem ASSETCOMMUNITY_can : ∃ m : Model, Ca m → Cm m := ⟨base, fun h => False.elim h⟩
theorem ASSETCOMMUNITY_cannot : ∃ m : Model, ¬(Ca m → Cm m) :=
  ⟨{ base with ca := True }, fun h => h trivial⟩

theorem TAXLABOUR_can : ∃ m : Model, Ow m → ¬Rd m := ⟨base, fun h => False.elim h.1⟩
theorem TAXLABOUR_cannot : ∃ m : Model, ¬(Ow m → ¬Rd m) :=
  ⟨{ owners with rd := True }, fun h => h ⟨trivial, trivial, trivial⟩ trivial⟩

theorem OWNNOTCOMMON_can : ∃ m : Model, Ow m → ¬Ca m := ⟨base, fun h => False.elim h.1⟩
theorem OWNNOTCOMMON_cannot : ∃ m : Model, ¬(Ow m → ¬Ca m) :=
  ⟨{ owners with ca := True }, fun h => h ⟨trivial, trivial, trivial⟩ trivial⟩

theorem LOTTERYASSET_can : ∃ m : Model, ¬Dt m → Ca m := ⟨{ base with ca := True }, fun _ => trivial⟩
theorem LOTTERYASSET_cannot : ∃ m : Model, ¬(¬Dt m → Ca m) :=
  ⟨base, fun h => h (fun hd => hd)⟩

theorem PREFERACHIEVABLE_can : ∃ m : Model, Sl m → Ay m := ⟨base, fun h => False.elim h⟩
theorem PREFERACHIEVABLE_cannot : ∃ m : Model, ¬(Sl m → Ay m) :=
  ⟨{ base with sl := True }, fun h => h trivial⟩

theorem EXPLOITSOCIALISM_can : ∃ m : Model, Xp m → Sl m := ⟨base, fun h => False.elim h⟩
theorem EXPLOITSOCIALISM_cannot : ∃ m : Model, ¬(Xp m → Sl m) :=
  ⟨{ base with xp := True }, fun h => h trivial⟩

theorem EXPLOITOWN_can : ∃ m : Model, Xp m → Ow m := ⟨base, fun h => False.elim h⟩
theorem EXPLOITOWN_cannot : ∃ m : Model, ¬(Xp m → Ow m) :=
  ⟨{ base with xp := True }, fun h => (h trivial).1⟩

theorem CONSENTINGADULTS_can : ∃ m : Model, Ow m → ¬Sl m := ⟨base, fun h => False.elim h.1⟩
theorem CONSENTINGADULTS_cannot : ∃ m : Model, ¬(Ow m → ¬Sl m) :=
  ⟨{ owners with sl := True }, fun h => h ⟨trivial, trivial, trivial⟩ trivial⟩

theorem DESIRABLEPREFER_can : ∃ m : Model, Sd m → Sl m := ⟨base, fun h => False.elim h⟩
theorem DESIRABLEPREFER_cannot : ∃ m : Model, ¬(Sd m → Sl m) :=
  ⟨{ base with sd := True }, fun h => h trivial⟩

end Justice

/-! ## Authority, autonomy, consent -/

namespace Politics

structure Model where
  Act : Type
  Gov : Type
  commands : Gov → Act → Prop
  ought : Act → Prop        -- what one ought to do, all things considered
  judged : Act → Prop       -- what one's own moral judgment says to do
  cn : Prop                 -- citizens have consented to their government
  s : Prop                  -- source freedom (owned by AuditMetaphysics)

/-- A duty to act on one's own moral judgment: one ought to do exactly what
one judges right. -/
def Au (m : Model) : Prop := ∀ a, m.ought a ↔ m.judged a
/-- Some government has legitimate authority: one ought to do whatever it commands. -/
def Ah (m : Model) : Prop := ∃ g, ∀ a, m.commands g a → m.ought a
def Cn (m : Model) : Prop := m.cn
def S (m : Model) : Prop := m.s

/-- No government. -/
def anarchy : Model :=
  { Act := Unit, Gov := Empty, commands := fun _ _ => False,
    ought := fun _ => True, judged := fun _ => True, cn := False, s := False }

/-- One government whose commands match one's own judgment (the service reply). -/
def service : Model :=
  { Act := Unit, Gov := Unit, commands := fun _ _ => True,
    ought := fun _ => True, judged := fun _ => True, cn := False, s := False }

theorem AUTONOMYNOAUTH_can : ∃ m : Model, Au m → ¬Ah m :=
  ⟨anarchy, fun _ ⟨g, _⟩ => nomatch g⟩
theorem AUTONOMYNOAUTH_cannot : ∃ m : Model, ¬(Au m → ¬Ah m) :=
  ⟨service, fun h => h (fun _ => Iff.rfl) ⟨(), fun _ _ => trivial⟩⟩

theorem CONSENT_can : ∃ m : Model, Ah m → Cn m := ⟨anarchy, fun ⟨g, _⟩ => nomatch g⟩
theorem CONSENT_cannot : ∃ m : Model, ¬(Ah m → Cn m) :=
  ⟨service, fun h => h ⟨(), fun _ _ => trivial⟩⟩

theorem AUTONOMYSOURCE_can : ∃ m : Model, Au m → S m :=
  ⟨{ anarchy with s := True }, fun _ => trivial⟩
theorem AUTONOMYSOURCE_cannot : ∃ m : Model, ¬(Au m → S m) :=
  ⟨anarchy, fun h => h (fun _ => Iff.rfl)⟩

end Politics

/-! ## Law -/

namespace Law

structure Model where
  Rule : Type
  law : Rule → Prop         -- the rule is valid law
  pedigree : Rule → Prop    -- the rule has a social source
  recog : Prop              -- an accepted social rule makes moral value count
  just : Rule → Prop        -- the rule is just (has moral value)
  tj : Prop                 -- theoretical disagreement occurs
  lc : Prop                 -- every legal system claims legitimate authority

/-- Positivism: a rule is law iff it has a social source, or an accepted
social rule makes its moral value count and it has that value. -/
def Lw (m : Model) : Prop := ∀ r, m.law r ↔ (m.pedigree r ∨ (m.recog ∧ m.just r))
/-- Some law binds by its moral weight, not by a social source. -/
def Pl (m : Model) : Prop := ∃ r, m.law r ∧ m.just r ∧ ¬ m.pedigree r
def Uj (m : Model) : Prop := ∃ r, m.law r ∧ ¬ m.just r
def Tj (m : Model) : Prop := m.tj
def Lc (m : Model) : Prop := m.lc

/-- Natural law: the one rule is law because it is just; no social source. -/
def natural : Model :=
  { Rule := Unit, law := fun _ => True, pedigree := fun _ => False, recog := False,
    just := fun _ => True, tj := False, lc := False }
/-- Inclusive positivism: the rule of recognition points to morality. -/
def inclusive : Model := { natural with recog := True, tj := True, lc := True }
/-- Exclusive positivism with an unjust law. -/
def hard : Model := { natural with pedigree := fun _ => True, just := fun _ => False }

theorem PRINCIPLESNOTSOCIAL_can : ∃ m : Model, Pl m → ¬Lw m :=
  ⟨natural, fun _ h => ((h ()).1 trivial).elim id (fun h => h.1)⟩
theorem PRINCIPLESNOTSOCIAL_cannot : ∃ m : Model, ¬(Pl m → ¬Lw m) :=
  ⟨inclusive, fun h => h ⟨(), trivial, trivial, id⟩
    (fun _ => ⟨fun _ => Or.inr ⟨trivial, trivial⟩, fun _ => trivial⟩)⟩

theorem LEXINIUSTA_can : ∃ m : Model, ¬Lw m ∧ ¬Uj m :=
  ⟨natural, fun h => ((h ()).1 trivial).elim id (fun h => h.1),
   fun ⟨_, _, hn⟩ => hn trivial⟩
theorem LEXINIUSTA_cannot : ∃ m : Model, ¬(¬Lw m ∧ ¬Uj m) :=
  ⟨hard, fun h => h.1 (fun _ => ⟨fun _ => Or.inl trivial, fun _ => trivial⟩)⟩

theorem DISAGREENOTSOCIAL_can : ∃ m : Model, Tj m → ¬Lw m := ⟨natural, fun h => False.elim h⟩
theorem DISAGREENOTSOCIAL_cannot : ∃ m : Model, ¬(Tj m → ¬Lw m) :=
  ⟨inclusive, fun h => h trivial (fun _ => ⟨fun _ => Or.inr ⟨trivial, trivial⟩, fun _ => trivial⟩)⟩

theorem AUTHORITYSOURCES_can : ∃ m : Model, Lc m → ¬Pl m := ⟨natural, fun h => False.elim h⟩
theorem AUTHORITYSOURCES_cannot : ∃ m : Model, ¬(Lc m → ¬Pl m) :=
  ⟨inclusive, fun h => h trivial ⟨(), trivial, trivial, id⟩⟩

end Law

/-! ## Gender -/

namespace Gender

/-- Persons and social positions come from the `Hierarchy` model; `h.best`
is the property of being a woman. -/
structure Model where
  h : Hierarchy.Model
  man : h.Person → Prop
  female : h.Person → Prop    -- adult human female
  male : h.Person → Prop      -- adult human male
  identW : h.Person → Prop    -- has the gender identity of a woman
  identM : h.Person → Prop
  wPos : h.Position → Prop    -- a position held through being seen as female
  mPos : h.Position → Prop
  ga : Prop                   -- we ought to define gender terms amelioratively
  kg : Prop                   -- we ought to keep gender categories' present meaning
  xg : Prop                   -- we ought to work toward a society without gender
  acceptable : (h.Person → Prop) → Prop  -- an acceptable concept of woman
  trans : h.Person → Prop     -- is a trans woman

def Hg (m : Model) : Prop := Hierarchy.Hg m.h
def Ws (m : Model) : Prop := Hierarchy.Ws m.h
/-- Biological view. -/
def Gx (m : Model) : Prop :=
  (∀ p, m.h.best p ↔ m.female p) ∧ (∀ p, m.man p ↔ m.male p)
/-- Psychological view. -/
def Gp (m : Model) : Prop :=
  (∀ p, m.h.best p ↔ m.identW p) ∧ (∀ p, m.man p ↔ m.identM p)
/-- Social view: being a woman is holding some (perhaps not one) of the
positions held through being seen as female. -/
def Gq (m : Model) : Prop :=
  (∀ p, m.h.best p ↔ ∃ pos, m.wPos pos ∧ m.h.occupies p pos) ∧
  (∀ p, m.man p ↔ ∃ pos, m.mPos pos ∧ m.h.occupies p pos)
def Ga (m : Model) : Prop := m.ga
def Kg (m : Model) : Prop := m.kg
def Xg (m : Model) : Prop := m.xg
/-- Every acceptable concept of woman applies to every trans woman. -/
def Ti (m : Model) : Prop := ∀ c, m.acceptable c → ∀ p, m.trans p → c p

/-- One person, one position (the subordinated one); she is a woman,
occupies it, and is female; nothing else holds. -/
def one : Model :=
  { h := { Person := Unit, Position := Unit, occupies := fun _ _ => True,
           subordFemale := (), best := fun _ => True },
    man := fun _ => False, female := fun _ => True, male := fun _ => False,
    identW := fun _ => False, identM := fun _ => False,
    wPos := fun _ => False, mPos := fun _ => False,
    ga := False, kg := False, xg := False,
    acceptable := fun _ => False, trans := fun _ => False }

/-- Two women in two different woman-positions (say, raced positions). -/
def split : Model :=
  { h := { Person := Bool, Position := Bool, occupies := fun p pos => p = pos,
           subordFemale := true, best := fun _ => True },
    man := fun _ => False, female := fun _ => True, male := fun _ => False,
    identW := fun _ => False, identM := fun _ => False,
    wPos := fun _ => True, mPos := fun _ => False,
    ga := False, kg := False, xg := False,
    acceptable := fun _ => False, trans := fun _ => False }

theorem one_Hg : Hg one := rfl

theorem GENDERREAL_can : ∃ m : Model, Gx m ∨ Gp m ∨ Gq m :=
  ⟨one, Or.inl ⟨fun _ => Iff.rfl, fun _ => Iff.rfl⟩⟩
theorem GENDERREAL_cannot : ∃ m : Model, ¬(Gx m ∨ Gp m ∨ Gq m) :=
  ⟨{ one with female := fun _ => False },
   fun h => h.elim (fun h => (h.1 ()).1 trivial)
     (fun h => h.elim (fun h => (h.1 ()).1 trivial)
       (fun h => let ⟨_, hw, _⟩ := (h.1 ()).1 trivial; hw))⟩

theorem SOCIALSHARED_can : ∃ m : Model, Gq m → Ws m :=
  ⟨one, fun _ => ⟨(), fun _ => ⟨fun _ => trivial, fun _ => trivial⟩⟩⟩
theorem SOCIALSHARED_cannot : ∃ m : Model, ¬(Gq m → Ws m) := by
  refine ⟨split, fun h => ?_⟩
  have hq : Gq split :=
    ⟨fun p => ⟨fun _ => ⟨p, trivial, rfl⟩, fun _ => trivial⟩,
     fun _ => ⟨False.elim, fun ⟨_, hm, _⟩ => hm⟩⟩
  obtain ⟨pos, hpos⟩ := h hq
  have ht : true = pos := (hpos true).1 trivial
  have hf : false = pos := (hpos false).1 trivial
  exact Bool.noConfusion (ht.trans hf.symm)

theorem AMELIORATE_can : ∃ m : Model, Ga m ∧ ¬Kg m :=
  ⟨{ one with ga := True }, trivial, fun h => h⟩
theorem AMELIORATE_cannot : ∃ m : Model, ¬(Ga m ∧ ¬Kg m) := ⟨one, fun h => h.1⟩

theorem HIERARCHY_can : ∃ m : Model, Ga m → Hg m := ⟨one, fun _ => one_Hg⟩
theorem HIERARCHY_cannot : ∃ m : Model, ¬(Ga m → Hg m) :=
  ⟨{ one with ga := True, h := { one.h with occupies := fun _ _ => False } },
   fun h => (congrFun (h trivial) ()).mp trivial⟩

theorem HIERARCHYEND_can : ∃ m : Model, Hg m → Xg m :=
  ⟨{ one with xg := True }, fun _ => trivial⟩
theorem HIERARCHYEND_cannot : ∃ m : Model, ¬(Hg m → Xg m) := ⟨one, fun h => h one_Hg⟩

/-- A trans woman who is not seen as female; acceptable concepts count her. -/
def excluded : Model :=
  { one with h := { one.h with occupies := fun _ _ => False, best := fun _ => False },
             trans := fun _ => True, acceptable := fun _ => True }
/-- A trans woman seen as female and subordinated for it (the reply). -/
def included : Model :=
  { one with trans := fun _ => True, acceptable := fun c => c = fun _ => True }

theorem HIERARCHYEXCLUDES_can : ∃ m : Model, Hg m → ¬Ti m :=
  ⟨excluded, fun _ ht => ht (fun _ => False) trivial () trivial⟩
theorem HIERARCHYEXCLUDES_cannot : ∃ m : Model, ¬(Hg m → ¬Ti m) :=
  ⟨included, fun h => h rfl (fun _ hc _ _ => hc ▸ trivial)⟩

end Gender

/-! ## Race -/

namespace Race

/-- `Form`: ways of using racial categories; `present` is their present meaning. -/
structure Model where
  Form : Type
  present : Form
  oughtUse : Form → Prop    -- we ought to use the categories in this form
  rests : Form → Prop       -- this form rests on belief in racial essences
  re : Prop                 -- racial essences exist
  rb : Prop                 -- races are biologically real
  ro : Prop                 -- races are real social groups
  gc : Prop                 -- genetic clustering matches common racial divisions
  tk : Prop                 -- fighting racial injustice needs racial categories

def Mr (m : Model) : Prop := m.oughtUse m.present
def Kr (m : Model) : Prop := ∃ f, m.oughtUse f
def Ep (m : Model) : Prop := m.rests m.present
def Rq (m : Model) : Prop := ∃ f, ¬ m.rests f
def Re (m : Model) : Prop := m.re
def Rb (m : Model) : Prop := m.rb
def Ro (m : Model) : Prop := m.ro
def Gc (m : Model) : Prop := m.gc
def Tk (m : Model) : Prop := m.tk

/-- One form, resting on a belief in essences; nothing else holds. -/
def base : Model :=
  { Form := Unit, present := (), oughtUse := fun _ => False, rests := fun _ => True,
    re := False, rb := False, ro := False, gc := False, tk := False }

theorem BIOESSENCE_can : ∃ m : Model, Rb m → Re m := ⟨base, fun h => False.elim h⟩
theorem BIOESSENCE_cannot : ∃ m : Model, ¬(Rb m → Re m) :=
  ⟨{ base with rb := True }, fun h => h trivial⟩

theorem SOCIALESSENCE_can : ∃ m : Model, Ro m → Re m := ⟨base, fun h => False.elim h⟩
theorem SOCIALESSENCE_cannot : ∃ m : Model, ¬(Ro m → Re m) :=
  ⟨{ base with ro := True }, fun h => h trivial⟩

theorem CLUSTERRACE_can : ∃ m : Model, Gc m → Rb m := ⟨base, fun h => False.elim h⟩
theorem CLUSTERRACE_cannot : ∃ m : Model, ¬(Gc m → Rb m) :=
  ⟨{ base with gc := True }, fun h => h trivial⟩

theorem FALSEBELIEF_can : ∃ m : Model, Ep m ∧ ¬Re m → ¬Mr m := ⟨base, fun _ h => h⟩
theorem FALSEBELIEF_cannot : ∃ m : Model, ¬(Ep m ∧ ¬Re m → ¬Mr m) :=
  ⟨{ base with oughtUse := fun _ => True }, fun h => h ⟨trivial, id⟩ trivial⟩

theorem CONSERVE_can : ∃ m : Model, Mr m ∧ Kr m :=
  ⟨{ base with oughtUse := fun _ => True }, trivial, (), trivial⟩
theorem CONSERVE_cannot : ∃ m : Model, ¬(Mr m ∧ Kr m) := ⟨base, fun h => h.1⟩

theorem DROPFALSE_can : ∃ m : Model, Ep m ∧ ¬Re m ∧ ¬Rq m → ¬Kr m :=
  ⟨base, fun _ ⟨_, h⟩ => h⟩
theorem DROPFALSE_cannot : ∃ m : Model, ¬(Ep m ∧ ¬Re m ∧ ¬Rq m → ¬Kr m) :=
  ⟨{ base with oughtUse := fun _ => True },
   fun h => h ⟨trivial, id, fun ⟨_, hn⟩ => hn trivial⟩ ⟨(), trivial⟩⟩

theorem TRACKKEEP_can : ∃ m : Model, Tk m → Kr m := ⟨base, fun h => False.elim h⟩
theorem TRACKKEEP_cannot : ∃ m : Model, ¬(Tk m → Kr m) :=
  ⟨{ base with tk := True }, fun h => let ⟨_, hu⟩ := h trivial; hu⟩

end Race

/-! ## Ideal and nonideal theory -/

namespace Ideal

/-- `d`: worlds, open worlds and oughts (for Oi). `Pair`: pairs of societies
to compare; `reform` marks a pair of a society and a reform of it. -/
structure Model where
  d : Dilemma.Model
  justReq : (d.W → Prop) → Prop     -- a principle of justice requires this
  achievable : (d.W → Prop) → Prop  -- people as they are will bring this about
  Pair : Type
  reform : Pair → Prop
  judgeable : Pair → Prop  -- we can know which is more just without knowing the ideal
  choosable : Pair → Prop  -- we can choose this reform as a path toward justice without the ideal
  /-- Meaning postulate: some society has a reform to compare it with. -/
  some_reform : ∃ p, reform p

def Oi (m : Model) : Prop := Dilemma.Oi m.d
def Fq (m : Model) : Prop := ∀ a, m.justReq a → m.achievable a
/-- Ideal theory comes first: no reform can be chosen as a path toward justice without the
ideal. Choosing is apart from judging, so NEEDIDEAL is left open. -/
def Iq (m : Model) : Prop := ∀ p, m.reform p → ¬ m.choosable p
/-- Any two societies can be compared without knowing the ideal. -/
def Jc (m : Model) : Prop := ∀ p, m.judgeable p

def dl : Dilemma.Model := { W := Unit, open_ := fun _ => True, Ought := fun _ => False }

/-- Nothing is required, one reform pair that cannot be judged without the ideal. -/
def base : Model :=
  { d := dl, justReq := fun _ => False, achievable := fun _ => False,
    Pair := Unit, reform := fun _ => True, judgeable := fun _ => False,
    choosable := fun _ => False, some_reform := ⟨(), trivial⟩ }

theorem COMPLIANCE_can : ∃ m : Model, Fq m → ¬Iq m :=
  ⟨{ base with choosable := fun _ => True }, fun _ hi => hi () trivial trivial⟩
theorem COMPLIANCE_cannot : ∃ m : Model, ¬(Fq m → ¬Iq m) :=
  ⟨base, fun h => h (fun _ hr => False.elim hr) (fun _ _ hj => hj)⟩

theorem OICFEASIBLE_can : ∃ m : Model, Oi m → Fq m := ⟨base, fun _ _ hr => hr⟩
/-- OIC holds (nothing is out of reach), but justice requires what people
as they are will not do. -/
theorem OICFEASIBLE_cannot : ∃ m : Model, ¬(Oi m → Fq m) :=
  ⟨{ base with justReq := fun _ => True },
   fun h => h (fun _ ho => False.elim ho) (fun _ => True) trivial⟩

theorem NEEDIDEAL_can : ∃ m : Model, Iq m → ¬Jc m := ⟨base, fun _ hj => hj ()⟩
/-- Simmons: no reform is chosen without the ideal, yet every pair can be judged without it. -/
theorem NEEDIDEAL_cannot : ∃ m : Model, ¬(Iq m → ¬Jc m) :=
  ⟨{ base with judgeable := fun _ => True }, fun h => h (fun _ _ hc => hc) (fun _ => trivial)⟩

end Ideal
