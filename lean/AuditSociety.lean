/-!
# Premise audit: school choice, theology in public life, social media and children, marriage and family policy, cancel culture

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Schools`: school choice and elite schools (vouchers, the parents' right, gains, sorting, fair opportunity, private and selective schools).
- `Faith`: theology in public life (public reason, the integrity objection, state neutrality, an established church, faith schools).
- `Media`: social media and children (an age limit, harm, the duty to protect, the parents' right, age checks, children's right online).
- `Family`: marriage and family policy (a marriage premium, its effect, neutrality, a universal child benefit, shared cost, reciprocity).
- `Cancel`: cancel culture and accountability (pressing for someone to be fired, hate speech, freedom of association, fear of speaking, a law for workers' views).

Every atom here is normative or empirical and stays primitive, so each
if-claim is independent: `ID_can` and `ID_cannot` give two concrete models.

Check: `lake build AuditSociety`.
-/

/-! ## School choice and elite schools (vouchers, the parents' right, gains, sorting, fair opportunity, private and selective schools) -/

namespace Schools

structure Model where
  pJh : Prop
  pJr : Prop
  pNu : Prop
  pOe : Prop
  pOq : Prop
  pOu : Prop
  pVj : Prop

/-- pupils who use school vouchers to move from public schools to private schools learn more, on average, than they would have learned if they had stayed in the public schools (primitive) -/
def Jh (m : Model) : Prop := m.pJh

/-- school vouchers lead private schools to fill their places with the pupils who need least help, and leave public schools with more of the pupils who need most help (primitive) -/
def Jr (m : Model) : Prop := m.pJr

/-- the government ought to give parents the public money that pays for their child's schooling as a school voucher, which they may spend at any school they choose, public or private (school vouchers) (primitive) -/
def Nu (m : Model) : Prop := m.pNu

/-- justice needs people with the same talents and effort to have the same chances in life (fair equality of opportunity) (primitive) -/
def Oe (m : Model) : Prop := m.pOe

/-- it is permissible for the law to allow private schools and selective schools, even where they give a better education than the schools open to all (primitive) -/
def Oq (m : Model) : Prop := m.pOq

/-- private and selective schools give their pupils better chances of places at the best universities, and of jobs that pay well, than pupils of the same ability get at the schools open to all (primitive) -/
def Ou (m : Model) : Prop := m.pOu

/-- parents have a right to choose how their own children are brought up and taught, including in the parents' own beliefs and values, within limits that protect the children from serious harm (primitive) -/
def Vj (m : Model) : Prop := m.pVj

def base : Model := { pJh := False, pJr := False, pNu := False, pOe := False, pOq := False, pOu := False, pVj := False }

theorem CHOICEVOUCHER_can : ∃ m : Model, Vj m → Nu m :=
  ⟨base, by simp [Nu, Vj, base]⟩

theorem CHOICEVOUCHER_cannot : ∃ m : Model, ¬(Vj m → Nu m) :=
  ⟨{ base with pVj := True }, by simp [Nu, Vj, base]⟩

theorem GAINSVOUCHER_can : ∃ m : Model, Jh m → Nu m :=
  ⟨base, by simp [Jh, Nu, base]⟩

theorem GAINSVOUCHER_cannot : ∃ m : Model, ¬(Jh m → Nu m) :=
  ⟨{ base with pJh := True }, by simp [Jh, Nu, base]⟩

theorem SORTINGBAR_can : ∃ m : Model, Oe m ∧ Jr m → ¬Nu m :=
  ⟨base, by simp [Jr, Nu, Oe, base]⟩

theorem SORTINGBAR_cannot : ∃ m : Model, ¬(Oe m ∧ Jr m → ¬Nu m) :=
  ⟨{ base with pJr := True, pNu := True, pOe := True }, by simp [Jr, Nu, Oe]⟩

theorem EDGEBAR_can : ∃ m : Model, Oe m ∧ Ou m → ¬Oq m :=
  ⟨base, by simp [Oe, Oq, Ou, base]⟩

theorem EDGEBAR_cannot : ∃ m : Model, ¬(Oe m ∧ Ou m → ¬Oq m) :=
  ⟨{ base with pOe := True, pOq := True, pOu := True }, by simp [Oe, Oq, Ou]⟩

theorem PARENTSELITE_can : ∃ m : Model, Vj m → Oq m :=
  ⟨base, by simp [Oq, Vj, base]⟩

theorem PARENTSELITE_cannot : ∃ m : Model, ¬(Vj m → Oq m) :=
  ⟨{ base with pVj := True }, by simp [Oq, Vj, base]⟩

end Schools

/-! ## Theology in public life (public reason, the integrity objection, state neutrality, an established church, faith schools) -/

namespace Faith

structure Model where
  pHe : Prop
  pQq : Prop
  pQy : Prop
  pTn : Prop
  pVj : Prop
  pVx : Prop
  pXw : Prop

/-- the government ought to favour none of the views of the good life that its citizens hold, including their beliefs about God, over the others (state neutrality) (primitive) -/
def He (m : Model) : Prop := m.pHe

/-- it is permissible for citizens and lawmakers to support a law that binds everyone for theological reasons alone (primitive) -/
def Qq (m : Model) : Prop := m.pQq

/-- laws that bind everyone ought to be supported only by reasons that every reasonable citizen can accept, whatever their beliefs about God (public reason) (primitive) -/
def Qy (m : Model) : Prop := m.pQy

/-- asking citizens to support laws only for reasons that others can accept wrongs those whose most basic reasons are theological reasons: it asks them to leave out of public life the beliefs by which they live (primitive) -/
def Tn (m : Model) : Prop := m.pTn

/-- parents have a right to choose how their own children are brought up and taught, including in the parents' own beliefs and values, within limits that protect the children from serious harm (primitive) -/
def Vj (m : Model) : Prop := m.pVj

/-- it is permissible for a country to have an established church (primitive) -/
def Vx (m : Model) : Prop := m.pVx

/-- the government ought to fund faith schools on the same terms as public schools (primitive) -/
def Xw (m : Model) : Prop := m.pXw

def base : Model := { pHe := False, pQq := False, pQy := False, pTn := False, pVj := False, pVx := False, pXw := False }

theorem PUBLICBAR_can : ∃ m : Model, Qy m → ¬Qq m :=
  ⟨base, by simp [Qq, Qy, base]⟩

theorem PUBLICBAR_cannot : ∃ m : Model, ¬(Qy m → ¬Qq m) :=
  ⟨{ base with pQq := True, pQy := True }, by simp [Qq, Qy]⟩

theorem INTEGRITYLAW_can : ∃ m : Model, Tn m → Qq m :=
  ⟨base, by simp [Qq, Tn, base]⟩

theorem INTEGRITYLAW_cannot : ∃ m : Model, ¬(Tn m → Qq m) :=
  ⟨{ base with pTn := True }, by simp [Qq, Tn, base]⟩

theorem NEUTRALBAR_can : ∃ m : Model, He m → ¬Vx m :=
  ⟨base, by simp [He, Vx, base]⟩

theorem NEUTRALBAR_cannot : ∃ m : Model, ¬(He m → ¬Vx m) :=
  ⟨{ base with pHe := True, pVx := True }, by simp [He, Vx]⟩

theorem PARENTSFAITH_can : ∃ m : Model, Vj m → Xw m :=
  ⟨base, by simp [Vj, Xw, base]⟩

theorem PARENTSFAITH_cannot : ∃ m : Model, ¬(Vj m → Xw m) :=
  ⟨{ base with pVj := True }, by simp [Vj, Xw, base]⟩

theorem NEUTRALSCHOOLS_can : ∃ m : Model, He m → ¬Xw m :=
  ⟨base, by simp [He, Xw, base]⟩

theorem NEUTRALSCHOOLS_cannot : ∃ m : Model, ¬(He m → ¬Xw m) :=
  ⟨{ base with pHe := True, pXw := True }, by simp [He, Xw]⟩

end Faith

/-! ## Social media and children (an age limit, harm, the duty to protect, the parents' right, age checks, children's right online) -/

namespace Media

structure Model where
  pCaa : Prop
  pCab : Prop
  pCac : Prop
  pCad : Prop
  pVj : Prop
  pYk : Prop
  pZd : Prop

/-- the government has a duty to protect children from serious harm to their health, including their mental health, even when their parents allow what harms them (primitive) -/
def Caa (m : Model) : Prop := m.pCaa

/-- parents who choose to can keep their own children off social media, or limit their use of it, by settings on their phones and by family rules, without leaving them cut off from their friends (primitive) -/
def Cab (m : Model) : Prop := m.pCab

/-- an age limit for social media accounts can be enforced only by making every user, including adults, prove their age, e.g. by an identity document or a scan of their face (primitive) -/
def Cac (m : Model) : Prop := m.pCac

/-- children of thirteen to fifteen have a right to take part in life online: to speak, to learn and to meet others there (primitive) -/
def Cad (m : Model) : Prop := m.pCad

/-- parents have a right to choose how their own children are brought up and taught, including in the parents' own beliefs and values, within limits that protect the children from serious harm (primitive) -/
def Vj (m : Model) : Prop := m.pVj

/-- the government ought to forbid social media platforms to let children under sixteen have accounts (primitive) -/
def Yk (m : Model) : Prop := m.pYk

/-- heavy use of social media is one of the main causes of the rise in anxiety and depression among teenagers since about 2012 (primitive) -/
def Zd (m : Model) : Prop := m.pZd

def base : Model := { pCaa := False, pCab := False, pCac := False, pCad := False, pVj := False, pYk := False, pZd := False }

theorem PROTECTLIMIT_can : ∃ m : Model, Zd m ∧ Caa m → Yk m :=
  ⟨base, by simp [Caa, Yk, Zd, base]⟩

theorem PROTECTLIMIT_cannot : ∃ m : Model, ¬(Zd m ∧ Caa m → Yk m) :=
  ⟨{ base with pCaa := True, pZd := True }, by simp [Caa, Yk, Zd, base]⟩

theorem PARENTSBAR_can : ∃ m : Model, Vj m ∧ Cab m → ¬Yk m :=
  ⟨base, by simp [Cab, Vj, Yk, base]⟩

theorem PARENTSBAR_cannot : ∃ m : Model, ¬(Vj m ∧ Cab m → ¬Yk m) :=
  ⟨{ base with pCab := True, pVj := True, pYk := True }, by simp [Cab, Vj, Yk]⟩

theorem AGECHECKBAR_can : ∃ m : Model, Cac m → ¬Yk m :=
  ⟨base, by simp [Cac, Yk, base]⟩

theorem AGECHECKBAR_cannot : ∃ m : Model, ¬(Cac m → ¬Yk m) :=
  ⟨{ base with pCac := True, pYk := True }, by simp [Cac, Yk]⟩

theorem VOICEBAR_can : ∃ m : Model, Cad m → ¬Yk m :=
  ⟨base, by simp [Cad, Yk, base]⟩

theorem VOICEBAR_cannot : ∃ m : Model, ¬(Cad m → ¬Yk m) :=
  ⟨{ base with pCad := True, pYk := True }, by simp [Cad, Yk]⟩

end Media

/-! ## Marriage and family policy (a marriage premium, its effect, neutrality, a universal child benefit, shared cost, reciprocity) -/

namespace Family

structure Model where
  pCae : Prop
  pCaf : Prop
  pCag : Prop
  pCah : Prop
  pCai : Prop
  pEb : Prop
  pHe : Prop

/-- the government ought to give married couples advantages in tax or benefits that couples who are not married do not get (primitive) -/
def Cae (m : Model) : Prop := m.pCae

/-- marriage itself makes parents more likely to stay together, and their children better off, than the same parents would be if they raised their children without marrying (primitive) -/
def Caf (m : Model) : Prop := m.pCaf

/-- advantages in tax or benefits for married couples lead few couples to marry, or to stay married, who would not have done so without them (primitive) -/
def Cag (m : Model) : Prop := m.pCag

/-- the government ought to pay parents a regular sum of money for each child they raise, whatever the parents' income and whether or not they work (universal child benefit) (primitive) -/
def Cah (m : Model) : Prop := m.pCah

/-- the cost of raising children ought to be shared by all citizens, not carried by parents alone, since everyone depends on the next generation (primitive) -/
def Cai (m : Model) : Prop := m.pCai

/-- people who are able to work and who live on what others produce ought to contribute something in return (primitive) -/
def Eb (m : Model) : Prop := m.pEb

/-- the government ought to favour none of the views of the good life that its citizens hold, including their beliefs about God, over the others (state neutrality) (primitive) -/
def He (m : Model) : Prop := m.pHe

def base : Model := { pCae := False, pCaf := False, pCag := False, pCah := False, pCai := False, pEb := False, pHe := False }

theorem MARRIAGEBRIDGE_can : ∃ m : Model, Caf m → Cae m :=
  ⟨base, by simp [Cae, Caf, base]⟩

theorem MARRIAGEBRIDGE_cannot : ∃ m : Model, ¬(Caf m → Cae m) :=
  ⟨{ base with pCaf := True }, by simp [Cae, Caf, base]⟩

theorem NEUTRALMARRIAGE_can : ∃ m : Model, He m → ¬Cae m :=
  ⟨base, by simp [Cae, He, base]⟩

theorem NEUTRALMARRIAGE_cannot : ∃ m : Model, ¬(He m → ¬Cae m) :=
  ⟨{ base with pCae := True, pHe := True }, by simp [Cae, He]⟩

theorem SMALLBAR_can : ∃ m : Model, Cag m → ¬Cae m :=
  ⟨base, by simp [Cae, Cag, base]⟩

theorem SMALLBAR_cannot : ∃ m : Model, ¬(Cag m → ¬Cae m) :=
  ⟨{ base with pCae := True, pCag := True }, by simp [Cae, Cag]⟩

theorem SHAREDBRIDGE_can : ∃ m : Model, Cai m → Cah m :=
  ⟨base, by simp [Cah, Cai, base]⟩

theorem SHAREDBRIDGE_cannot : ∃ m : Model, ¬(Cai m → Cah m) :=
  ⟨{ base with pCai := True }, by simp [Cah, Cai, base]⟩

theorem RECIPROCITYCHILD_can : ∃ m : Model, Eb m → ¬Cah m :=
  ⟨base, by simp [Cah, Eb, base]⟩

theorem RECIPROCITYCHILD_cannot : ∃ m : Model, ¬(Eb m → ¬Cah m) :=
  ⟨{ base with pCah := True, pEb := True }, by simp [Cah, Eb]⟩

end Family

/-! ## Cancel culture and accountability (pressing for someone to be fired, hate speech, freedom of association, fear of speaking, a law for workers' views) -/

namespace Cancel

structure Model where
  pCak : Prop
  pCal : Prop
  pCam : Prop
  pCan : Prop
  pCao : Prop
  pZb : Prop
  pZc : Prop

/-- it is sometimes permissible to press an employer to fire someone, or a publisher to drop them, because of lawful views they have expressed outside their work (primitive) -/
def Cak (m : Model) : Prop := m.pCak

/-- it is permissible for anyone to refuse to work with, buy from or listen to someone because of the political views that person expresses (freedom of association) (primitive) -/
def Cal (m : Model) : Prop := m.pCal

/-- the fear of losing one's job or one's friends now keeps many people from saying what they think about political questions (primitive) -/
def Cam (m : Model) : Prop := m.pCam

/-- the law ought to forbid employers to fire workers for lawful political views that the workers express outside their work (primitive) -/
def Can (m : Model) : Prop := m.pCan

/-- no one's job ought to depend on the lawful political views they express outside their work (primitive) -/
def Cao (m : Model) : Prop := m.pCao

/-- hate speech harms the people it targets, beyond offending them (primitive) -/
def Zb (m : Model) : Prop := m.pZb

/-- in open debate, true views tend in time to win out over false ones (marketplace of ideas) (primitive) -/
def Zc (m : Model) : Prop := m.pZc

def base : Model := { pCak := False, pCal := False, pCam := False, pCan := False, pCao := False, pZb := False, pZc := False }

theorem HARMPRESS_can : ∃ m : Model, Zb m → Cak m :=
  ⟨base, by simp [Cak, Zb, base]⟩

theorem HARMPRESS_cannot : ∃ m : Model, ¬(Zb m → Cak m) :=
  ⟨{ base with pZb := True }, by simp [Cak, Zb, base]⟩

theorem ASSOCIATIONPRESS_can : ∃ m : Model, Cal m → Cak m :=
  ⟨base, by simp [Cak, Cal, base]⟩

theorem ASSOCIATIONPRESS_cannot : ∃ m : Model, ¬(Cal m → Cak m) :=
  ⟨{ base with pCal := True }, by simp [Cak, Cal, base]⟩

theorem CHILLBAR_can : ∃ m : Model, Zc m ∧ Cam m → ¬Cak m :=
  ⟨base, by simp [Cak, Cam, Zc, base]⟩

theorem CHILLBAR_cannot : ∃ m : Model, ¬(Zc m ∧ Cam m → ¬Cak m) :=
  ⟨{ base with pCak := True, pCam := True, pZc := True }, by simp [Cak, Cam, Zc]⟩

theorem ASSOCIATIONBAR_can : ∃ m : Model, Cal m → ¬Can m :=
  ⟨base, by simp [Cal, Can, base]⟩

theorem ASSOCIATIONBAR_cannot : ∃ m : Model, ¬(Cal m → ¬Can m) :=
  ⟨{ base with pCal := True, pCan := True }, by simp [Cal, Can]⟩

theorem LIVELIHOOD_can : ∃ m : Model, Cao m ∧ ¬Cak m :=
  ⟨{ base with pCao := True }, by simp [Cao, Cak, base]⟩

theorem LIVELIHOOD_cannot : ∃ m : Model, ¬(Cao m ∧ ¬Cak m) :=
  ⟨base, by simp [Cao, Cak, base]⟩

theorem LIVELIHOODLAW_can : ∃ m : Model, Cao m → Can m :=
  ⟨base, by simp [Can, Cao, base]⟩

theorem LIVELIHOODLAW_cannot : ∃ m : Model, ¬(Cao m → Can m) :=
  ⟨{ base with pCao := True }, by simp [Can, Cao, base]⟩

end Cancel
