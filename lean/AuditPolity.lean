/-!
# Premise audit: price gouging, experts or voters, compulsory voting, nationalism

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Gouging`: price gouging (a ban, its wrongness, shortages, need, free transfer, nonworseness).
- `Experts`: experts or voters (the competence principle, voter knowledge, better policies, equal say, the demographic objection).
- `Voting`: compulsory voting (a duty to vote, policies for the poor, equal say, the harm principle, competence).
- `Nations`: nationalism and globalism (self-rule, solidarity, great dangers, citizens first, attachments, equal worth).

Every atom here is normative or empirical and stays primitive, so each
if-claim is independent: `ID_can` and `ID_cannot` give two concrete models.

Check: `lake build AuditPolity`.
-/

/-! ## Price gouging (a ban, its wrongness, shortages, need, free transfer, nonworseness) -/

namespace Gouging

structure Model where
  pEk : Prop
  pLh : Prop
  pLi : Prop
  pXd : Prop
  pXu : Prop
  pYq : Prop
  pZi : Prop

/-- in an emergency, prices far above ordinary prices bring in few more necessities: mostly they move the necessities there are to those who can pay most (primitive) -/
def Ek (m : Model) : Prop := m.pEk

/-- in an emergency, necessities ought to go first to those who need them most, not to those who can pay most (primitive) -/
def Lh (m : Model) : Prop := m.pLh

/-- people may freely transfer what they justly possess (primitive) -/
def Li (m : Model) : Prop := m.pLi

/-- the government ought to ban price gouging: raising the prices of necessities far above their ordinary prices in an emergency (primitive) -/
def Xd (m : Model) : Prop := m.pXd

/-- it is wrong for a seller to raise the prices of necessities far above their ordinary prices in an emergency (primitive) -/
def Xu (m : Model) : Prop := m.pXu

/-- a ban on price gouging leads to worse shortages of necessities in an emergency than there would be without the ban (primitive) -/
def Yq (m : Model) : Prop := m.pYq

/-- a seller who sells necessities in an emergency at prices far above their ordinary prices does no greater wrong than a seller who does not sell them there at all (primitive) -/
def Zi (m : Model) : Prop := m.pZi

def base : Model := { pEk := False, pLh := False, pLi := False, pXd := False, pXu := False, pYq := False, pZi := False }

theorem WRONGBAN_can : ∃ m : Model, Xu m → Xd m :=
  ⟨base, by simp [Xd, Xu, base]⟩

theorem WRONGBAN_cannot : ∃ m : Model, ¬(Xu m → Xd m) :=
  ⟨{ base with pXu := True }, by simp [Xd, Xu, base]⟩

theorem SHORTAGEBAR_can : ∃ m : Model, Yq m → ¬Xd m :=
  ⟨base, by simp [Xd, Yq, base]⟩

theorem SHORTAGEBAR_cannot : ∃ m : Model, ¬(Yq m → ¬Xd m) :=
  ⟨{ base with pYq := True, pXd := True }, by simp [Xd, Yq]⟩

theorem NEEDBAN_can : ∃ m : Model, Lh m ∧ Ek m → Xd m :=
  ⟨base, by simp [Ek, Lh, Xd, base]⟩

theorem NEEDBAN_cannot : ∃ m : Model, ¬(Lh m ∧ Ek m → Xd m) :=
  ⟨{ base with pLh := True, pEk := True }, by simp [Ek, Lh, Xd, base]⟩

theorem FREEPRICE_can : ∃ m : Model, Li m → ¬Xd m :=
  ⟨base, by simp [Li, Xd, base]⟩

theorem FREEPRICE_cannot : ∃ m : Model, ¬(Li m → ¬Xd m) :=
  ⟨{ base with pLi := True, pXd := True }, by simp [Li, Xd]⟩

theorem NONWORSEBAR_can : ∃ m : Model, Zi m → ¬Xu m :=
  ⟨base, by simp [Xu, Zi, base]⟩

theorem NONWORSEBAR_cannot : ∃ m : Model, ¬(Zi m → ¬Xu m) :=
  ⟨{ base with pZi := True, pXu := True }, by simp [Xu, Zi]⟩

end Gouging

/-! ## Experts or voters (the competence principle, voter knowledge, better policies, equal say, the demographic objection) -/

namespace Experts

structure Model where
  pJx : Prop
  pKy : Prop
  pMe : Prop
  pNp : Prop
  pOp : Prop
  pOy : Prop
  pQo : Prop

/-- most citizens who vote know so little about politics that they cannot judge well which policies would serve even their own aims (primitive) -/
def Jx (m : Model) : Prop := m.pJx

/-- people have a right not to have political power used over them by those who choose incompetently or dishonestly (the competence principle) (primitive) -/
def Ky (m : Model) : Prop := m.pKy

/-- on some political questions, the final choice ought to rest with those who know most about them, not with all citizens equally (epistocracy) (primitive) -/
def Me (m : Model) : Prop := m.pMe

/-- on some political questions, those who know most about them would choose policies that serve citizens better than the policies chosen by a vote in which all citizens count equally (primitive) -/
def Np (m : Model) : Prop := m.pNp

/-- the right way to share political power is whatever way leads to the best policies for those governed: equal votes have no value in themselves (primitive) -/
def Op (m : Model) : Prop := m.pOp

/-- treating citizens as equals needs an equal say for each of them in political choices (primitive) -/
def Oy (m : Model) : Prop := m.pOy

/-- any test of political knowledge would give more power to groups that are already richer and more educated, and their choices would favour their own interests (primitive) -/
def Qo (m : Model) : Prop := m.pQo

def base : Model := { pJx := False, pKy := False, pMe := False, pNp := False, pOp := False, pOy := False, pQo := False }

theorem COMPETENCERULE_can : ∃ m : Model, Ky m ∧ Jx m → Me m :=
  ⟨base, by simp [Jx, Ky, Me, base]⟩

theorem COMPETENCERULE_cannot : ∃ m : Model, ¬(Ky m ∧ Jx m → Me m) :=
  ⟨{ base with pKy := True, pJx := True }, by simp [Jx, Ky, Me, base]⟩

theorem RESULTSRULE_can : ∃ m : Model, Op m ∧ Np m → Me m :=
  ⟨base, by simp [Me, Np, Op, base]⟩

theorem RESULTSRULE_cannot : ∃ m : Model, ¬(Op m ∧ Np m → Me m) :=
  ⟨{ base with pOp := True, pNp := True }, by simp [Me, Np, Op, base]⟩

theorem EQUALSAYBAR_can : ∃ m : Model, Oy m → ¬Me m :=
  ⟨base, by simp [Me, Oy, base]⟩

theorem EQUALSAYBAR_cannot : ∃ m : Model, ¬(Oy m → ¬Me m) :=
  ⟨{ base with pOy := True, pMe := True }, by simp [Me, Oy]⟩

theorem DEMOGRAPHICBAR_can : ∃ m : Model, Qo m → ¬Me m :=
  ⟨base, by simp [Me, Qo, base]⟩

theorem DEMOGRAPHICBAR_cannot : ∃ m : Model, ¬(Qo m → ¬Me m) :=
  ⟨{ base with pQo := True, pMe := True }, by simp [Me, Qo]⟩

end Experts

/-! ## Compulsory voting (a duty to vote, policies for the poor, equal say, the harm principle, competence) -/

namespace Voting

structure Model where
  pBe : Prop
  pKy : Prop
  pOy : Prop
  pWl : Prop
  pXy : Prop
  pYj : Prop
  pZh : Prop

/-- it is permissible for the government of a democracy to fine citizens who do not vote in national elections (compulsory voting) (primitive) -/
def Be (m : Model) : Prop := m.pBe

/-- people have a right not to have political power used over them by those who choose incompetently or dishonestly (the competence principle) (primitive) -/
def Ky (m : Model) : Prop := m.pKy

/-- treating citizens as equals needs an equal say for each of them in political choices (primitive) -/
def Oy (m : Model) : Prop := m.pOy

/-- citizens of a democracy have a moral duty to vote in national elections (primitive) -/
def Wl (m : Model) : Prop := m.pWl

/-- citizens who would vote only if they were fined for not voting know less about politics, on average, than citizens who vote freely (primitive) -/
def Xy (m : Model) : Prop := m.pXy

/-- compulsory voting makes governments choose policies that serve poor citizens better, because poor citizens then vote as much as rich citizens (primitive) -/
def Yj (m : Model) : Prop := m.pYj

/-- the government may limit the liberty of adults only to prevent harm to others (harm principle) (primitive) -/
def Zh (m : Model) : Prop := m.pZh

def base : Model := { pBe := False, pKy := False, pOy := False, pWl := False, pXy := False, pYj := False, pZh := False }

theorem ENFORCEDUTY_can : ∃ m : Model, Wl m → Be m :=
  ⟨base, by simp [Be, Wl, base]⟩

theorem ENFORCEDUTY_cannot : ∃ m : Model, ¬(Wl m → Be m) :=
  ⟨{ base with pWl := True }, by simp [Be, Wl, base]⟩

theorem EQUALTURNOUT_can : ∃ m : Model, Oy m ∧ Yj m → Be m :=
  ⟨base, by simp [Be, Oy, Yj, base]⟩

theorem EQUALTURNOUT_cannot : ∃ m : Model, ¬(Oy m ∧ Yj m → Be m) :=
  ⟨{ base with pOy := True, pYj := True }, by simp [Be, Oy, Yj, base]⟩

theorem NOHARMVOTE_can : ∃ m : Model, Zh m → ¬Be m :=
  ⟨base, by simp [Be, Zh, base]⟩

theorem NOHARMVOTE_cannot : ∃ m : Model, ¬(Zh m → ¬Be m) :=
  ⟨{ base with pZh := True, pBe := True }, by simp [Be, Zh]⟩

theorem COMPETENCEBAR_can : ∃ m : Model, Ky m ∧ Xy m → ¬Be m :=
  ⟨base, by simp [Be, Ky, Xy, base]⟩

theorem COMPETENCEBAR_cannot : ∃ m : Model, ¬(Ky m ∧ Xy m → ¬Be m) :=
  ⟨{ base with pKy := True, pXy := True, pBe := True }, by simp [Be, Ky, Xy]⟩

end Voting

/-! ## Nationalism and globalism (self-rule, solidarity, great dangers, citizens first, attachments, equal worth) -/

namespace Nations

structure Model where
  pCm : Prop
  pEaa : Prop
  pJe : Prop
  pZm : Prop
  pZq : Prop
  pZu : Prop
  pZy : Prop

/-- some of a person's attachments, e.g. to family, community or nation, partly make up who the person is (constitutive attachments) (primitive) -/
def Cm (m : Model) : Prop := m.pCm

/-- a people has a right to govern itself (primitive) -/
def Eaa (m : Model) : Prop := m.pEaa

/-- a country ought to give more weight to the interests of its own citizens than to the interests of foreigners (primitive) -/
def Je (m : Model) : Prop := m.pJe

/-- each country ought to keep the final say over its own laws, and not be bound by laws made by a supranational body (national sovereignty) (primitive) -/
def Zm (m : Model) : Prop := m.pZm

/-- people are willing to pay taxes to help those in need, and to trust one another, mainly when they share a national identity (primitive) -/
def Zq (m : Model) : Prop := m.pZq

/-- some great dangers, such as climate change, pandemics and nuclear war, can be overcome only if countries are bound by laws made by a supranational body (primitive) -/
def Zu (m : Model) : Prop := m.pZu

/-- every person has equal moral worth, whatever country they belong to (moral cosmopolitanism) (primitive) -/
def Zy (m : Model) : Prop := m.pZy

def base : Model := { pCm := False, pEaa := False, pJe := False, pZm := False, pZq := False, pZu := False, pZy := False }

theorem SELFRULE_can : ∃ m : Model, Eaa m → Zm m :=
  ⟨base, by simp [Eaa, Zm, base]⟩

theorem SELFRULE_cannot : ∃ m : Model, ¬(Eaa m → Zm m) :=
  ⟨{ base with pEaa := True }, by simp [Eaa, Zm, base]⟩

theorem SOLIDARITYRULE_can : ∃ m : Model, Zq m → Zm m :=
  ⟨base, by simp [Zm, Zq, base]⟩

theorem SOLIDARITYRULE_cannot : ∃ m : Model, ¬(Zq m → Zm m) :=
  ⟨{ base with pZq := True }, by simp [Zm, Zq, base]⟩

theorem GLOBALRULE_can : ∃ m : Model, Zu m → ¬Zm m :=
  ⟨base, by simp [Zm, Zu, base]⟩

theorem GLOBALRULE_cannot : ∃ m : Model, ¬(Zu m → ¬Zm m) :=
  ⟨{ base with pZu := True, pZm := True }, by simp [Zm, Zu]⟩

theorem ATTACHMENTDUTY_can : ∃ m : Model, Cm m → Je m :=
  ⟨base, by simp [Cm, Je, base]⟩

theorem ATTACHMENTDUTY_cannot : ∃ m : Model, ¬(Cm m → Je m) :=
  ⟨{ base with pCm := True }, by simp [Cm, Je, base]⟩

theorem EQUALWORTHBAR_can : ∃ m : Model, Zy m → ¬Je m :=
  ⟨base, by simp [Je, Zy, base]⟩

theorem EQUALWORTHBAR_cannot : ∃ m : Model, ¬(Zy m → ¬Je m) :=
  ⟨{ base with pZy := True, pJe := True }, by simp [Je, Zy]⟩

end Nations
