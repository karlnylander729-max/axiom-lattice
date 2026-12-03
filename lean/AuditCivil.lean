/-!
# Premise audit: civil disobedience, political violence, term and age limits, reparations

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Disobey`: civil disobedience (a duty to obey, unjust laws, results, respect for the law, open lawbreaking).
- `Violence`: political violence and protest (self-defence, equal say, backlash, concessions, damage to what others own).
- `Limits`: term and age limits for leaders (entrenchment, decline with age, competence, experience, the voters' judgment).
- `Repair`: reparations (lasting harm, a government's old debts, inherited guilt, wealth from injustice, help by need).

Every atom here is normative or empirical and stays primitive, so each
if-claim is independent: `ID_can` and `ID_cannot` give two concrete models.

Check: `lake build AuditCivil`.
-/

/-! ## Civil disobedience (a duty to obey, unjust laws, results, respect for the law, open lawbreaking) -/

namespace Disobey

structure Model where
  pAh : Prop
  pFf : Prop
  pIf : Prop
  pJm : Prop
  pNo : Prop
  pOh : Prop
  pQw : Prop

/-- some governments have legitimate authority (a duty to obey them) (primitive) -/
def Ah (m : Model) : Prop := m.pAh

/-- citizens of a democracy have a moral duty to obey every one of its laws, even an unjust law (primitive) -/
def Ff (m : Model) : Prop := m.pFf

/-- a seriously unjust law gives no one a moral duty to obey it (primitive) -/
def If (m : Model) : Prop := m.pIf

/-- breaking laws in public protest has helped to end some serious injustices sooner than lawful means alone would have, as with racial segregation in the United States (primitive) -/
def Jm (m : Model) : Prop := m.pJm

/-- when some citizens break laws in protest because they judge them unjust, others come to break laws they merely dislike, and respect for the law declines (primitive) -/
def No (m : Model) : Prop := m.pNo

/-- it is sometimes morally permissible for citizens of a democracy to break a law in secret or while evading punishment, to resist a serious injustice (primitive) -/
def Oh (m : Model) : Prop := m.pOh

/-- it is sometimes morally permissible for citizens of a democracy to break a law in protest against a serious injustice (primitive) -/
def Qw (m : Model) : Prop := m.pQw

def base : Model := { pAh := False, pFf := False, pIf := False, pJm := False, pNo := False, pOh := False, pQw := False }

theorem DUTYTOOBEY_can : ∃ m : Model, Ff m ∧ ¬If m :=
  ⟨{ base with pFf := True }, by simp [Ff, If, base]⟩

theorem DUTYTOOBEY_cannot : ∃ m : Model, ¬(Ff m ∧ ¬If m) :=
  ⟨base, by simp [Ff, If, base]⟩

theorem OBEYBAR_can : ∃ m : Model, Ff m → ¬Qw m :=
  ⟨base, by simp [Ff, Qw, base]⟩

theorem OBEYBAR_cannot : ∃ m : Model, ¬(Ff m → ¬Qw m) :=
  ⟨{ base with pFf := True, pQw := True }, by simp [Ff, Qw]⟩

theorem OBEYAUTHORITY_can : ∃ m : Model, Ff m → Ah m :=
  ⟨base, by simp [Ah, Ff, base]⟩

theorem OBEYAUTHORITY_cannot : ∃ m : Model, ¬(Ff m → Ah m) :=
  ⟨{ base with pFf := True }, by simp [Ah, Ff, base]⟩

theorem UNJUSTBREAK_can : ∃ m : Model, If m → Qw m :=
  ⟨base, by simp [If, Qw, base]⟩

theorem UNJUSTBREAK_cannot : ∃ m : Model, ¬(If m → Qw m) :=
  ⟨{ base with pIf := True }, by simp [If, Qw, base]⟩

theorem WORKSPERMIT_can : ∃ m : Model, Jm m → Qw m :=
  ⟨base, by simp [Jm, Qw, base]⟩

theorem WORKSPERMIT_cannot : ∃ m : Model, ¬(Jm m → Qw m) :=
  ⟨{ base with pJm := True }, by simp [Jm, Qw, base]⟩

theorem LAWLESSBAR_can : ∃ m : Model, No m → ¬Qw m :=
  ⟨base, by simp [No, Qw, base]⟩

theorem LAWLESSBAR_cannot : ∃ m : Model, ¬(No m → ¬Qw m) :=
  ⟨{ base with pNo := True, pQw := True }, by simp [No, Qw]⟩

theorem UNJUSTCOVERT_can : ∃ m : Model, If m → Oh m :=
  ⟨base, by simp [If, Oh, base]⟩

theorem UNJUSTCOVERT_cannot : ∃ m : Model, ¬(If m → Oh m) :=
  ⟨{ base with pIf := True }, by simp [If, Oh, base]⟩

end Disobey

/-! ## Political violence and protest (self-defence, equal say, backlash, concessions, damage to what others own) -/

namespace Violence

structure Model where
  pKi : Prop
  pOr : Prop
  pOy : Prop
  pQl : Prop
  pQz : Prop
  pUm : Prop

/-- a person may kill an attacker when that is the only way to save an innocent life, their own or another's (primitive) -/
def Ki (m : Model) : Prop := m.pKi

/-- it is sometimes morally permissible for protesters in a democracy to use violence against people in protest against a serious injustice (primitive) -/
def Or (m : Model) : Prop := m.pOr

/-- treating citizens as equals needs an equal say for each of them in political choices (primitive) -/
def Oy (m : Model) : Prop := m.pOy

/-- it is sometimes morally permissible for protesters in a democracy to damage or destroy things that others own, such as shop windows, cars or machines, in protest against a serious injustice, when no person is hurt or put in danger (primitive) -/
def Ql (m : Model) : Prop := m.pQl

/-- in a democracy, protests in which protesters hurt people or damage what others own turn public opinion against the protesters' cause, and so set the cause back more than they help it (primitive) -/
def Qz (m : Model) : Prop := m.pQz

/-- in a democracy, protests in which protesters hurt people or damage what others own have sometimes won changes in policy that peaceful protest alone had not won (primitive) -/
def Um (m : Model) : Prop := m.pUm

def base : Model := { pKi := False, pOr := False, pOy := False, pQl := False, pQz := False, pUm := False }

theorem PROPERTYVIOLENCE_can : ∃ m : Model, ¬Or m → ¬Ql m :=
  ⟨base, by simp [Or, Ql, base]⟩

theorem PROPERTYVIOLENCE_cannot : ∃ m : Model, ¬(¬Or m → ¬Ql m) :=
  ⟨{ base with pQl := True }, by simp [Or, Ql, base]⟩

theorem DEFENCEPROTEST_can : ∃ m : Model, Ki m → Or m :=
  ⟨base, by simp [Ki, Or, base]⟩

theorem DEFENCEPROTEST_cannot : ∃ m : Model, ¬(Ki m → Or m) :=
  ⟨{ base with pKi := True }, by simp [Ki, Or, base]⟩

theorem EQUALNOVIOLENCE_can : ∃ m : Model, Oy m → ¬Or m :=
  ⟨base, by simp [Or, Oy, base]⟩

theorem EQUALNOVIOLENCE_cannot : ∃ m : Model, ¬(Oy m → ¬Or m) :=
  ⟨{ base with pOr := True, pOy := True }, by simp [Or, Oy]⟩

theorem BACKLASHBAR_can : ∃ m : Model, Qz m → ¬Or m ∧ ¬Ql m :=
  ⟨base, by simp [Or, Ql, Qz, base]⟩

theorem BACKLASHBAR_cannot : ∃ m : Model, ¬(Qz m → ¬Or m ∧ ¬Ql m) :=
  ⟨{ base with pQl := True, pQz := True }, by simp [Or, Ql, Qz, base]⟩

theorem WINSPERMIT_can : ∃ m : Model, Um m → Ql m :=
  ⟨base, by simp [Ql, Um, base]⟩

theorem WINSPERMIT_cannot : ∃ m : Model, ¬(Um m → Ql m) :=
  ⟨{ base with pUm := True }, by simp [Ql, Um, base]⟩

end Violence

/-! ## Term and age limits for leaders (entrenchment, decline with age, competence, experience, the voters' judgment) -/

namespace Limits

structure Model where
  pBaa : Prop
  pBab : Prop
  pKy : Prop
  pVu : Prop
  pVy : Prop
  pXz : Prop
  pYx : Prop

/-- term limits make government worse, because they force leaders out when they have the most experience, and leaders in their last term of office have less reason to serve voters well (primitive) -/
def Baa (m : Model) : Prop := m.pBaa

/-- in a democracy, only the voters ought to judge whether a candidate is fit to lead the government (primitive) -/
def Bab (m : Model) : Prop := m.pBab

/-- people have a right not to have political power used over them by those who choose incompetently or dishonestly (the competence principle) (primitive) -/
def Ky (m : Model) : Prop := m.pKy

/-- the law of a democracy ought to limit the number of terms of office that one person may serve as president or prime minister (primitive) -/
def Vu (m : Model) : Prop := m.pVu

/-- the law of a democracy ought to bar people over a fixed age, such as seventy-five, from becoming or staying president or prime minister (primitive) -/
def Vy (m : Model) : Prop := m.pVy

/-- presidents and prime ministers who face no limit on their number of terms of office tend to use the power of their office to stay in it, by weakening the elections, courts and press that could remove them (primitive) -/
def Xz (m : Model) : Prop := m.pXz

/-- most people over seventy-five think and remember less well than they did when younger, enough to make them lead a government less well (primitive) -/
def Yx (m : Model) : Prop := m.pYx

def base : Model := { pBaa := False, pBab := False, pKy := False, pVu := False, pVy := False, pXz := False, pYx := False }

theorem ENTRENCHLIMIT_can : ∃ m : Model, Xz m → Vu m :=
  ⟨base, by simp [Vu, Xz, base]⟩

theorem ENTRENCHLIMIT_cannot : ∃ m : Model, ¬(Xz m → Vu m) :=
  ⟨{ base with pXz := True }, by simp [Vu, Xz, base]⟩

theorem DECLINELIMIT_can : ∃ m : Model, Ky m ∧ Yx m → Vy m :=
  ⟨base, by simp [Ky, Vy, Yx, base]⟩

theorem DECLINELIMIT_cannot : ∃ m : Model, ¬(Ky m ∧ Yx m → Vy m) :=
  ⟨{ base with pKy := True, pYx := True }, by simp [Ky, Vy, Yx, base]⟩

theorem EXPERIENCEBAR_can : ∃ m : Model, Baa m → ¬Vu m :=
  ⟨base, by simp [Baa, Vu, base]⟩

theorem EXPERIENCEBAR_cannot : ∃ m : Model, ¬(Baa m → ¬Vu m) :=
  ⟨{ base with pBaa := True, pVu := True }, by simp [Baa, Vu]⟩

theorem VOTERSTERMBAR_can : ∃ m : Model, Bab m → ¬Vu m :=
  ⟨base, by simp [Bab, Vu, base]⟩

theorem VOTERSTERMBAR_cannot : ∃ m : Model, ¬(Bab m → ¬Vu m) :=
  ⟨{ base with pBab := True, pVu := True }, by simp [Bab, Vu]⟩

theorem VOTERSAGEBAR_can : ∃ m : Model, Bab m → ¬Vy m :=
  ⟨base, by simp [Bab, Vy, base]⟩

theorem VOTERSAGEBAR_cannot : ∃ m : Model, ¬(Bab m → ¬Vy m) :=
  ⟨{ base with pBab := True, pVy := True }, by simp [Bab, Vy]⟩

end Limits

/-! ## Reparations (lasting harm, a government's old debts, inherited guilt, wealth from injustice, help by need) -/

namespace Repair

structure Model where
  pBac : Prop
  pBad : Prop
  pBae : Prop
  pBaf : Prop
  pBag : Prop
  pVw : Prop

/-- the governments of countries that carried out slavery or colonial rule owe reparations for it today, to the descendants of those who were enslaved or ruled, or to their countries (primitive) -/
def Bac (m : Model) : Prop := m.pBac

/-- a country's government owes repair for grave wrongs that the country did, even after all who did them or suffered them have died (primitive) -/
def Bad (m : Model) : Prop := m.pBad

/-- no person owes repair for a wrong that was done before they were born (primitive) -/
def Bae (m : Model) : Prop := m.pBae

/-- much of the wealth of some rich countries today comes from slavery or colonial rule (primitive) -/
def Baf (m : Model) : Prop := m.pBaf

/-- help given to people by their present need, whatever their ancestry, would do as much as reparations to repair any lasting harm of slavery and colonial rule (primitive) -/
def Bag (m : Model) : Prop := m.pBag

/-- some racial groups still suffer from the effects of past racial injustice (primitive) -/
def Vw (m : Model) : Prop := m.pVw

def base : Model := { pBac := False, pBad := False, pBae := False, pBaf := False, pBag := False, pVw := False }

theorem LASTINGREPAIR_can : ∃ m : Model, Vw m → Bac m :=
  ⟨base, by simp [Bac, Vw, base]⟩

theorem LASTINGREPAIR_cannot : ∃ m : Model, ¬(Vw m → Bac m) :=
  ⟨{ base with pVw := True }, by simp [Bac, Vw, base]⟩

theorem STATEDEBTREPAIR_can : ∃ m : Model, Bad m → Bac m :=
  ⟨base, by simp [Bac, Bad, base]⟩

theorem STATEDEBTREPAIR_cannot : ∃ m : Model, ¬(Bad m → Bac m) :=
  ⟨{ base with pBad := True }, by simp [Bac, Bad, base]⟩

theorem TAXPAYERSBAR_can : ∃ m : Model, Bae m → ¬Bac m :=
  ⟨base, by simp [Bac, Bae, base]⟩

theorem TAXPAYERSBAR_cannot : ∃ m : Model, ¬(Bae m → ¬Bac m) :=
  ⟨{ base with pBac := True, pBae := True }, by simp [Bac, Bae]⟩

theorem ENRICHEDREPAY_can : ∃ m : Model, Baf m → Bac m :=
  ⟨base, by simp [Bac, Baf, base]⟩

theorem ENRICHEDREPAY_cannot : ∃ m : Model, ¬(Baf m → Bac m) :=
  ⟨{ base with pBaf := True }, by simp [Bac, Baf, base]⟩

theorem NEEDBAR_can : ∃ m : Model, Bag m → ¬Bac m :=
  ⟨base, by simp [Bac, Bag, base]⟩

theorem NEEDBAR_cannot : ∃ m : Model, ¬(Bag m → ¬Bac m) :=
  ⟨{ base with pBac := True, pBag := True }, by simp [Bac, Bag]⟩

end Repair
