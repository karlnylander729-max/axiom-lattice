/-!
# Premise audit: policy debates with disputed facts

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Health`: universal healthcare: a right to healthcare, fair equality of
  opportunity, self-ownership, cost and waiting.
- `Climate`: climate policy: time discounting, the harm of slow cuts, richer
  people later, ability to pay, polluter pays.
- `Surveil`: surveillance and privacy: a right to privacy, attacks prevented,
  «nothing to hide», misuse.
- `Policing`: policing and prisons: retribution, consequences, rehabilitation,
  moving money from the police.

Every atom here is normative or empirical, so each stays primitive (one
`Prop` field). The facts are their own atoms: the definitions never tie a
fact to a value, so each if-claim gets two models, one where it holds and
one where it fails (kind "independent").
-/

namespace Health

structure Model where
  ld : Prop   -- the government has a duty to pay, from taxes, for at least a decent minimum of healthcare for everyone
  ly : Prop   -- everyone has a right to at least a decent minimum of healthcare
  oe : Prop   -- justice needs fair equality of opportunity
  ow : Prop   -- self-ownership (owned by AuditSocial)
  yz : Prop   -- government-paid systems give as good health at a lower cost
  wx : Prop   -- government-paid systems make patients wait longer, with less access to new drugs

def Ld (m : Model) : Prop := m.ld
def Ly (m : Model) : Prop := m.ly
def Oe (m : Model) : Prop := m.oe
def Ow (m : Model) : Prop := m.ow
def Yz (m : Model) : Prop := m.yz
def Wx (m : Model) : Prop := m.wx

/-- Nothing holds. -/
def base : Model := { ld := False, ly := False, oe := False, ow := False, yz := False, wx := False }

theorem RIGHTTAXES_can : ∃ m : Model, Ly m → Ld m := ⟨base, fun h => False.elim h⟩
theorem RIGHTTAXES_cannot : ∃ m : Model, ¬(Ly m → Ld m) :=
  ⟨{ base with ly := True }, fun h => h trivial⟩

theorem OPPORTUNITYCARE_can : ∃ m : Model, Oe m → Ly m := ⟨base, fun h => False.elim h⟩
theorem OPPORTUNITYCARE_cannot : ∃ m : Model, ¬(Oe m → Ly m) :=
  ⟨{ base with oe := True }, fun h => h trivial⟩

theorem TAXCARE_can : ∃ m : Model, Ow m → ¬Ld m := ⟨base, fun h => False.elim h⟩
theorem TAXCARE_cannot : ∃ m : Model, ¬(Ow m → ¬Ld m) :=
  ⟨{ base with ow := True, ld := True }, fun h => h trivial trivial⟩

theorem CHEAPERDUTY_can : ∃ m : Model, Yz m → Ld m := ⟨base, fun h => False.elim h⟩
theorem CHEAPERDUTY_cannot : ∃ m : Model, ¬(Yz m → Ld m) :=
  ⟨{ base with yz := True }, fun h => h trivial⟩

theorem WAITSDUTY_can : ∃ m : Model, Wx m → ¬Ld m := ⟨base, fun h => False.elim h⟩
theorem WAITSDUTY_cannot : ∃ m : Model, ¬(Wx m → ¬Ld m) :=
  ⟨{ base with wx := True, ld := True }, fun h => h trivial trivial⟩

end Health

namespace Climate

structure Model where
  zk : Prop   -- a duty to cut emissions to near zero by about 2050, even at a large cost now
  yl : Prop   -- later well-being counts as much as well-being now
  zo : Prop   -- slow cuts would harm later people far more than quick cuts cost now
  yd : Prop   -- people in 2100 will be much richer than people now
  zw : Prop   -- ability to pay
  yt : Prop   -- rich countries have a duty to pay most of the cost
  zs : Prop   -- polluter pays
  ei : Prop   -- the countries now rich caused most past emissions

def Zk (m : Model) : Prop := m.zk
def Yl (m : Model) : Prop := m.yl
def Zo (m : Model) : Prop := m.zo
def Yd (m : Model) : Prop := m.yd
def Zw (m : Model) : Prop := m.zw
def Yt (m : Model) : Prop := m.yt
def Zs (m : Model) : Prop := m.zs
def Ei (m : Model) : Prop := m.ei

/-- Nothing holds. -/
def base : Model :=
  { zk := False, yl := False, zo := False, yd := False, zw := False, yt := False, zs := False,
    ei := False }

theorem FUTUREDUTY_can : ∃ m : Model, Yl m ∧ Zo m → Zk m := ⟨base, fun h => False.elim h.1⟩
theorem FUTUREDUTY_cannot : ∃ m : Model, ¬(Yl m ∧ Zo m → Zk m) :=
  ⟨{ base with yl := True, zo := True }, fun h => h ⟨trivial, trivial⟩⟩

theorem RICHERPAY_can : ∃ m : Model, Zw m ∧ Yd m → ¬Zk m := ⟨base, fun h => False.elim h.1⟩
theorem RICHERPAY_cannot : ∃ m : Model, ¬(Zw m ∧ Yd m → ¬Zk m) :=
  ⟨{ base with zw := True, yd := True, zk := True }, fun h => h ⟨trivial, trivial⟩ trivial⟩

theorem POLLUTERRICH_can : ∃ m : Model, Zs m ∧ Ei m → Yt m := ⟨base, fun h => False.elim h.1⟩
theorem POLLUTERRICH_cannot : ∃ m : Model, ¬(Zs m ∧ Ei m → Yt m) :=
  ⟨{ base with zs := True, ei := True }, fun h => h ⟨trivial, trivial⟩⟩

theorem ABILITYRICH_can : ∃ m : Model, Zw m → Yt m := ⟨base, fun h => False.elim h⟩
theorem ABILITYRICH_cannot : ∃ m : Model, ¬(Zw m → Yt m) :=
  ⟨{ base with zw := True }, fun h => h trivial⟩

end Climate

namespace Surveil

structure Model where
  jj : Prop   -- collecting everyone's records without suspicion is permissible
  jz : Prop   -- a right to privacy
  jp : Prop   -- collecting everyone's records prevents many attacks
  ju : Prop   -- one who does nothing wrong loses nothing of value by being recorded
  xq : Prop   -- such records will in time be misused

def Jj (m : Model) : Prop := m.jj
def Jz (m : Model) : Prop := m.jz
def Jp (m : Model) : Prop := m.jp
def Ju (m : Model) : Prop := m.ju
def Xq (m : Model) : Prop := m.xq

/-- Nothing holds. -/
def base : Model := { jj := False, jz := False, jp := False, ju := False, xq := False }

theorem PRIVACYBARS_can : ∃ m : Model, Jz m → ¬Jj m := ⟨base, fun h => False.elim h⟩
theorem PRIVACYBARS_cannot : ∃ m : Model, ¬(Jz m → ¬Jj m) :=
  ⟨{ base with jz := True, jj := True }, fun h => h trivial trivial⟩

theorem PREVENTPERMITS_can : ∃ m : Model, Jp m → Jj m := ⟨base, fun h => False.elim h⟩
theorem PREVENTPERMITS_cannot : ∃ m : Model, ¬(Jp m → Jj m) :=
  ⟨{ base with jp := True }, fun h => h trivial⟩

theorem HIDENORIGHT_can : ∃ m : Model, Ju m → ¬Jz m := ⟨base, fun h => False.elim h⟩
theorem HIDENORIGHT_cannot : ∃ m : Model, ¬(Ju m → ¬Jz m) :=
  ⟨{ base with ju := True, jz := True }, fun h => h trivial trivial⟩

theorem MISUSEWRONG_can : ∃ m : Model, Xq m → ¬Jj m := ⟨base, fun h => False.elim h⟩
theorem MISUSEWRONG_cannot : ∃ m : Model, ¬(Xq m → ¬Jj m) :=
  ⟨{ base with xq := True, jj := True }, fun h => h trivial trivial⟩

end Surveil

namespace Policing

structure Model where
  qt : Prop   -- the main aim of prison ought to be to rehabilitate offenders
  rt : Prop   -- punishment is justified by retribution (owned by AuditEthics)
  cs : Prop   -- punishment is justified by its consequences (owned by AuditEthics)
  vc : Prop   -- punitive prisons prevent at least as much crime as rehabilitative ones
  af : Prop   -- governments ought to move much police money to social services
  eu : Prop   -- social services prevent more violent crime than the same money to police
  my : Prop   -- more police lead to less violent crime

def Qt (m : Model) : Prop := m.qt
def Rt (m : Model) : Prop := m.rt
def Cs (m : Model) : Prop := m.cs
def Vc (m : Model) : Prop := m.vc
def At (m : Model) : Prop := m.af
def Eu (m : Model) : Prop := m.eu
def My (m : Model) : Prop := m.my

/-- Nothing holds. -/
def base : Model :=
  { qt := False, rt := False, cs := False, vc := False, af := False, eu := False, my := False }

theorem RETRIBUTIONAIM_can : ∃ m : Model, Rt m → ¬Qt m := ⟨base, fun h => False.elim h⟩
theorem RETRIBUTIONAIM_cannot : ∃ m : Model, ¬(Rt m → ¬Qt m) :=
  ⟨{ base with rt := True, qt := True }, fun h => h trivial trivial⟩

theorem DETERAIM_can : ∃ m : Model, Cs m ∧ Vc m → ¬Qt m := ⟨base, fun h => False.elim h.1⟩
theorem DETERAIM_cannot : ∃ m : Model, ¬(Cs m ∧ Vc m → ¬Qt m) :=
  ⟨{ base with cs := True, vc := True, qt := True }, fun h => h ⟨trivial, trivial⟩ trivial⟩

theorem SERVICESMOVE_can : ∃ m : Model, Eu m → At m := ⟨base, fun h => False.elim h⟩
theorem SERVICESMOVE_cannot : ∃ m : Model, ¬(Eu m → At m) :=
  ⟨{ base with eu := True }, fun h => h trivial⟩

theorem POLICEKEEP_can : ∃ m : Model, My m → ¬At m := ⟨base, fun h => False.elim h⟩
theorem POLICEKEEP_cannot : ∃ m : Model, ¬(My m → ¬At m) :=
  ⟨{ base with my := True, af := True }, fun h => h trivial trivial⟩

end Policing
