/-!
# Premise audit: economics debates

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Wage`: minimum wage (a living wage, decent pay, poverty, lost jobs, self-ownership).
- `Fortune`: wealth tax (political power, a growing part of wealth, money that flees, taxing taxed money again, self-ownership).
- `Income`: universal basic income (real freedom, machines, people who stop working, reciprocity, cost).
- `Trade`: free trade and protection (jobs lost to imports, citizens first, young industries, gains from trade, a right to buy).

Every atom here is normative or empirical and stays primitive, so each bridge
is independent: `ID_can` and `ID_cannot` give two concrete models.

Check: `lake build AuditEcon`.
-/

/-! ## Minimum wage -/

namespace Wage

structure Model where
  pJo : Prop
  pLl : Prop
  pMf : Prop
  pOw : Prop
  pYy : Prop

/-- a minimum wage set at a living wage would cost many low-paid workers their jobs or working hours (primitive) -/
def Jo (m : Model) : Prop := m.pJo

/-- a minimum wage set at a living wage would lift many low-paid working families out of poverty (primitive) -/
def Ll (m : Model) : Prop := m.pLl

/-- the government ought to set the minimum wage at a living wage (primitive) -/
def Mf (m : Model) : Prop := m.pMf

/-- each person completely owns their own body, talents and labour (self-ownership) (primitive) -/
def Ow (m : Model) : Prop := m.pOw

/-- anyone who works forty hours a week ought to have enough money to meet the basic costs of living (primitive) -/
def Yy (m : Model) : Prop := m.pYy

def base : Model := { pJo := False, pLl := False, pMf := False, pOw := False, pYy := False }

theorem DECENTPAYLAW_can : ∃ m : Model, Yy m ∧ Ll m → Mf m :=
  ⟨base, by simp [Ll, Mf, Yy, base]⟩

theorem DECENTPAYLAW_cannot : ∃ m : Model, ¬(Yy m ∧ Ll m → Mf m) :=
  ⟨{ base with pYy := True, pLl := True }, by simp [Ll, Mf, Yy, base]⟩

theorem JOBLOSSBAR_can : ∃ m : Model, Jo m → ¬Mf m :=
  ⟨base, by simp [Jo, Mf, base]⟩

theorem JOBLOSSBAR_cannot : ∃ m : Model, ¬(Jo m → ¬Mf m) :=
  ⟨{ base with pJo := True, pMf := True }, by simp [Jo, Mf]⟩

theorem OWNWAGE_can : ∃ m : Model, Ow m → ¬Mf m :=
  ⟨base, by simp [Mf, Ow, base]⟩

theorem OWNWAGE_cannot : ∃ m : Model, ¬(Ow m → ¬Mf m) :=
  ⟨{ base with pOw := True, pMf := True }, by simp [Mf, Ow]⟩

end Wage

/-! ## Wealth tax -/

namespace Fortune

structure Model where
  pOw : Prop
  pWu : Prop
  pXf : Prop
  pXv : Prop
  pZn : Prop
  pZr : Prop
  pZv : Prop

/-- each person completely owns their own body, talents and labour (self-ownership) (primitive) -/
def Ow (m : Model) : Prop := m.pOw

/-- the government ought to tax the wealth of the very rich every year, not only their income (wealth tax) (primitive) -/
def Wu (m : Model) : Prop := m.pWu

/-- most of the wealth of the very rich comes from income that has already been taxed (primitive) -/
def Xf (m : Model) : Prop := m.pXf

/-- great wealth gives the very rich far more power over politics than other citizens have (primitive) -/
def Xv (m : Model) : Prop := m.pXv

/-- money that has already been taxed as income ought not be taxed again just because its owner keeps it (primitive) -/
def Zn (m : Model) : Prop := m.pZn

/-- a wealth tax would raise little money, because the very rich would move their wealth or themselves abroad, or hide what they own (primitive) -/
def Zr (m : Model) : Prop := m.pZr

/-- without a wealth tax, the part of all wealth that the very rich own keeps growing (primitive) -/
def Zv (m : Model) : Prop := m.pZv

def base : Model := { pOw := False, pWu := False, pXf := False, pXv := False, pZn := False, pZr := False, pZv := False }

theorem POWERTAX_can : ∃ m : Model, Xv m → Wu m :=
  ⟨base, by simp [Wu, Xv, base]⟩

theorem POWERTAX_cannot : ∃ m : Model, ¬(Xv m → Wu m) :=
  ⟨{ base with pXv := True }, by simp [Wu, Xv, base]⟩

theorem GROWINGTAX_can : ∃ m : Model, Zv m → Wu m :=
  ⟨base, by simp [Wu, Zv, base]⟩

theorem GROWINGTAX_cannot : ∃ m : Model, ¬(Zv m → Wu m) :=
  ⟨{ base with pZv := True }, by simp [Wu, Zv, base]⟩

theorem FLIGHTBAR_can : ∃ m : Model, Zr m → ¬Wu m :=
  ⟨base, by simp [Wu, Zr, base]⟩

theorem FLIGHTBAR_cannot : ∃ m : Model, ¬(Zr m → ¬Wu m) :=
  ⟨{ base with pZr := True, pWu := True }, by simp [Wu, Zr]⟩

theorem DOUBLETAXBAR_can : ∃ m : Model, Zn m ∧ Xf m → ¬Wu m :=
  ⟨base, by simp [Wu, Xf, Zn, base]⟩

theorem DOUBLETAXBAR_cannot : ∃ m : Model, ¬(Zn m ∧ Xf m → ¬Wu m) :=
  ⟨{ base with pZn := True, pXf := True, pWu := True }, by simp [Wu, Xf, Zn]⟩

theorem OWNWEALTH_can : ∃ m : Model, Ow m → ¬Wu m :=
  ⟨base, by simp [Ow, Wu, base]⟩

theorem OWNWEALTH_cannot : ∃ m : Model, ¬(Ow m → ¬Wu m) :=
  ⟨{ base with pOw := True, pWu := True }, by simp [Ow, Wu]⟩

end Fortune

/-! ## Universal basic income -/

namespace Income

structure Model where
  pAl : Prop
  pEb : Prop
  pJt : Prop
  pKz : Prop
  pUo : Prop
  pYr : Prop

/-- within a few decades, machines will do so much of the work now done by people that many people will be unable to earn a living from work (primitive) -/
def Al (m : Model) : Prop := m.pAl

/-- people who are able to work and who live on what others produce ought to contribute something in return (primitive) -/
def Eb (m : Model) : Prop := m.pEb

/-- a universal basic income enough to meet basic needs would lead many people to stop working or to work much less (primitive) -/
def Jt (m : Model) : Prop := m.pJt

/-- a universal basic income enough to meet basic needs would cost more than a country could raise in taxes without great harm to its economy (primitive) -/
def Kz (m : Model) : Prop := m.pKz

/-- the government ought to pay every adult a universal basic income enough to meet basic needs (primitive) -/
def Uo (m : Model) : Prop := m.pUo

/-- everyone ought to have enough money to live on without having to accept whatever work is offered (primitive) -/
def Yr (m : Model) : Prop := m.pYr

def base : Model := { pAl := False, pEb := False, pJt := False, pKz := False, pUo := False, pYr := False }

theorem FREEDOMINCOME_can : ∃ m : Model, Yr m → Uo m :=
  ⟨base, by simp [Uo, Yr, base]⟩

theorem FREEDOMINCOME_cannot : ∃ m : Model, ¬(Yr m → Uo m) :=
  ⟨{ base with pYr := True }, by simp [Uo, Yr, base]⟩

theorem AUTOMATIONINCOME_can : ∃ m : Model, Al m → Uo m :=
  ⟨base, by simp [Al, Uo, base]⟩

theorem AUTOMATIONINCOME_cannot : ∃ m : Model, ¬(Al m → Uo m) :=
  ⟨{ base with pAl := True }, by simp [Al, Uo, base]⟩

theorem STOPWORKBAR_can : ∃ m : Model, Jt m → ¬Uo m :=
  ⟨base, by simp [Jt, Uo, base]⟩

theorem STOPWORKBAR_cannot : ∃ m : Model, ¬(Jt m → ¬Uo m) :=
  ⟨{ base with pJt := True, pUo := True }, by simp [Jt, Uo]⟩

theorem RECIPROCITYBAR_can : ∃ m : Model, Eb m → ¬Uo m :=
  ⟨base, by simp [Eb, Uo, base]⟩

theorem RECIPROCITYBAR_cannot : ∃ m : Model, ¬(Eb m → ¬Uo m) :=
  ⟨{ base with pEb := True, pUo := True }, by simp [Eb, Uo]⟩

theorem COSTBAR_can : ∃ m : Model, Kz m → ¬Uo m :=
  ⟨base, by simp [Kz, Uo, base]⟩

theorem COSTBAR_cannot : ∃ m : Model, ¬(Kz m → ¬Uo m) :=
  ⟨{ base with pKz := True, pUo := True }, by simp [Kz, Uo]⟩

end Income

/-! ## Free trade and protection -/

namespace Trade

structure Model where
  pEn : Prop
  pJe : Prop
  pJy : Prop
  pOz : Prop
  pZj : Prop
  pZz : Prop

/-- some new industries can grow strong enough to compete with foreign rivals only if they are protected from foreign competition for a time (primitive) -/
def En (m : Model) : Prop := m.pEn

/-- a country ought to give more weight to the interests of its own citizens than to the interests of foreigners (primitive) -/
def Je (m : Model) : Prop := m.pJe

/-- imports from countries where wages are low cost many workers their jobs, and many of those workers never find work as good again (primitive) -/
def Jy (m : Model) : Prop := m.pJy

/-- free trade makes each country that takes part in it richer as a whole, even though some of its people lose (primitive) -/
def Oz (m : Model) : Prop := m.pOz

/-- people have a right to buy goods from whoever they choose, wherever the seller lives (primitive) -/
def Zj (m : Model) : Prop := m.pZj

/-- a country ought to give some of its industries protection from foreign competition (primitive) -/
def Zz (m : Model) : Prop := m.pZz

def base : Model := { pEn := False, pJe := False, pJy := False, pOz := False, pZj := False, pZz := False }

theorem JOBSBRIDGE_can : ∃ m : Model, Je m ∧ Jy m → Zz m :=
  ⟨base, by simp [Je, Jy, Zz, base]⟩

theorem JOBSBRIDGE_cannot : ∃ m : Model, ¬(Je m ∧ Jy m → Zz m) :=
  ⟨{ base with pJe := True, pJy := True }, by simp [Je, Jy, Zz, base]⟩

theorem INFANTBRIDGE_can : ∃ m : Model, En m → Zz m :=
  ⟨base, by simp [En, Zz, base]⟩

theorem INFANTBRIDGE_cannot : ∃ m : Model, ¬(En m → Zz m) :=
  ⟨{ base with pEn := True }, by simp [En, Zz, base]⟩

theorem GAINSBRIDGE_can : ∃ m : Model, Oz m → ¬Zz m :=
  ⟨base, by simp [Oz, Zz, base]⟩

theorem GAINSBRIDGE_cannot : ∃ m : Model, ¬(Oz m → ¬Zz m) :=
  ⟨{ base with pOz := True, pZz := True }, by simp [Oz, Zz]⟩

theorem EXCHANGEBRIDGE_can : ∃ m : Model, Zj m → ¬Zz m :=
  ⟨base, by simp [Zj, Zz, base]⟩

theorem EXCHANGEBRIDGE_cannot : ∃ m : Model, ¬(Zj m → ¬Zz m) :=
  ⟨{ base with pZj := True, pZz := True }, by simp [Zj, Zz]⟩

end Trade
