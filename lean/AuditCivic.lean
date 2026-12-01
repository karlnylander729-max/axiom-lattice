/-!
# Premise audit: everyday debates in applied ethics and politics

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `War`: pacifism, national self-defence, last resort, rescue abroad,
  the killing of civilians.
- `Giving`: the drowning child, distance, demandingness, charity or justice,
  effective giving.
- `Guns`: self-defence, a right to the means of it, public safety, the
  state's monopoly on force, licensing, tyranny.
- `Affirm`: colour-blind rules, merit, repair of past wrongs, equal
  opportunity, diversity.

Every atom here is normative or empirical, so each stays primitive (one
`Prop` field). Each bridge gets two models: one where it holds and one
where it fails, so the definitions leave it open (kind "independent").
-/

namespace War

structure Model where
  wp : Prop   -- war is sometimes permissible
  ki : Prop   -- a person may kill an attacker to save an innocent life
  wv : Prop   -- every war kills some civilians
  ls : Prop   -- sometimes no peaceful means of ending a conflict remains
  vh : Prop   -- war to stop a mass killing abroad is sometimes permissible
  xb : Prop   -- deliberately killing civilians to win a war is sometimes permissible
  dx : Prop   -- the means principle (owned by AuditEthics)

def Wp (m : Model) : Prop := m.wp
def Ki (m : Model) : Prop := m.ki
def Wv (m : Model) : Prop := m.wv
def Ls (m : Model) : Prop := m.ls
def Vh (m : Model) : Prop := m.vh
def Xb (m : Model) : Prop := m.xb
def Dx (m : Model) : Prop := m.dx

/-- Nothing holds. -/
def base : Model :=
  { wp := False, ki := False, wv := False, ls := False, vh := False, xb := False, dx := False }

theorem DOMESTICANALOGY_can : ∃ m : Model, Ki m → Wp m := ⟨base, fun h => False.elim h⟩
theorem DOMESTICANALOGY_cannot : ∃ m : Model, ¬(Ki m → Wp m) :=
  ⟨{ base with ki := True }, fun h => h trivial⟩

theorem NOCOLLATERAL_can : ∃ m : Model, Wv m → ¬Wp m := ⟨base, fun h => False.elim h⟩
theorem NOCOLLATERAL_cannot : ∃ m : Model, ¬(Wv m → ¬Wp m) :=
  ⟨{ base with wv := True, wp := True }, fun h => h trivial trivial⟩

theorem LASTRESORT_can : ∃ m : Model, Wp m → Ls m := ⟨base, fun h => False.elim h⟩
theorem LASTRESORT_cannot : ∃ m : Model, ¬(Wp m → Ls m) :=
  ⟨{ base with wp := True }, fun h => h trivial⟩

theorem RESCUEWAR_can : ∃ m : Model, Wp m → Vh m := ⟨base, fun h => False.elim h⟩
theorem RESCUEWAR_cannot : ∃ m : Model, ¬(Wp m → Vh m) :=
  ⟨{ base with wp := True }, fun h => h trivial⟩

theorem LESSEREVIL_can : ∃ m : Model, Wp m → Xb m := ⟨base, fun h => False.elim h⟩
theorem LESSEREVIL_cannot : ∃ m : Model, ¬(Wp m → Xb m) :=
  ⟨{ base with wp := True }, fun h => h trivial⟩

theorem WARMEANS_can : ∃ m : Model, Wp m ∧ Wv m ∧ ¬Xb m → Dx m :=
  ⟨base, fun h => False.elim h.1⟩
theorem WARMEANS_cannot : ∃ m : Model, ¬(Wp m ∧ Wv m ∧ ¬Xb m → Dx m) :=
  ⟨{ base with wp := True, wv := True }, fun h => h ⟨trivial, trivial, id⟩⟩

end War

namespace Giving

structure Model where
  qk : Prop   -- one ought to save the drowning child at the cost of one's clothes
  yw : Prop   -- giving to the most effective aid charities saves lives at a low cost
  yn : Prop   -- distance makes no moral difference
  yg : Prop   -- well-off people have a duty to give to save distant lives
  dm : Prop   -- morality needs us to give away most of what we have (owned by AuditEthics)
  yh : Prop   -- well-off people share in causing global poverty
  ym : Prop   -- people who give ought to give where it does the most good

def Qk (m : Model) : Prop := m.qk
def Yw (m : Model) : Prop := m.yw
def Yn (m : Model) : Prop := m.yn
def Yg (m : Model) : Prop := m.yg
def Dm (m : Model) : Prop := m.dm
def Yh (m : Model) : Prop := m.yh
def Ym (m : Model) : Prop := m.ym

/-- Nothing holds. -/
def base : Model := { qk := False, yw := False, yn := False, yg := False, dm := False, yh := False, ym := False }

theorem NODISTANCE_can : ∃ m : Model, Qk m ∧ Yw m ∧ Yn m → Yg m := ⟨base, fun h => False.elim h.1⟩
theorem NODISTANCE_cannot : ∃ m : Model, ¬(Qk m ∧ Yw m ∧ Yn m → Yg m) :=
  ⟨{ base with qk := True, yw := True, yn := True }, fun h => h ⟨trivial, trivial, trivial⟩⟩

theorem ITERATE_can : ∃ m : Model, Yg m → Dm m := ⟨base, fun h => False.elim h⟩
theorem ITERATE_cannot : ∃ m : Model, ¬(Yg m → Dm m) :=
  ⟨{ base with yg := True }, fun h => h trivial⟩

theorem RECTIFY_can : ∃ m : Model, Yh m → Yg m := ⟨base, fun h => False.elim h⟩
theorem RECTIFY_cannot : ∃ m : Model, ¬(Yh m → Yg m) :=
  ⟨{ base with yh := True }, fun h => h trivial⟩

theorem EFFECTIVE_can : ∃ m : Model, Yg m → Ym m := ⟨base, fun h => False.elim h⟩
theorem EFFECTIVE_cannot : ∃ m : Model, ¬(Yg m → Ym m) :=
  ⟨{ base with yg := True }, fun h => h trivial⟩

end Giving

namespace Guns

structure Model where
  ki : Prop   -- a person may kill an attacker to save an innocent life (owned by War)
  ur : Prop   -- law-abiding adults have a right to own a gun
  uh : Prop   -- armed citizens help protect a people against tyranny
  uy : Prop   -- more guns lead to more deaths from guns
  ui : Prop   -- the state may ban most private ownership of guns
  uf : Prop   -- the state may make a person get a licence first

def Ki (m : Model) : Prop := m.ki
def Ur (m : Model) : Prop := m.ur
def Uh (m : Model) : Prop := m.uh
def Uy (m : Model) : Prop := m.uy
def Ui (m : Model) : Prop := m.ui
def Uf (m : Model) : Prop := m.uf

/-- Nothing holds. -/
def base : Model := { ki := False, ur := False, uh := False, uy := False, ui := False, uf := False }

theorem MEANSRIGHT_can : ∃ m : Model, Ki m → Ur m := ⟨base, fun h => False.elim h⟩
theorem MEANSRIGHT_cannot : ∃ m : Model, ¬(Ki m → Ur m) :=
  ⟨{ base with ki := True }, fun h => h trivial⟩

theorem TYRANNYRIGHT_can : ∃ m : Model, Uh m → Ur m := ⟨base, fun h => False.elim h⟩
theorem TYRANNYRIGHT_cannot : ∃ m : Model, ¬(Uh m → Ur m) :=
  ⟨{ base with uh := True }, fun h => h trivial⟩

theorem SAFETYBAN_can : ∃ m : Model, Uy m → Ui m := ⟨base, fun h => False.elim h⟩
theorem SAFETYBAN_cannot : ∃ m : Model, ¬(Uy m → Ui m) :=
  ⟨{ base with uy := True }, fun h => h trivial⟩

theorem RIGHTBARSBAN_can : ∃ m : Model, Ur m → ¬Ui m := ⟨base, fun h => False.elim h⟩
theorem RIGHTBARSBAN_cannot : ∃ m : Model, ¬(Ur m → ¬Ui m) :=
  ⟨{ base with ur := True, ui := True }, fun h => h trivial trivial⟩

theorem NOLICENCE_can : ∃ m : Model, Ur m → ¬Uf m := ⟨base, fun h => False.elim h⟩
theorem NOLICENCE_cannot : ∃ m : Model, ¬(Ur m → ¬Uf m) :=
  ⟨{ base with ur := True, uf := True }, fun h => h trivial trivial⟩

end Guns

namespace Affirm

structure Model where
  va : Prop   -- giving some weight to race in admissions or hiring is sometimes permissible
  vq : Prop   -- the best-qualified applicants deserve the places
  vw : Prop   -- some racial groups still suffer from past racial injustice
  vk : Prop   -- equal opportunity needs real chances for every group
  vb : Prop   -- giving weight to race helps the applicants it favours
  vm : Prop   -- racial diversity benefits everyone in it
  dt : Prop   -- people deserve their innate talents (owned by AuditSocial)
  kr : Prop   -- we ought to use racial categories in some form (owned by AuditSocial)

def Va (m : Model) : Prop := m.va
def Vq (m : Model) : Prop := m.vq
def Vw (m : Model) : Prop := m.vw
def Vk (m : Model) : Prop := m.vk
def Vb (m : Model) : Prop := m.vb
def Vm (m : Model) : Prop := m.vm
def Dt (m : Model) : Prop := m.dt
def Kr (m : Model) : Prop := m.kr

/-- Nothing holds. -/
def base : Model :=
  { va := False, vq := False, vw := False, vk := False, vb := False, vm := False, dt := False,
    kr := False }

theorem MERITBAR_can : ∃ m : Model, Vq m → ¬Va m := ⟨base, fun h => False.elim h⟩
theorem MERITBAR_cannot : ∃ m : Model, ¬(Vq m → ¬Va m) :=
  ⟨{ base with vq := True, va := True }, fun h => h trivial trivial⟩

theorem QUALBASES_can : ∃ m : Model, Vq m → Dt m := ⟨base, fun h => False.elim h⟩
theorem QUALBASES_cannot : ∃ m : Model, ¬(Vq m → Dt m) :=
  ⟨{ base with vq := True }, fun h => h trivial⟩

theorem COMPENSATE_can : ∃ m : Model, Vw m → Va m := ⟨base, fun h => False.elim h⟩
theorem COMPENSATE_cannot : ∃ m : Model, ¬(Vw m → Va m) :=
  ⟨{ base with vw := True }, fun h => h trivial⟩

theorem LEVELFIELD_can : ∃ m : Model, Vk m ∧ Vw m ∧ Vb m → Va m := ⟨base, fun h => False.elim h.1⟩
theorem LEVELFIELD_cannot : ∃ m : Model, ¬(Vk m ∧ Vw m ∧ Vb m → Va m) :=
  ⟨{ base with vk := True, vw := True, vb := True }, fun h => h ⟨trivial, trivial, trivial⟩⟩

theorem DIVERSEPERMIT_can : ∃ m : Model, Vm m → Va m := ⟨base, fun h => False.elim h⟩
theorem DIVERSEPERMIT_cannot : ∃ m : Model, ¬(Vm m → Va m) :=
  ⟨{ base with vm := True }, fun h => h trivial⟩

theorem RACECATEGORIES_can : ∃ m : Model, Va m → Kr m := ⟨base, fun h => False.elim h⟩
theorem RACECATEGORIES_cannot : ∃ m : Model, ¬(Va m → Kr m) :=
  ⟨{ base with va := True }, fun h => h trivial⟩

end Affirm
