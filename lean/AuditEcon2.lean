/-!
# Premise audit: economics debates, batch 2A

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Inherit`: inheritance tax (fair equality of opportunity, wealth down the generations, free transfer, saving, taxing taxed wealth again).
- `Billion`: billionaires and desert (market desert, how great fortunes are made, luck, effort).
- `Rent`: rent control and housing (a right to a secure home, tenants who remain, less housing for rent, free transfer, building more).
- `Automate`: automation and jobs (machines that take over work, a chance to earn by work, what displaced workers are owed, gains, no right to a job).

Every atom here is normative or empirical and stays primitive, so each bridge
is independent: `ID_can` and `ID_cannot` give two concrete models.

Check: `lake build AuditEcon2`.
-/

/-! ## Inheritance tax -/

namespace Inherit

structure Model where
  pLi : Prop
  pOe : Prop
  pXs : Prop
  pXx : Prop
  pYi : Prop
  pZt : Prop
  pZx : Prop

/-- people may freely transfer what they justly possess (primitive) -/
def Li (m : Model) : Prop := m.pLi

/-- justice needs people with the same talents and effort to have the same chances in life (fair equality of opportunity) (primitive) -/
def Oe (m : Model) : Prop := m.pOe

/-- wealth that was taxed as income ought not be taxed again when its owner dies and leaves it to others (primitive) -/
def Xs (m : Model) : Prop := m.pXs

/-- most of the wealth passed on in large inheritances was already taxed as income (primitive) -/
def Xx (m : Model) : Prop := m.pXx

/-- large inheritances make the differences in wealth between families larger in each new generation (primitive) -/
def Yi (m : Model) : Prop := m.pYi

/-- the government ought to tax large inheritances at a high rate (primitive) -/
def Zt (m : Model) : Prop := m.pZt

/-- a high tax on large inheritances would lead the rich to save and invest much less, and so make the whole economy grow more slowly (primitive) -/
def Zx (m : Model) : Prop := m.pZx

def base : Model := { pLi := False, pOe := False, pXs := False, pXx := False, pYi := False, pZt := False, pZx := False }

theorem OPPORTUNITYTAX_can : ∃ m : Model, Oe m ∧ Yi m → Zt m :=
  ⟨base, by simp [Oe, Yi, Zt, base]⟩

theorem OPPORTUNITYTAX_cannot : ∃ m : Model, ¬(Oe m ∧ Yi m → Zt m) :=
  ⟨{ base with pOe := True, pYi := True }, by simp [Oe, Yi, Zt, base]⟩

theorem BEQUESTFREE_can : ∃ m : Model, Li m → ¬Zt m :=
  ⟨base, by simp [Li, Zt, base]⟩

theorem BEQUESTFREE_cannot : ∃ m : Model, ¬(Li m → ¬Zt m) :=
  ⟨{ base with pLi := True, pZt := True }, by simp [Li, Zt]⟩

theorem SAVINGBAR_can : ∃ m : Model, Zx m → ¬Zt m :=
  ⟨base, by simp [Zt, Zx, base]⟩

theorem SAVINGBAR_cannot : ∃ m : Model, ¬(Zx m → ¬Zt m) :=
  ⟨{ base with pZt := True, pZx := True }, by simp [Zt, Zx]⟩

theorem DEATHTAXBAR_can : ∃ m : Model, Xs m ∧ Xx m → ¬Zt m :=
  ⟨base, by simp [Xs, Xx, Zt, base]⟩

theorem DEATHTAXBAR_cannot : ∃ m : Model, ¬(Xs m ∧ Xx m → ¬Zt m) :=
  ⟨{ base with pXs := True, pXx := True, pZt := True }, by simp [Xs, Xx, Zt]⟩

end Inherit

/-! ## Billionaires and desert -/

namespace Billion

structure Model where
  pAz : Prop
  pDd : Prop
  pEj : Prop
  pLe : Prop
  pLz : Prop
  pZl : Prop

/-- some people deserve to own a billion dollars or more (primitive) -/
def Az (m : Model) : Prop := m.pAz

/-- people deserve their market income (primitive) -/
def Dd (m : Model) : Prop := m.pDd

/-- people deserve reward only for their effort and for the risks and costs they take on, not for the value that their work happens to produce (primitive) -/
def Ej (m : Model) : Prop := m.pEj

/-- most of the difference between the wealth of a billionaire and the wealth of others who worked as hard and as well comes from luck (primitive) -/
def Le (m : Model) : Prop := m.pLe

/-- no one deserves what comes to them by luck (primitive) -/
def Lz (m : Model) : Prop := m.pLz

/-- most of those who own a billion dollars or more gained it by building firms that sell goods or services people choose to buy, not by inheritance, monopoly power or favours from government (primitive) -/
def Zl (m : Model) : Prop := m.pZl

def base : Model := { pAz := False, pDd := False, pEj := False, pLe := False, pLz := False, pZl := False }

theorem EARNEDFORTUNE_can : ∃ m : Model, Dd m ∧ Zl m → Az m :=
  ⟨base, by simp [Az, Dd, Zl, base]⟩

theorem EARNEDFORTUNE_cannot : ∃ m : Model, ¬(Dd m ∧ Zl m → Az m) :=
  ⟨{ base with pDd := True, pZl := True }, by simp [Az, Dd, Zl, base]⟩

theorem LUCKBAR_can : ∃ m : Model, Le m ∧ Lz m → ¬Az m :=
  ⟨base, by simp [Az, Le, Lz, base]⟩

theorem LUCKBAR_cannot : ∃ m : Model, ¬(Le m ∧ Lz m → ¬Az m) :=
  ⟨{ base with pAz := True, pLe := True, pLz := True }, by simp [Az, Le, Lz]⟩

theorem EFFORTBAR_can : ∃ m : Model, Ej m → ¬Az m :=
  ⟨base, by simp [Az, Ej, base]⟩

theorem EFFORTBAR_cannot : ∃ m : Model, ¬(Ej m → ¬Az m) :=
  ⟨{ base with pAz := True, pEj := True }, by simp [Az, Ej]⟩

end Billion

/-! ## Rent control and housing -/

namespace Rent

structure Model where
  pLi : Prop
  pQn : Prop
  pQu : Prop
  pYo : Prop
  pYv : Prop
  pZp : Prop

/-- people may freely transfer what they justly possess (primitive) -/
def Li (m : Model) : Prop := m.pLi

/-- the government ought to limit by law how much landlords may raise rents (rent control) (primitive) -/
def Qn (m : Model) : Prop := m.pQn

/-- rents are high in many cities mainly because rules on the use of land stop enough homes from being built (primitive) -/
def Qu (m : Model) : Prop := m.pQu

/-- everyone has a right to a secure home at a rent they can afford (primitive) -/
def Yo (m : Model) : Prop := m.pYo

/-- rent control lets many tenants remain in homes that rising rents would otherwise force them to leave (primitive) -/
def Yv (m : Model) : Prop := m.pYv

/-- rent control leads landlords to offer less housing for rent, which raises the rents that other tenants pay (primitive) -/
def Zp (m : Model) : Prop := m.pZp

def base : Model := { pLi := False, pQn := False, pQu := False, pYo := False, pYv := False, pZp := False }

theorem SECUREHOME_can : ∃ m : Model, Yo m ∧ Yv m → Qn m :=
  ⟨base, by simp [Qn, Yo, Yv, base]⟩

theorem SECUREHOME_cannot : ∃ m : Model, ¬(Yo m ∧ Yv m → Qn m) :=
  ⟨{ base with pYo := True, pYv := True }, by simp [Qn, Yo, Yv, base]⟩

theorem HOUSINGBAR_can : ∃ m : Model, Zp m → ¬Qn m :=
  ⟨base, by simp [Qn, Zp, base]⟩

theorem HOUSINGBAR_cannot : ∃ m : Model, ¬(Zp m → ¬Qn m) :=
  ⟨{ base with pQn := True, pZp := True }, by simp [Qn, Zp]⟩

theorem LETTINGFREE_can : ∃ m : Model, Li m → ¬Qn m :=
  ⟨base, by simp [Li, Qn, base]⟩

theorem LETTINGFREE_cannot : ∃ m : Model, ¬(Li m → ¬Qn m) :=
  ⟨{ base with pLi := True, pQn := True }, by simp [Li, Qn]⟩

theorem BUILDINSTEAD_can : ∃ m : Model, Qu m → ¬Qn m :=
  ⟨base, by simp [Qn, Qu, base]⟩

theorem BUILDINSTEAD_cannot : ∃ m : Model, ¬(Qu m → ¬Qn m) :=
  ⟨{ base with pQn := True, pQu := True }, by simp [Qn, Qu]⟩

end Rent

/-! ## Automation and jobs -/

namespace Automate

structure Model where
  pAl : Prop
  pJl : Prop
  pJq : Prop
  pJv : Prop
  pKn : Prop
  pWj : Prop
  pWy : Prop

/-- within a few decades, machines will do so much of the work now done by people that many people will be unable to earn a living from work (primitive) -/
def Al (m : Model) : Prop := m.pAl

/-- workers who lose their jobs to machines earn much less for many years after, and the help they get makes up little of what they lose (primitive) -/
def Jl (m : Model) : Prop := m.pJl

/-- the government ought to slow the use of machines that replace workers, e.g. by a tax on such machines (primitive) -/
def Jq (m : Model) : Prop := m.pJq

/-- workers who lose their jobs to machines are owed enough help to keep them from being made worse off by the change (primitive) -/
def Jv (m : Model) : Prop := m.pJv

/-- no one has a moral right to keep a job when someone finds a way to get the work done at a lower cost (primitive) -/
def Kn (m : Model) : Prop := m.pKn

/-- everyone who is able to work ought to have a real chance to earn a living by work (primitive) -/
def Wj (m : Model) : Prop := m.pWj

/-- machines that replace workers make the country that uses them richer as a whole, even though some of its people lose (primitive) -/
def Wy (m : Model) : Prop := m.pWy

def base : Model := { pAl := False, pJl := False, pJq := False, pJv := False, pKn := False, pWj := False, pWy := False }

theorem WORKSLOW_can : ∃ m : Model, Wj m ∧ Al m → Jq m :=
  ⟨base, by simp [Al, Jq, Wj, base]⟩

theorem WORKSLOW_cannot : ∃ m : Model, ¬(Wj m ∧ Al m → Jq m) :=
  ⟨{ base with pAl := True, pWj := True }, by simp [Al, Jq, Wj, base]⟩

theorem OWEDSLOW_can : ∃ m : Model, Jv m ∧ Jl m → Jq m :=
  ⟨base, by simp [Jl, Jq, Jv, base]⟩

theorem OWEDSLOW_cannot : ∃ m : Model, ¬(Jv m ∧ Jl m → Jq m) :=
  ⟨{ base with pJl := True, pJv := True }, by simp [Jl, Jq, Jv, base]⟩

theorem GAINSNOSLOW_can : ∃ m : Model, Wy m → ¬Jq m :=
  ⟨base, by simp [Jq, Wy, base]⟩

theorem GAINSNOSLOW_cannot : ∃ m : Model, ¬(Wy m → ¬Jq m) :=
  ⟨{ base with pJq := True, pWy := True }, by simp [Jq, Wy]⟩

theorem JOBRIGHTBAR_can : ∃ m : Model, Kn m → ¬Jq m :=
  ⟨base, by simp [Jq, Kn, base]⟩

theorem JOBRIGHTBAR_cannot : ∃ m : Model, ¬(Kn m → ¬Jq m) :=
  ⟨{ base with pJq := True, pKn := True }, by simp [Jq, Kn]⟩

end Automate
