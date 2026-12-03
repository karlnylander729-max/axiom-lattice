import Metaphysics
import Theology
import Logic
import Reasons

/-!
# Premise audit: ethics

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise ids.

Normative atoms ("permissible", "wrong", "ought", "deserves", "has value")
stay primitive unless the dictionary text gives them parts. Most premises
come out independent: `ID_can` and `ID_cannot` give two concrete models.

Decomposed atoms:
- `EthCore`: act consequentialism (`Ac`), the trolley cases (`Fb`, `Sw`,
  `Lp`) and the doctrine of double effect (`Dx`) over acts, outcomes,
  alternatives and a primitive "permissible".
- `EthMeta`: "moral judgments necessarily motivate" (`M`) over Davidson's
  judgment/desire frame (`Reasons.Akrasia`).
- `EthAction`: acting for a reason (`Ra`) and reasons causing acts (`Rc`).
- `EthOught`: guidance (`Gi`) and self-disabling (`Si`) over the deontic
  frame of `Logic.Dilemma`.
- `EthNewcomb`: causal dominance (`Do`) and "why ain'cha rich" (`Wr`) over
  the Newcomb payoffs of `Reasons.Newcomb`; both premises there are proven.

Delegated atoms: `Ab` (Mereology), `Dc`, `Y` (Theism), `Jw` (Akrasia),
`Kv` (Instrumentalism), `Oi` (Dilemma), `Oj`, `Rj` (Newcomb).

Check: `lake build AuditEthics`.
-/

/-! ## Shared concrete models of imported frames -/

namespace EthAux

/-- A one-world, one-being theism model: the being exists (and is God,
and commands exactly what is obligatory) iff `g`. -/
def theism (g : Prop) : Theism.Model where
  C := { W := Unit, actual := (), better := fun _ _ => False,
         evil := fun _ => False, feasible := fun _ => True }
  Ev := Empty
  occurs := fun e _ => nomatch e
  natural := fun _ => False
  evil_iff := fun _ => ⟨fun h => h.elim, fun ⟨e, _⟩ => nomatch e⟩
  Being := Unit
  exists_ := fun _ _ => g
  omnipotent := fun _ _ => True
  omniscient := fun _ _ => True
  good := fun _ _ => True
  R := fun _ _ => True
  refl := fun _ => trivial
  symm := fun _ _ _ => trivial
  trans := fun _ _ _ _ _ => trivial
  Act := Unit
  obligatory := fun _ _ => True
  commands := fun _ _ _ => True

/-- A mereology model in which we are human animals. -/
def humanAnimal : Mereology.Model where
  Thing := Nat
  part := fun _ _ => True
  we := 0
  human := fun _ => True
  animal := fun _ => True
  cell := fun _ => True
  material := fun _ => True
  thinks := fun _ => False
  statue := fun _ => False
  lump := fun _ => False
  animal_material := fun _ _ => trivial
  animal_cells := fun _ _ => ⟨0, 1, trivial, trivial, by decide, trivial, trivial⟩
  lump_bits := fun _ h => h.elim

/-- An instrumentalism model where every agent has a reason to be moral iff `k`. -/
def instr (k : Prop) : Instrumentalism.Model where
  Agent := Unit
  Desire := Unit
  Act := Unit
  Reason := Unit
  hasReason := fun _ _ => k
  act := fun _ => ()
  desires := fun _ _ => True
  serves := fun _ _ => True
  moral := ()

end EthAux


/-! ## Normative theories, punishment, trolleys, virtue, enhancement, practical reason -/

namespace EthCore

/-- Acts in the trolley cases, with outcomes, alternatives and a primitive
"permissible". Which outcome is better is left open (no axiology is fixed). -/
structure Acts where
  Act : Type
  Outcome : Type
  Harm : Type
  outcome : Act → Outcome
  better : Outcome → Outcome → Prop   -- `better o o'`: o is better than o'
  alt : Act → Act → Prop              -- `alt a b`: b is an alternative to a in the same choice
  perm : Act → Prop                   -- the act is permissible (primitive)
  push : Act                          -- footbridge: push the one
  turn : Act                          -- switch case: turn the trolley onto the one
  loop : Act                          -- loop case: turn the trolley onto the one
  harm : Act → Harm                   -- the harm the act causes
  asMeans : Act → Prop                -- the act harms someone as a means
  asSide : Act → Prop                 -- the act harms someone as a foreseen side effect

/-- No act is permissible; nothing is compared. -/
def gBase : Acts where
  Act := Bool
  Outcome := Bool
  Harm := Unit
  outcome := id
  better := fun _ _ => False
  alt := fun _ _ => False
  perm := fun _ => False
  push := true
  turn := false
  loop := false
  harm := fun _ => ()
  asMeans := fun _ => False
  asSide := fun _ => False

/-- Every act is permissible. -/
def gAll : Acts where
  Act := Bool
  Outcome := Bool
  Harm := Unit
  outcome := id
  better := fun _ _ => False
  alt := fun _ _ => False
  perm := fun _ => True
  push := true
  turn := false
  loop := false
  harm := fun _ => ()
  asMeans := fun _ => False
  asSide := fun _ => False

/-- Turning beats pushing: pushing has a better alternative, so only turning
is permissible (act consequentialism holds, pushing is wrong). -/
def gCons : Acts where
  Act := Bool
  Outcome := Bool
  Harm := Unit
  outcome := id
  better := fun o o' => o = false ∧ o' = true
  alt := fun a b => a = true ∧ b = false
  perm := fun a => a = false
  push := true
  turn := false
  loop := false
  harm := fun _ => ()
  asMeans := fun _ => False
  asSide := fun _ => False

/-- As `gCons`, and pushing harms as a means while turning causes the same
harm as a side effect. -/
def gDde : Acts where
  Act := Bool
  Outcome := Bool
  Harm := Unit
  outcome := id
  better := fun o o' => o = false ∧ o' = true
  alt := fun a b => a = true ∧ b = false
  perm := fun a => a = false
  push := true
  turn := false
  loop := false
  harm := fun _ => ()
  asMeans := fun a => a = true
  asSide := fun a => a = false


structure Model where
  x : Acts
  ins : Instrumentalism.Model
  pAg : Prop
  pBd : Prop
  pBn : Prop
  pCd : Prop
  pCp : Prop
  pCq : Prop
  pCs : Prop
  pDa : Prop
  pDe : Prop
  pDk : Prop
  pDm : Prop
  pDn : Prop
  pDz : Prop
  pEg : Prop
  pEr : Prop
  pGe : Prop
  pGf : Prop
  pGn : Prop
  pGt : Prop
  pHz : Prop
  pIp : Prop
  pIt : Prop
  pKu : Prop
  pLn : Prop
  pLt : Prop
  pMu : Prop
  pMz : Prop
  pOf : Prop
  pPc : Prop
  pPi : Prop
  pPn : Prop
  pPv : Prop
  pQp : Prop
  pR : Prop
  pRf : Prop
  pRi : Prop
  pRt : Prop
  pS : Prop
  pSf : Prop
  pSv : Prop
  pTe : Prop
  pTf : Prop
  pVf : Prop
  pVr : Prop
  pWc : Prop
  pWi : Prop
  pWk : Prop

/-- act consequentialism is true: an act is permissible iff no alternative
has a better outcome. -/
def Ac (m : Model) : Prop :=
  ∀ a, m.x.perm a ↔ ∀ b, m.x.alt a b → ¬ m.x.better (m.x.outcome b) (m.x.outcome a)

/-- pushing one person to save five (footbridge) is permissible -/
def Fb (m : Model) : Prop := m.x.perm m.x.push

/-- turning the trolley in the switch case is permissible -/
def Sw (m : Model) : Prop := m.x.perm m.x.turn

/-- turning the trolley in the loop case is permissible -/
def Lp (m : Model) : Prop := m.x.perm m.x.loop

/-- the duty not to kill someone outweighs the duty to save others from death, even five
others (a strong form of the doctrine of doing and allowing) (primitive) -/
def Da (m : Model) : Prop := m.pDa

/-- the means principle (the core of the doctrine of double effect): harming as a
means can be wrong when causing the same harm as a foreseen side effect is permissible. -/
def Dx (m : Model) : Prop :=
  ∃ a b, m.x.harm a = m.x.harm b ∧ m.x.asMeans a ∧ m.x.asSide b ∧ ¬ m.x.perm a ∧ m.x.perm b

/-- everyone has a reason to be moral, no matter what they desire (delegated) -/
def Kv (m : Model) : Prop := Instrumentalism.Kv m.ins

/-- a true theory of right acts can guide the choices of agents who are not virtuous (primitive) -/
def Ag (m : Model) : Prop := m.pAg

/-- the driver who kills is more blameworthy than the lucky driver (primitive) -/
def Bd (m : Model) : Prop := m.pBd

/-- parents ought to choose, of the children they could have, the one expected to have the best life (primitive) -/
def Bn (m : Model) : Prop := m.pBn

/-- the two drivers differ in what was under their control (primitive) -/
def Cd (m : Model) : Prop := m.pCd

/-- we are responsible only for what is under our control (primitive) -/
def Cp (m : Model) : Prop := m.pCp

/-- capital punishment is sometimes permissible (primitive) -/
def Cq (m : Model) : Prop := m.pCq

/-- punishment is justified by its consequences (primitive) -/
def Cs (m : Model) : Prop := m.pCs

/-- basic desert exists (primitive) -/
def De (m : Model) : Prop := m.pDe

/-- capital punishment deters murder better than imprisonment for life (primitive) -/
def Dk (m : Model) : Prop := m.pDk

/-- morality needs us to give away most of what we have (primitive) -/
def Dm (m : Model) : Prop := m.pDm

/-- whether an act is right is fixed by moral rules, such as duties and constraints, that do not depend on consequences alone (deontology) (primitive) -/
def Dn (m : Model) : Prop := m.pDn

/-- when parents choose a child's genes, the child cannot question or undo the plans they fixed in its genes as it can question and undo plans made in its upbringing (primitive) -/
def Dz (m : Model) : Prop := m.pDz

/-- genetic enhancement does not differ morally from improving children through education and training (primitive) -/
def Eg (m : Model) : Prop := m.pEg

/-- any system of capital punishment will sometimes execute innocent people (primitive) -/
def Er (m : Model) : Prop := m.pEr

/-- genetic enhancement of humans is permissible (primitive) -/
def Ge (m : Model) : Prop := m.pGe

/-- we ought to accept our children as gifts, and not seek mastery over their traits (primitive) -/
def Gf (m : Model) : Prop := m.pGf

/-- the moral facts follow from true moral principles that a finite mind can learn (primitive) -/
def Gn (m : Model) : Prop := m.pGn

/-- genetic therapy is permissible (primitive) -/
def Gt (m : Model) : Prop := m.pGt

/-- a feature that is a reason in one case can be no reason, or a reason the other way, in another case (holism of reasons) (primitive) -/
def Hz (m : Model) : Prop := m.pHz

/-- some acts are right for an agent who is not virtuous that a virtuous agent would never do, such as trying to overcome one's own vices (primitive) -/
def Ip (m : Model) : Prop := m.pIp

/-- whether an act is permissible can depend on what the agent intends (primitive) -/
def It (m : Model) : Prop := m.pIt

/-- the principles of practical reason get their authority from being constitutive of acting: anyone who acts at all is bound by them (primitive) -/
def Ku (m : Model) : Prop := m.pKu

/-- we can learn moral concepts and apply them to new cases (primitive) -/
def Ln (m : Model) : Prop := m.pLn

/-- people who commit murder deserve to die (primitive) -/
def Mu (m : Model) : Prop := m.pMu

/-- it can be wrong to violate a constraint even to prevent more violations of the same constraint by others (primitive) -/
def Mz (m : Model) : Prop := m.pMz

/-- the concept of ought is the most basic normative concept (primitive) -/
def Of (m : Model) : Prop := m.pOf

/-- completed crimes ought to be punished more than failed attempts (primitive) -/
def Pc (m : Model) : Prop := m.pPc

/-- punishing the innocent is sometimes justified (primitive) -/
def Pi (m : Model) : Prop := m.pPi

/-- by a principle of retribution that does not rest on consequences, only the guilty may be
punished (retribution in distribution) (primitive) -/
def Lt (m : Model) : Prop := m.pLt

/-- punishment is sometimes justified (primitive) -/
def Pn (m : Model) : Prop := m.pPn

/-- an outcome is worse only if it is worse for someone (person-affecting) (primitive) -/
def Pv (m : Model) : Prop := m.pPv

/-- practical reason gives a procedure that any agent, wise or not, can follow (primitive) -/
def Qp (m : Model) : Prop := m.pQp

/-- we are morally responsible (primitive) -/
def R (m : Model) : Prop := m.pR

/-- the concept of a reason is the most basic normative concept (primitive) -/
def Rf (m : Model) : Prop := m.pRf

/-- agent-relative constraints against harming exist (primitive) -/
def Ri (m : Model) : Prop := m.pRi

/-- punishment is justified by retribution (primitive) -/
def Rt (m : Model) : Prop := m.pRt

/-- we have source freedom (our acts issue from us in the way responsibility needs) (primitive) -/
def S (m : Model) : Prop := m.pS

/-- a bystander who would not turn the trolley onto himself, were that an option, may not turn it onto the one (primitive) -/
def Sf (m : Model) : Prop := m.pSf

/-- moral properties supervene on natural properties (primitive) -/
def Sv (m : Model) : Prop := m.pSv

/-- a principled moral distinction separates genetic therapy from genetic enhancement (primitive) -/
def Te (m : Model) : Prop := m.pTe

/-- the concept of fittingness is the most basic normative concept (primitive) -/
def Tf (m : Model) : Prop := m.pTf

/-- the concept of value is the most basic normative concept (primitive) -/
def Vf (m : Model) : Prop := m.pVf

/-- an act is right if and only if a virtuous agent would characteristically do it in the circumstances (virtue ethics) (primitive) -/
def Vr (m : Model) : Prop := m.pVr

/-- choosing to conceive a child who will be worse off instead of one who will be better off is wrong (primitive) -/
def Wc (m : Model) : Prop := m.pWc

/-- practical reason is practical wisdom: the virtuous person's ability to see what a good human life calls for in each situation (primitive) -/
def Wi (m : Model) : Prop := m.pWi

/-- some reasons to admire a thing do not make it admirable (wrong kind of reasons) (primitive) -/
def Wk (m : Model) : Prop := m.pWk

def base : Model := { x := gBase, ins := EthAux.instr False, pAg := False, pBd := False, pBn := False, pCd := False, pCp := False, pCq := False, pCs := False, pDa := False, pDe := False, pDk := False, pDm := False, pDn := False, pDz := False, pEg := False, pEr := False, pGe := False, pGf := False, pGn := False, pGt := False, pHz := False, pIp := False, pIt := False, pKu := False, pLn := False, pLt := False, pMu := False, pMz := False, pOf := False, pPc := False, pPi := False, pPn := False, pPv := False, pQp := False, pR := False, pRf := False, pRi := False, pRt := False, pS := False, pSf := False, pSv := False, pTe := False, pTf := False, pVf := False, pVr := False, pWc := False, pWi := False, pWk := False }

theorem GROUNDS_can : ∃ m : Model, Pn m → Rt m ∨ Cs m :=
  ⟨base, by simp [Cs, Pn, Rt, EthAux.instr, gBase, base]⟩

theorem GROUNDS_cannot : ∃ m : Model, ¬(Pn m → Rt m ∨ Cs m) :=
  ⟨{ base with pPn := True }, by simp [Cs, Pn, Rt, EthAux.instr, gBase, base]⟩

theorem RETDESERT_can : ∃ m : Model, Rt m → De m :=
  ⟨base, by simp [De, Rt, EthAux.instr, gBase, base]⟩

theorem RETDESERT_cannot : ∃ m : Model, ¬(Rt m → De m) :=
  ⟨{ base with pRt := True }, by simp [De, Rt, EthAux.instr, gBase, base]⟩

theorem DESERTREQ_can : ∃ m : Model, De m → R m ∧ S m :=
  ⟨base, by simp [De, R, S, EthAux.instr, gBase, base]⟩

theorem DESERTREQ_cannot : ∃ m : Model, ¬(De m → R m ∧ S m) :=
  ⟨{ base with pDe := True }, by simp [De, R, S, EthAux.instr, gBase, base]⟩

theorem SCAPEGOAT_can : ∃ m : Model, Cs m ∧ ¬Lt m → Pi m :=
  ⟨base, by simp [Cs, Lt, Pi, EthAux.instr, gBase, base]⟩

theorem SCAPEGOAT_cannot : ∃ m : Model, ¬(Cs m ∧ ¬Lt m → Pi m) :=
  ⟨{ base with pCs := True }, by simp [Cs, Lt, Pi, EthAux.instr, gBase, base]⟩

theorem NORETLIMIT_can : ∃ m : Model, Cs m → ¬Lt m :=
  ⟨base, by simp [Cs, Lt, EthAux.instr, gBase, base]⟩

theorem NORETLIMIT_cannot : ∃ m : Model, ¬(Cs m → ¬Lt m) :=
  ⟨{ base with pCs := True, pLt := True }, by simp [Cs, Lt]⟩

theorem NOMEANS_can : ∃ m : Model, Cs m → Rt m :=
  ⟨base, by simp [Cs, Rt, EthAux.instr, gBase, base]⟩

theorem NOMEANS_cannot : ∃ m : Model, ¬(Cs m → Rt m) :=
  ⟨{ base with pCs := True }, by simp [Cs, Rt, EthAux.instr, gBase, base]⟩

theorem CONTROLDESERT_can : ∃ m : Model, Cp m ∧ Rt m → ¬Pc m :=
  ⟨base, by simp [Cp, Pc, Rt, EthAux.instr, gBase, base]⟩

theorem CONTROLDESERT_cannot : ∃ m : Model, ¬(Cp m ∧ Rt m → ¬Pc m) :=
  ⟨{ base with pCp := True, pPc := True, pRt := True }, by simp [Cp, Pc, Rt]⟩

theorem DEMAND_can : ∃ m : Model, Ac m → Dm m :=
  ⟨base, by simp [Ac, Dm, EthAux.instr, gBase, base]⟩

theorem DEMAND_cannot : ∃ m : Model, ¬(Ac m → Dm m) :=
  ⟨{ base with x := gAll }, by simp [Ac, Dm, EthAux.instr, gBase, gAll, base]⟩

theorem FOOTBRIDGE_can : ∃ m : Model, Ac m → Fb m :=
  ⟨base, by simp [Ac, Fb, EthAux.instr, gBase, base]⟩

theorem FOOTBRIDGE_cannot : ∃ m : Model, ¬(Ac m → Fb m) :=
  ⟨{ base with x := gCons }, by simp [Ac, Fb, EthAux.instr, gBase, gCons, base]⟩

theorem CONSTRFB_can : ∃ m : Model, Ri m → ¬Fb m :=
  ⟨base, by simp [Fb, Ri, EthAux.instr, gBase, base]⟩

theorem CONSTRFB_cannot : ∃ m : Model, ¬(Ri m → ¬Fb m) :=
  ⟨{ base with x := gAll, pRi := True }, by simp [Fb, Ri, EthAux.instr, gBase, gAll, base]⟩

theorem CONSTRNOTAC_can : ∃ m : Model, Ri m → ¬Ac m :=
  ⟨base, by simp [Ac, Ri, EthAux.instr, gBase, base]⟩

theorem CONSTRNOTAC_cannot : ∃ m : Model, ¬(Ri m → ¬Ac m) :=
  ⟨{ base with x := gAll, pRi := True }, by simp [Ac, Ri, EthAux.instr, gBase, gAll, base]⟩

theorem PUNCONS_can : ∃ m : Model, Ac m → Cs m :=
  ⟨base, by simp [Ac, Cs, EthAux.instr, gBase, base]⟩

theorem PUNCONS_cannot : ∃ m : Model, ¬(Ac m → Cs m) :=
  ⟨{ base with x := gAll }, by simp [Ac, Cs, EthAux.instr, gBase, gAll, base]⟩

theorem CPBLAME_can : ∃ m : Model, Cp m ∧ Bd m → Cd m :=
  ⟨base, by simp [Bd, Cd, Cp, EthAux.instr, gBase, base]⟩

theorem CPBLAME_cannot : ∃ m : Model, ¬(Cp m ∧ Bd m → Cd m) :=
  ⟨{ base with pBd := True, pCp := True }, by simp [Bd, Cd, Cp, EthAux.instr, gBase, base]⟩

theorem CPSOURCE_can : ∃ m : Model, Cp m ∧ ¬S m → ¬R m :=
  ⟨base, by simp [Cp, R, S, EthAux.instr, gBase, base]⟩

theorem CPSOURCE_cannot : ∃ m : Model, ¬(Cp m ∧ ¬S m → ¬R m) :=
  ⟨{ base with pCp := True, pR := True }, by simp [Cp, R, S, EthAux.instr, gBase, base]⟩

theorem NONIDENTITY_can : ∃ m : Model, Pv m → ¬Wc m :=
  ⟨base, by simp [Pv, Wc, EthAux.instr, gBase, base]⟩

theorem NONIDENTITY_cannot : ∃ m : Model, ¬(Pv m → ¬Wc m) :=
  ⟨{ base with pPv := True, pWc := True }, by simp [Pv, Wc]⟩

theorem IMPERSONAL_can : ∃ m : Model, Ac m → ¬Pv m :=
  ⟨base, by simp [Ac, Pv, EthAux.instr, gBase, base]⟩

theorem IMPERSONAL_cannot : ∃ m : Model, ¬(Ac m → ¬Pv m) :=
  ⟨{ base with x := gAll, pPv := True }, by simp [Ac, Pv, EthAux.instr, gBase, gAll, base]⟩

theorem TROLLEYPROBLEM_can : ∃ m : Model, Sw m ∧ ¬Fb m → Dx m :=
  ⟨base, by simp [Dx, Fb, Sw, EthAux.instr, gBase, base]⟩

theorem TROLLEYPROBLEM_cannot : ∃ m : Model, ¬(Sw m ∧ ¬Fb m → Dx m) :=
  ⟨{ base with x := gCons }, by simp [Dx, Fb, Sw, EthAux.instr, gBase, gCons, base]⟩

theorem LOOPMEANS_can : ∃ m : Model, Dx m → ¬Lp m :=
  ⟨base, by simp [Dx, Lp, EthAux.instr, gBase, base]⟩

theorem LOOPMEANS_cannot : ∃ m : Model, ¬(Dx m → ¬Lp m) :=
  ⟨{ base with x := gDde }, by simp [Dx, Lp, EthAux.instr, gBase, gDde, base]⟩

theorem DDEINTENT_can : ∃ m : Model, Dx m → It m :=
  ⟨base, by simp [Dx, It, EthAux.instr, gBase, base]⟩

theorem DDEINTENT_cannot : ∃ m : Model, ¬(Dx m → It m) :=
  ⟨{ base with x := gDde }, by simp [Dx, It, EthAux.instr, gBase, gDde, base]⟩

theorem DDASWITCH_can : ∃ m : Model, Da m → ¬Sw m :=
  ⟨base, by simp [Da, Sw, EthAux.instr, gBase, base]⟩

theorem DDASWITCH_cannot : ∃ m : Model, ¬(Da m → ¬Sw m) :=
  ⟨{ base with x := gAll, pDa := True }, by simp [Da, Sw, EthAux.instr, gBase, gAll, base]⟩

theorem NOSACRIFICE_can : ∃ m : Model, Sf m → ¬Sw m :=
  ⟨base, by simp [Sf, Sw, EthAux.instr, gBase, base]⟩

theorem NOSACRIFICE_cannot : ∃ m : Model, ¬(Sf m → ¬Sw m) :=
  ⟨{ base with x := gAll, pSf := True }, by simp [Sf, Sw, EthAux.instr, gBase, gAll, base]⟩

theorem DDENOTAC_can : ∃ m : Model, Dx m → ¬Ac m :=
  ⟨base, by simp [Ac, Dx, EthAux.instr, gBase, base]⟩

theorem DDENOTAC_cannot : ∃ m : Model, ¬(Dx m → ¬Ac m) :=
  ⟨{ base with x := gDde }, by simp [Ac, Dx, EthAux.instr, gBase, gDde, base]⟩

theorem VIRTUERIVAL_can : ∃ m : Model, Vr m → ¬Ac m ∧ ¬Dn m :=
  ⟨base, by simp [Ac, Dn, Vr, EthAux.instr, gBase, base]⟩

theorem VIRTUERIVAL_cannot : ∃ m : Model, ¬(Vr m → ¬Ac m ∧ ¬Dn m) :=
  ⟨{ base with pDn := True, pVr := True }, by simp [Ac, Dn, Vr, EthAux.instr, gBase, base]⟩

theorem DEONCONSTR_can : ∃ m : Model, Dn m → Ri m :=
  ⟨base, by simp [Dn, Ri, EthAux.instr, gBase, base]⟩

theorem DEONCONSTR_cannot : ∃ m : Model, ¬(Dn m → Ri m) :=
  ⟨{ base with pDn := True }, by simp [Dn, Ri, EthAux.instr, gBase, base]⟩

theorem NOGUIDE_can : ∃ m : Model, Vr m → ¬Ag m :=
  ⟨base, by simp [Ag, Vr, EthAux.instr, gBase, base]⟩

theorem NOGUIDE_cannot : ∃ m : Model, ¬(Vr m → ¬Ag m) :=
  ⟨{ base with pAg := True, pVr := True }, by simp [Ag, Vr]⟩

theorem VIRTUENOTSELF_can : ∃ m : Model, Vr m → ¬Ip m :=
  ⟨base, by simp [Ip, Vr, EthAux.instr, gBase, base]⟩

theorem VIRTUENOTSELF_cannot : ∃ m : Model, ¬(Vr m → ¬Ip m) :=
  ⟨{ base with pIp := True, pVr := True }, by simp [Ip, Vr]⟩

theorem CONSTRMIN_can : ∃ m : Model, Ri m → Mz m :=
  ⟨base, by simp [Mz, Ri, EthAux.instr, gBase, base]⟩

theorem CONSTRMIN_cannot : ∃ m : Model, ¬(Ri m → Mz m) :=
  ⟨{ base with pRi := True }, by simp [Mz, Ri, EthAux.instr, gBase, base]⟩

theorem NOLINE_can : ∃ m : Model, Gt m ∧ ¬Te m → Ge m :=
  ⟨base, by simp [Ge, Gt, Te, EthAux.instr, gBase, base]⟩

theorem NOLINE_cannot : ∃ m : Model, ¬(Gt m ∧ ¬Te m → Ge m) :=
  ⟨{ base with pGt := True }, by simp [Ge, Gt, Te, EthAux.instr, gBase, base]⟩

theorem BENEFICENCEENH_can : ∃ m : Model, Bn m → Ge m :=
  ⟨base, by simp [Bn, Ge, EthAux.instr, gBase, base]⟩

theorem BENEFICENCEENH_cannot : ∃ m : Model, ¬(Bn m → Ge m) :=
  ⟨{ base with pBn := True }, by simp [Bn, Ge, EthAux.instr, gBase, base]⟩

theorem BENEFICENCEWC_can : ∃ m : Model, Bn m → Wc m :=
  ⟨base, by simp [Bn, Wc, EthAux.instr, gBase, base]⟩

theorem BENEFICENCEWC_cannot : ∃ m : Model, ¬(Bn m → Wc m) :=
  ⟨{ base with pBn := True }, by simp [Bn, Wc, EthAux.instr, gBase, base]⟩

theorem GIFTNOENHANCE_can : ∃ m : Model, Gf m → ¬Ge m :=
  ⟨base, by simp [Ge, Gf, EthAux.instr, gBase, base]⟩

theorem GIFTNOENHANCE_cannot : ∃ m : Model, ¬(Gf m → ¬Ge m) :=
  ⟨{ base with pGe := True, pGf := True }, by simp [Ge, Gf]⟩

theorem AUTHORNOENH_can : ∃ m : Model, Dz m → ¬Ge m :=
  ⟨base, by simp [Dz, Ge, EthAux.instr, gBase, base]⟩

theorem AUTHORNOENH_cannot : ∃ m : Model, ¬(Dz m → ¬Ge m) :=
  ⟨{ base with pDz := True, pGe := True }, by simp [Dz, Ge]⟩

theorem PARITYENH_can : ∃ m : Model, Eg m → Ge m :=
  ⟨base, by simp [Eg, Ge, EthAux.instr, gBase, base]⟩

theorem PARITYENH_cannot : ∃ m : Model, ¬(Eg m → Ge m) :=
  ⟨{ base with pEg := True }, by simp [Eg, Ge, EthAux.instr, gBase, base]⟩

theorem HOLISMPART_can : ∃ m : Model, Hz m → ¬Gn m :=
  ⟨base, by simp [Gn, Hz, EthAux.instr, gBase, base]⟩

theorem HOLISMPART_cannot : ∃ m : Model, ¬(Hz m → ¬Gn m) :=
  ⟨{ base with pGn := True, pHz := True }, by simp [Gn, Hz]⟩

theorem PATTERNS_can : ∃ m : Model, Sv m ∧ Ln m → Gn m :=
  ⟨base, by simp [Gn, Ln, Sv, EthAux.instr, gBase, base]⟩

theorem PATTERNS_cannot : ∃ m : Model, ¬(Sv m ∧ Ln m → Gn m) :=
  ⟨{ base with pLn := True, pSv := True }, by simp [Gn, Ln, Sv, EthAux.instr, gBase, base]⟩

theorem VIRTUEUNCODIFIABLE_can : ∃ m : Model, Vr m → ¬Gn m :=
  ⟨base, by simp [Gn, Vr, EthAux.instr, gBase, base]⟩

theorem VIRTUEUNCODIFIABLE_cannot : ∃ m : Model, ¬(Vr m → ¬Gn m) :=
  ⟨{ base with pGn := True, pVr := True }, by simp [Gn, Vr]⟩

theorem SOMEBASIC_can : ∃ m : Model, Rf m ∨ Vf m ∨ Of m ∨ Tf m :=
  ⟨{ base with pVf := True }, by simp [Of, Rf, Tf, Vf, EthAux.instr, gBase, base]⟩

theorem SOMEBASIC_cannot : ∃ m : Model, ¬(Rf m ∨ Vf m ∨ Of m ∨ Tf m) :=
  ⟨base, by simp [Of, Rf, Tf, Vf, EthAux.instr, gBase, base]⟩

theorem WKRFIT_can : ∃ m : Model, Wk m → ¬Rf m :=
  ⟨base, by simp [Rf, Wk, EthAux.instr, gBase, base]⟩

theorem WKRFIT_cannot : ∃ m : Model, ¬(Wk m → ¬Rf m) :=
  ⟨{ base with pRf := True, pWk := True }, by simp [Rf, Wk]⟩

theorem CONSPRIORITY_can : ∃ m : Model, Ac m → ¬Of m :=
  ⟨base, by simp [Ac, Of, EthAux.instr, gBase, base]⟩

theorem CONSPRIORITY_cannot : ∃ m : Model, ¬(Ac m → ¬Of m) :=
  ⟨{ base with x := gAll, pOf := True }, by simp [Ac, Of, EthAux.instr, gBase, gAll, base]⟩

theorem DEATHDESERT_can : ∃ m : Model, Mu m → Cq m :=
  ⟨base, by simp [Cq, Mu, EthAux.instr, gBase, base]⟩

theorem DEATHDESERT_cannot : ∃ m : Model, ¬(Mu m → Cq m) :=
  ⟨{ base with pMu := True }, by simp [Cq, Mu, EthAux.instr, gBase, base]⟩

theorem DESERTBASIC_can : ∃ m : Model, Mu m → De m :=
  ⟨base, by simp [De, Mu, EthAux.instr, gBase, base]⟩

theorem DESERTBASIC_cannot : ∃ m : Model, ¬(Mu m → De m) :=
  ⟨{ base with pMu := True }, by simp [De, Mu, EthAux.instr, gBase, base]⟩

theorem IRREVERSIBLE_can : ∃ m : Model, Er m → ¬Cq m :=
  ⟨base, by simp [Cq, Er, EthAux.instr, gBase, base]⟩

theorem IRREVERSIBLE_cannot : ∃ m : Model, ¬(Er m → ¬Cq m) :=
  ⟨{ base with pCq := True, pEr := True }, by simp [Cq, Er]⟩

theorem DETERCAP_can : ∃ m : Model, Cs m ∧ Dk m → Cq m :=
  ⟨base, by simp [Cq, Cs, Dk, EthAux.instr, gBase, base]⟩

theorem DETERCAP_cannot : ∃ m : Model, ¬(Cs m ∧ Dk m → Cq m) :=
  ⟨{ base with pCs := True, pDk := True }, by simp [Cq, Cs, Dk, EthAux.instr, gBase, base]⟩

theorem GUIDINGTHEORY_can : ∃ m : Model, Ag m → Qp m :=
  ⟨base, by simp [Ag, Qp, EthAux.instr, gBase, base]⟩

theorem GUIDINGTHEORY_cannot : ∃ m : Model, ¬(Ag m → Qp m) :=
  ⟨{ base with pAg := True }, by simp [Ag, Qp, EthAux.instr, gBase, base]⟩

theorem CONSTITUTIVECATEGORICAL_can : ∃ m : Model, Ku m → Kv m :=
  ⟨base, by simp [Ku, Kv, Instrumentalism.Kv, EthAux.instr, gBase, base]⟩

theorem CONSTITUTIVECATEGORICAL_cannot : ∃ m : Model, ¬(Ku m → Kv m) :=
  ⟨{ base with pKu := True }, by simp [Ku, Kv, Instrumentalism.Kv, EthAux.instr, gBase, base]⟩

theorem SHMAGENCY_can : ∃ m : Model, Ku m → ¬Kv m :=
  ⟨base, by simp [Ku, Kv, Instrumentalism.Kv, EthAux.instr, gBase, base]⟩

theorem SHMAGENCY_cannot : ∃ m : Model, ¬(Ku m → ¬Kv m) :=
  ⟨{ base with ins := EthAux.instr True, pKu := True }, by simp [Ku, Kv, Instrumentalism.Kv, EthAux.instr, gBase, base]⟩

theorem KANTGUIDE_can : ∃ m : Model, Ku m → Qp m :=
  ⟨base, by simp [Ku, Qp, EthAux.instr, gBase, base]⟩

theorem KANTGUIDE_cannot : ∃ m : Model, ¬(Ku m → Qp m) :=
  ⟨{ base with pKu := True }, by simp [Ku, Qp, EthAux.instr, gBase, base]⟩

theorem WISDOMCATEGORICAL_can : ∃ m : Model, Wi m → Kv m :=
  ⟨base, by simp [Kv, Wi, Instrumentalism.Kv, EthAux.instr, gBase, base]⟩

theorem WISDOMCATEGORICAL_cannot : ∃ m : Model, ¬(Wi m → Kv m) :=
  ⟨{ base with pWi := True }, by simp [Kv, Wi, Instrumentalism.Kv, EthAux.instr, gBase, base]⟩

theorem UNCODIFIABLE_can : ∃ m : Model, Wi m → ¬Qp m :=
  ⟨base, by simp [Qp, Wi, EthAux.instr, gBase, base]⟩

theorem UNCODIFIABLE_cannot : ∃ m : Model, ¬(Wi m → ¬Qp m) :=
  ⟨{ base with pQp := True, pWi := True }, by simp [Qp, Wi]⟩

end EthCore


/-! ## Metaethics: belief, motivation, knowledge, robust facts -/

namespace EthMeta

/-- Davidson's frame (`Reasons.Akrasia`) plus the agent's moral judgments:
`moralBetter s a b`: in s the agent judges a morally better than b. Whether
moral judgments are all-things-considered "better" judgments is left open. -/
structure Judge where
  ak : Akrasia.Model
  moralBetter : ak.Sit → ak.Act → ak.Act → Prop

/-- No moral judgments; judging better and desiring more coincide (both empty). -/
def jNone : Judge where
  ak := { Sit := Unit, Act := Unit, free := fun _ => True, does := fun _ _ => True,
          desireMore := fun _ _ _ => False, judgeBetter := fun _ _ _ => False }
  moralBetter := fun _ _ _ => False

/-- A moral judgment that is not an all-things-considered "better" judgment and
comes with no desire, while judging better is desiring more. -/
def jGap : Judge where
  ak := { Sit := Unit, Act := Unit, free := fun _ => True, does := fun _ _ => True,
          desireMore := fun _ _ _ => False, judgeBetter := fun _ _ _ => False }
  moralBetter := fun _ _ _ => True


structure Model where
  j : Judge
  pB : Prop
  pE : Prop
  pT : Prop
  pZ : Prop

/-- judging an act better is the same as desiring to do it more (delegated) -/
def Jw (m : Model) : Prop := Akrasia.Jw m.j.ak

/-- moral judgments necessarily motivate: every moral judgment that a is
better than b comes with desiring a more than b. -/
def M (m : Model) : Prop :=
  ∀ s a b, m.j.moralBetter s a b → m.j.ak.desireMore s a b

/-- moral judgments are beliefs (primitive) -/
def B (m : Model) : Prop := m.pB

/-- we have moral knowledge (primitive) -/
def E (m : Model) : Prop := m.pE

/-- robust moral facts exist: they hold independently of human attitudes (primitive) -/
def T (m : Model) : Prop := m.pT

/-- non-natural facts exist (primitive) -/
def Z (m : Model) : Prop := m.pZ

def base : Model := { j := jNone, pB := False, pE := False, pT := False, pZ := False }

theorem BELIEFNOMOTIVE_can : ∃ m : Model, B m → ¬M m :=
  ⟨base, by simp [B, M, jNone, base]⟩

theorem BELIEFNOMOTIVE_cannot : ∃ m : Model, ¬(B m → ¬M m) :=
  ⟨{ base with pB := True }, by simp [B, M, jNone, base]⟩

theorem KNOWREQ_can : ∃ m : Model, E m → B m ∧ T m :=
  ⟨base, by simp [B, E, T, jNone, base]⟩

theorem KNOWREQ_cannot : ∃ m : Model, ¬(E m → B m ∧ T m) :=
  ⟨{ base with pE := True }, by simp [B, E, T, jNone, base]⟩

theorem OPENQ_can : ∃ m : Model, T m → Z m :=
  ⟨base, by simp [T, Z, jNone, base]⟩

theorem OPENQ_cannot : ∃ m : Model, ¬(T m → Z m) :=
  ⟨{ base with pT := True }, by simp [T, Z, jNone, base]⟩

theorem JUDGEMOTIV_can : ∃ m : Model, Jw m → M m :=
  ⟨base, by simp [Jw, M, Akrasia.Jw, jNone, base]⟩

theorem JUDGEMOTIV_cannot : ∃ m : Model, ¬(Jw m → M m) :=
  ⟨{ base with j := jGap }, by simp [Jw, M, Akrasia.Jw, jNone, jGap, base]⟩

end EthMeta


/-! ## Reasons and causes of action -/

namespace EthAction

/-- Behaviour, reasons, "acts for" and "is caused by". -/
structure Agency where
  Beh : Type
  Reason : Type
  actsFor : Beh → Reason → Prop
  causedBy : Beh → Reason → Prop

def aNone : Agency := { Beh := Unit, Reason := Unit, actsFor := fun _ _ => False, causedBy := fun _ _ => False }
/-- Acting for a reason that does not cause the act (the Anscombean picture). -/
def aNonCausal : Agency := { Beh := Unit, Reason := Unit, actsFor := fun _ _ => True, causedBy := fun _ _ => False }
def aCausal : Agency := { Beh := Unit, Reason := Unit, actsFor := fun _ _ => True, causedBy := fun _ _ => True }


structure Model where
  a : Agency
  pC : Prop

/-- we sometimes act for reasons -/
def Ra (m : Model) : Prop := ∃ b r, m.a.actsFor b r

/-- the reasons we act for cause our acts -/
def Rc (m : Model) : Prop := ∀ b r, m.a.actsFor b r → m.a.causedBy b r

/-- mental states cause behaviour (primitive) -/
def C (m : Model) : Prop := m.pC

def base : Model := { a := aNone, pC := False }

theorem REASONCAUSES_can : ∃ m : Model, Ra m → Rc m :=
  ⟨base, by simp [Ra, Rc, aNone, base]⟩

theorem REASONCAUSES_cannot : ∃ m : Model, ¬(Ra m → Rc m) :=
  ⟨{ base with a := aNonCausal }, by simp [Ra, Rc, aNone, aNonCausal, base]⟩

theorem REASONSMENTAL_can : ∃ m : Model, Rc m → C m :=
  ⟨{ base with pC := True }, by simp [C, Rc, aNone, base]⟩

theorem REASONSMENTAL_cannot : ∃ m : Model, ¬(Rc m → C m) :=
  ⟨base, by simp [C, Rc, aNone, base]⟩

end EthAction


/-! ## Population axiology -/

namespace EthPop


structure Model where

  pRp : Prop
  pOv : Prop


/-- a huge population of lives barely worth living is better than a smaller, very happy one (repugnant conclusion) (primitive) -/
def Rp (m : Model) : Prop := m.pRp

/-- the axiology violates another adequacy condition, e.g. the sadistic conclusion (primitive) -/
def Ov (m : Model) : Prop := m.pOv

def base : Model := { pRp := False, pOv := False }

theorem AXIOLOGYTRADEOFF_can : ∃ m : Model, Rp m ∨ Ov m :=
  ⟨{ base with pRp := True }, by simp [Ov, Rp, base]⟩

theorem AXIOLOGYTRADEOFF_cannot : ∃ m : Model, ¬(Rp m ∨ Ov m) :=
  ⟨base, by simp [Ov, Rp, base]⟩

end EthPop


/-! ## Euthyphro: divine commands and moral knowledge -/

namespace EthGod


structure Model where
  th : Theism.Model
  pAr : Prop
  pKc : Prop
  pKa : Prop

/-- divine command theory (delegated) -/
def Dc (m : Model) : Prop := Theism.Dc m.th

/-- morality would be arbitrary (primitive) -/
def Ar (m : Model) : Prop := m.pAr

/-- moral knowledge needs knowledge of God's commands (primitive) -/
def Kc (m : Model) : Prop := m.pKc

/-- atheists have moral knowledge (primitive) -/
def Ka (m : Model) : Prop := m.pKa

def base : Model := { th := EthAux.theism False, pAr := False, pKc := False, pKa := False }

theorem COMMANDARBITRARY_can : ∃ m : Model, Dc m → Ar m :=
  ⟨base, by simp [Ar, Dc, Theism.Dc, Theism.IsGod, EthAux.theism, base]⟩

theorem COMMANDARBITRARY_cannot : ∃ m : Model, ¬(Dc m → Ar m) :=
  ⟨{ base with th := EthAux.theism True }, by simp [Ar, Dc, Theism.Dc, Theism.IsGod, EthAux.theism, base]⟩

theorem DCTKNOW_can : ∃ m : Model, Dc m → Kc m :=
  ⟨base, by simp [Dc, Kc, Theism.Dc, Theism.IsGod, EthAux.theism, base]⟩

theorem DCTKNOW_cannot : ∃ m : Model, ¬(Dc m → Kc m) :=
  ⟨{ base with th := EthAux.theism True }, by simp [Dc, Kc, Theism.Dc, Theism.IsGod, EthAux.theism, base]⟩

theorem KCNOATHEIST_can : ∃ m : Model, Kc m → ¬Ka m :=
  ⟨base, by simp [Ka, Kc, EthAux.theism, base]⟩

theorem KCNOATHEIST_cannot : ∃ m : Model, ¬(Kc m → ¬Ka m) :=
  ⟨{ base with pKa := True, pKc := True }, by simp [Ka, Kc]⟩

end EthGod


/-! ## Well-being and hedonism -/

namespace EthWell


structure Model where

  pEm : Prop
  pHd : Prop
  pDb : Prop
  pDw : Prop
  pOl : Prop
  pSg : Prop
  pRz : Prop


/-- we have reason not to plug into the experience machine (primitive) -/
def Em (m : Model) : Prop := m.pEm

/-- only experiences are intrinsically good or bad for us (experientialism, including hedonism) (primitive) -/
def Hd (m : Model) : Prop := m.pHd

/-- death is bad for the one who dies (primitive) -/
def Db (m : Model) : Prop := m.pDb

/-- well-being consists in the satisfaction of one's desires (primitive) -/
def Dw (m : Model) : Prop := m.pDw

/-- well-being consists in having the things on an objective list (primitive) -/
def Ol (m : Model) : Prop := m.pOl

/-- the satisfaction of a desire that a stranger recover from a disease, of which one never learns, makes one's own life go better (primitive) -/
def Sg (m : Model) : Prop := m.pSg

/-- nothing is good for a person unless it engages what that person cares about, or would care about (primitive) -/
def Rz (m : Model) : Prop := m.pRz

def base : Model := { pEm := False, pHd := False, pDb := False, pDw := False, pOl := False, pSg := False, pRz := False }

theorem MACHINEHD_can : ∃ m : Model, Em m → ¬Hd m :=
  ⟨base, by simp [Em, Hd, base]⟩

theorem MACHINEHD_cannot : ∃ m : Model, ¬(Em m → ¬Hd m) :=
  ⟨{ base with pEm := True, pHd := True }, by simp [Em, Hd]⟩

theorem EXPNODEATHHARM_can : ∃ m : Model, Hd m → ¬Db m :=
  ⟨base, by simp [Db, Hd, base]⟩

theorem EXPNODEATHHARM_cannot : ∃ m : Model, ¬(Hd m → ¬Db m) :=
  ⟨{ base with pDb := True, pHd := True }, by simp [Db, Hd]⟩

theorem THREEVIEWS_can : ∃ m : Model, Hd m ∨ Dw m ∨ Ol m :=
  ⟨{ base with pOl := True }, by simp [Dw, Hd, Ol, base]⟩

theorem THREEVIEWS_cannot : ∃ m : Model, ¬(Hd m ∨ Dw m ∨ Ol m) :=
  ⟨base, by simp [Dw, Hd, Ol, base]⟩

theorem DESIRESTRANGER_can : ∃ m : Model, Dw m → Sg m :=
  ⟨base, by simp [Dw, Sg, base]⟩

theorem DESIRESTRANGER_cannot : ∃ m : Model, ¬(Dw m → Sg m) :=
  ⟨{ base with pDw := True }, by simp [Dw, Sg, base]⟩

theorem LISTALIEN_can : ∃ m : Model, Ol m → ¬Rz m :=
  ⟨base, by simp [Ol, Rz, base]⟩

theorem LISTALIEN_cannot : ∃ m : Model, ¬(Ol m → ¬Rz m) :=
  ⟨{ base with pOl := True, pRz := True }, by simp [Ol, Rz]⟩

end EthWell


/-! ## Meaning of life -/

namespace EthLife


structure Model where
  th : Theism.Model
  pMo : Prop
  pSy : Prop
  pMl : Prop
  pCi : Prop
  pMj : Prop
  pVo : Prop

/-- God exists (delegated) -/
def Y (m : Model) : Prop := Theism.Y m.th

/-- a meaningful life needs engagement with things of objective value (primitive) -/
def Mo (m : Model) : Prop := m.pMo

/-- Sisyphus, rolling a stone up a hill forever, would live a meaningful life if he loved rolling it (primitive) -/
def Sy (m : Model) : Prop := m.pSy

/-- some people live a meaningful life (primitive) -/
def Ml (m : Model) : Prop := m.pMl

/-- nothing we do matters when seen against the whole universe (primitive) -/
def Ci (m : Model) : Prop := m.pCi

/-- a meaningful life needs God (primitive) -/
def Mj (m : Model) : Prop := m.pMj

/-- objective value needs God: nothing would have objective value if God did not exist (primitive) -/
def Vo (m : Model) : Prop := m.pVo

def base : Model := { th := EthAux.theism False, pMo := False, pSy := False, pMl := False, pCi := False, pMj := False, pVo := False }

theorem SISYPHUS_can : ∃ m : Model, ¬Mo m → Sy m :=
  ⟨{ base with pSy := True }, by simp [Mo, Sy, EthAux.theism, base]⟩

theorem SISYPHUS_cannot : ∃ m : Model, ¬(¬Mo m → Sy m) :=
  ⟨base, by simp [Mo, Sy, EthAux.theism, base]⟩

theorem NOOBJVALUE_can : ∃ m : Model, Mo m → ¬Ml m :=
  ⟨base, by simp [Ml, Mo, EthAux.theism, base]⟩

theorem NOOBJVALUE_cannot : ∃ m : Model, ¬(Mo m → ¬Ml m) :=
  ⟨{ base with pMl := True, pMo := True }, by simp [Ml, Mo]⟩

theorem COSMICNEED_can : ∃ m : Model, Ml m → ¬Ci m :=
  ⟨base, by simp [Ci, Ml, EthAux.theism, base]⟩

theorem COSMICNEED_cannot : ∃ m : Model, ¬(Ml m → ¬Ci m) :=
  ⟨{ base with pCi := True, pMl := True }, by simp [Ci, Ml]⟩

theorem MEANINGGOD_can : ∃ m : Model, Mj m ∧ Ml m → Y m :=
  ⟨base, by simp [Mj, Ml, Y, Theism.Y, Theism.IsGod, EthAux.theism, base]⟩

theorem MEANINGGOD_cannot : ∃ m : Model, ¬(Mj m ∧ Ml m → Y m) :=
  ⟨{ base with pMj := True, pMl := True }, by simp [Mj, Ml, Y, Theism.Y, Theism.IsGod, EthAux.theism, base]⟩

theorem GODVALUE_can : ∃ m : Model, Mj m → Vo m :=
  ⟨base, by simp [Mj, Vo, EthAux.theism, base]⟩

theorem GODVALUE_cannot : ∃ m : Model, ¬(Mj m → Vo m) :=
  ⟨{ base with pMj := True }, by simp [Mj, Vo, EthAux.theism, base]⟩

end EthLife


/-! ## Animals, abortion and environmental value -/

namespace EthLives


structure Model where
  mer : Mereology.Model
  pBf : Prop
  pBo : Prop
  pBp : Prop
  pBy : Prop
  pDf : Prop
  pEz : Prop
  pFl : Prop
  pFm : Prop
  pHo : Prop
  pHs : Prop
  pIw : Prop
  pKf : Prop
  pLx : Prop
  pNc : Prop
  pNh : Prop
  pPq : Prop
  pRn : Prop
  pSa : Prop
  pVg : Prop
  pWm : Prop

/-- we are human animals (delegated) -/
def Ab (m : Model) : Prop := Mereology.Ab m.mer

/-- abortion in the first trimester is permissible when the pregnancy comes from rape or from sex with contraception that failed (primitive) -/
def Bf (m : Model) : Prop := m.pBf

/-- a right to life does not include a right to use another person's body (primitive) -/
def Bo (m : Model) : Prop := m.pBo

/-- abortion in the first trimester is permissible (primitive) -/
def Bp (m : Model) : Prop := m.pBp

/-- abortion in the first trimester is permissible in most cases (primitive) -/
def By (m : Model) : Prop := m.pBy

/-- a single person's buying meat makes a difference to how many animals suffer (primitive) -/
def Df (m : Model) : Prop := m.pDf

/-- it can be right to sacrifice individual people for the good of an ecosystem (primitive) -/
def Ez (m : Model) : Prop := m.pEz

/-- killing a being is seriously wrong when it deprives the being of a future like ours (primitive) -/
def Fl (m : Model) : Prop := m.pFl

/-- most meat comes from farms that cause animals much suffering (primitive) -/
def Fm (m : Model) : Prop := m.pFm

/-- wholes such as species and ecosystems have intrinsic value that can outweigh the good of individual organisms (primitive) -/
def Ho (m : Model) : Prop := m.pHo

/-- the suffering of humans who cannot reason has direct moral weight (primitive) -/
def Hs (m : Model) : Prop := m.pHs

/-- killing a healthy newborn infant is seriously wrong (primitive) -/
def Iw (m : Model) : Prop := m.pIw

/-- killing a fetus in the first trimester is seriously wrong (primitive) -/
def Kf (m : Model) : Prop := m.pKf

/-- the last human alive would act wrongly in destroying all remaining plants and animals (primitive) -/
def Lx (m : Model) : Prop := m.pLx

/-- most people can live healthy lives without eating meat (primitive) -/
def Nc (m : Model) : Prop := m.pNc

/-- some non-human natural things have intrinsic value (primitive) -/
def Nh (m : Model) : Prop := m.pNh

/-- only beings who are self-conscious and can reason have a right to life (personhood view) (primitive) -/
def Pq (m : Model) : Prop := m.pPq

/-- a woman who becomes pregnant through voluntary sex with contraception gives the fetus a right to use her body (primitive) -/
def Rn (m : Model) : Prop := m.pRn

/-- animal suffering has direct moral weight (primitive) -/
def Sa (m : Model) : Prop := m.pSa

/-- eating eggs and dairy from farmed animals is wrong (primitive) -/
def Vg (m : Model) : Prop := m.pVg

/-- eating meat is wrong for those who can live healthy lives without it (primitive) -/
def Wm (m : Model) : Prop := m.pWm

def base : Model := { mer := EthAux.humanAnimal, pBf := False, pBo := False, pBp := False, pBy := False, pDf := False, pEz := False, pFl := False, pFm := False, pHo := False, pHs := False, pIw := False, pKf := False, pLx := False, pNc := False, pNh := False, pPq := False, pRn := False, pSa := False, pVg := False, pWm := False }

theorem MARGINALCASES_can : ∃ m : Model, Hs m → Sa m :=
  ⟨base, by simp [Hs, Sa, EthAux.humanAnimal, base]⟩

theorem MARGINALCASES_cannot : ∃ m : Model, ¬(Hs m → Sa m) :=
  ⟨{ base with pHs := True }, by simp [Hs, Sa, EthAux.humanAnimal, base]⟩

theorem NEEDLESSHARM_can : ∃ m : Model, Sa m ∧ Fm m ∧ Nc m → Wm m :=
  ⟨base, by simp [Fm, Nc, Sa, Wm, EthAux.humanAnimal, base]⟩

theorem NEEDLESSHARM_cannot : ∃ m : Model, ¬(Sa m ∧ Fm m ∧ Nc m → Wm m) :=
  ⟨{ base with pFm := True, pNc := True, pSa := True }, by simp [Fm, Nc, Sa, Wm, EthAux.humanAnimal, base]⟩

theorem MAKESDIFF_can : ∃ m : Model, Wm m → Df m :=
  ⟨base, by simp [Df, Wm, EthAux.humanAnimal, base]⟩

theorem MAKESDIFF_cannot : ∃ m : Model, ¬(Wm m → Df m) :=
  ⟨{ base with pWm := True }, by simp [Df, Wm, EthAux.humanAnimal, base]⟩

theorem FLOANIMALS_can : ∃ m : Model, Fl m → Wm m :=
  ⟨base, by simp [Fl, Wm, EthAux.humanAnimal, base]⟩

theorem FLOANIMALS_cannot : ∃ m : Model, ¬(Fl m → Wm m) :=
  ⟨{ base with pFl := True }, by simp [Fl, Wm, EthAux.humanAnimal, base]⟩

theorem VEGANBRIDGE_can : ∃ m : Model, Wm m → Vg m :=
  ⟨base, by simp [Vg, Wm, EthAux.humanAnimal, base]⟩

theorem VEGANBRIDGE_cannot : ∃ m : Model, ¬(Wm m → Vg m) :=
  ⟨{ base with pWm := True }, by simp [Vg, Wm, EthAux.humanAnimal, base]⟩

theorem PERMISSIBLE_can : ∃ m : Model, Bp m ∧ By m ∧ Bf m :=
  ⟨{ base with pBf := True, pBp := True, pBy := True }, by simp [Bf, Bp, By]⟩

theorem PERMISSIBLE_cannot : ∃ m : Model, ¬(Bp m ∧ By m ∧ Bf m) :=
  ⟨base, by simp [Bf, Bp, By, EthAux.humanAnimal, base]⟩

theorem KILLWRONGMOST_can : ∃ m : Model, Kf m → ¬By m :=
  ⟨base, by simp [By, Kf, EthAux.humanAnimal, base]⟩

theorem KILLWRONGMOST_cannot : ∃ m : Model, ¬(Kf m → ¬By m) :=
  ⟨{ base with pBy := True, pKf := True }, by simp [By, Kf]⟩

theorem GOODSAMARITAN_can : ∃ m : Model, Bo m ∧ ¬Rn m → By m :=
  ⟨base, by simp [By, Bo, Rn, EthAux.humanAnimal, base]⟩

theorem GOODSAMARITAN_cannot : ∃ m : Model, ¬(Bo m ∧ ¬Rn m → By m) :=
  ⟨{ base with pBo := True }, by simp [By, Bo, Rn, EthAux.humanAnimal, base]⟩

theorem FLOFETUS_can : ∃ m : Model, Fl m ∧ Ab m → Kf m :=
  ⟨base, by simp [Ab, Fl, Kf, Mereology.Ab, EthAux.humanAnimal, base]⟩

theorem FLOFETUS_cannot : ∃ m : Model, ¬(Fl m ∧ Ab m → Kf m) :=
  ⟨{ base with pFl := True }, by simp [Ab, Fl, Kf, Mereology.Ab, EthAux.humanAnimal, base]⟩

theorem KILLWRONG_can : ∃ m : Model, Kf m → ¬Bp m :=
  ⟨base, by simp [Bp, Kf, EthAux.humanAnimal, base]⟩

theorem KILLWRONG_cannot : ∃ m : Model, ¬(Kf m → ¬Bp m) :=
  ⟨{ base with pBp := True, pKf := True }, by simp [Bp, Kf]⟩

theorem PERSONFETUS_can : ∃ m : Model, Pq m → ¬Kf m :=
  ⟨base, by simp [Kf, Pq, EthAux.humanAnimal, base]⟩

theorem PERSONFETUS_cannot : ∃ m : Model, ¬(Pq m → ¬Kf m) :=
  ⟨{ base with pKf := True, pPq := True }, by simp [Kf, Pq]⟩

theorem PERSONINFANT_can : ∃ m : Model, Pq m → ¬Iw m :=
  ⟨base, by simp [Iw, Pq, EthAux.humanAnimal, base]⟩

theorem PERSONINFANT_cannot : ∃ m : Model, ¬(Pq m → ¬Iw m) :=
  ⟨{ base with pIw := True, pPq := True }, by simp [Iw, Pq]⟩

theorem BODYRIGHTS_can : ∃ m : Model, Bo m ∧ ¬Rn m → Bf m :=
  ⟨base, by simp [Bf, Bo, Rn, EthAux.humanAnimal, base]⟩

theorem BODYRIGHTS_cannot : ∃ m : Model, ¬(Bo m ∧ ¬Rn m → Bf m) :=
  ⟨{ base with pBo := True }, by simp [Bf, Bo, Rn, EthAux.humanAnimal, base]⟩

theorem KILLWRONGCASES_can : ∃ m : Model, Kf m → ¬Bf m :=
  ⟨base, by simp [Bf, Kf, EthAux.humanAnimal, base]⟩

theorem KILLWRONGCASES_cannot : ∃ m : Model, ¬(Kf m → ¬Bf m) :=
  ⟨{ base with pBf := True, pKf := True }, by simp [Bf, Kf]⟩

theorem LASTMANVALUE_can : ∃ m : Model, Lx m → Nh m :=
  ⟨base, by simp [Lx, Nh, EthAux.humanAnimal, base]⟩

theorem LASTMANVALUE_cannot : ∃ m : Model, ¬(Lx m → Nh m) :=
  ⟨{ base with pLx := True }, by simp [Lx, Nh, EthAux.humanAnimal, base]⟩

theorem ANTHROPOCENTRISM_can : ∃ m : Model, ¬Nh m ∧ ¬Ho m :=
  ⟨base, by simp [Ho, Nh, EthAux.humanAnimal, base]⟩

theorem ANTHROPOCENTRISM_cannot : ∃ m : Model, ¬(¬Nh m ∧ ¬Ho m) :=
  ⟨{ base with pNh := True }, by simp [Ho, Nh, EthAux.humanAnimal, base]⟩

theorem SENTIENCE_can : ∃ m : Model, Sa m → Nh m :=
  ⟨base, by simp [Nh, Sa, EthAux.humanAnimal, base]⟩

theorem SENTIENCE_cannot : ∃ m : Model, ¬(Sa m → Nh m) :=
  ⟨{ base with pSa := True }, by simp [Nh, Sa, EthAux.humanAnimal, base]⟩

theorem HOLISMSACRIFICE_can : ∃ m : Model, Ho m → Ez m :=
  ⟨base, by simp [Ez, Ho, EthAux.humanAnimal, base]⟩

theorem HOLISMSACRIFICE_cannot : ∃ m : Model, ¬(Ho m → Ez m) :=
  ⟨{ base with pHo := True }, by simp [Ez, Ho, EthAux.humanAnimal, base]⟩

end EthLives


/-! ## Ought implies can -/

namespace EthOught

/-- The deontic frame of `Logic.Dilemma` plus guidance and self-disabling.
`guides a`: the ought to do a can guide the agent's choice.
`stillOught a`: the agent still ought, in the sense the promise case uses, to do a.
`selfDisabled a`: the agent has made himself unable to do a. -/
structure Frame where
  d : Dilemma.Model
  guides : (d.W → Prop) → Prop
  stillOught : (d.W → Prop) → Prop
  selfDisabled : (d.W → Prop) → Prop
  /-- Meaning postulate: one who has made himself unable to do a cannot do a. -/
  disabled_cannot : ∀ a, selfDisabled a → ¬ Dilemma.Can d a

/-- Nothing is obligatory; every world is open. -/
def oNone : Frame where
  d := { W := Unit, open_ := fun _ => True, Ought := fun _ => False }
  guides := fun _ => False
  stillOught := fun _ => False
  selfDisabled := fun _ => False
  disabled_cannot := fun _ h => h.elim

/-- No world is open, yet everything is obligatory and every ought guides. -/
def oGuide : Frame where
  d := { W := Unit, open_ := fun _ => False, Ought := fun _ => True }
  guides := fun _ => True
  stillOught := fun _ => False
  selfDisabled := fun _ => False
  disabled_cannot := fun _ h => h.elim

/-- No world is open; the agent has disabled himself and the promissory ought
persists, but nothing is obligatory in the sense ought-implies-can governs. -/
def oResidual : Frame where
  d := { W := Unit, open_ := fun _ => False, Ought := fun _ => False }
  guides := fun _ => False
  stillOught := fun _ => True
  selfDisabled := fun _ => True
  disabled_cannot := fun _ _ ⟨_, h, _⟩ => h


structure Model where
  o : Frame
  pL : Prop
  pWd : Prop

/-- one ought to do something only if one can do it (delegated) -/
def Oi (m : Model) : Prop := Dilemma.Oi m.o.d

/-- a moral ought must be able to guide the choice of the one it applies to -/
def Gi (m : Model) : Prop := ∀ a, m.o.d.Ought a → m.o.guides a

/-- someone who has made himself unable to keep a promise still ought to keep it -/
def Si (m : Model) : Prop := ∃ a, m.o.selfDisabled a ∧ m.o.stillOught a

/-- we have leeway freedom (we could have done otherwise) (primitive) -/
def L (m : Model) : Prop := m.pL

/-- some people act wrongly (primitive) -/
def Wd (m : Model) : Prop := m.pWd

def base : Model := { o := oNone, pL := False, pWd := False }

theorem GUIDEOIC_can : ∃ m : Model, Gi m → Oi m :=
  ⟨base, by simp [Gi, Oi, Dilemma.Oi, Dilemma.Can, oNone, base]⟩

theorem GUIDEOIC_cannot : ∃ m : Model, ¬(Gi m → Oi m) :=
  ⟨{ base with o := oGuide }, by simp [Gi, Oi, Dilemma.Oi, Dilemma.Can, oNone, oGuide, base]⟩

theorem SELFDISABLEDOIC_can : ∃ m : Model, Si m → ¬Oi m :=
  ⟨base, by simp [Oi, Si, Dilemma.Oi, Dilemma.Can, oNone, base]⟩

theorem SELFDISABLEDOIC_cannot : ∃ m : Model, ¬(Si m → ¬Oi m) :=
  ⟨{ base with o := oResidual }, by simp [Oi, Si, Dilemma.Oi, Dilemma.Can, oNone, oResidual, base]⟩

theorem OICLEEWAY_can : ∃ m : Model, Oi m ∧ ¬L m → ¬Wd m :=
  ⟨base, by simp [L, Oi, Wd, Dilemma.Oi, Dilemma.Can, oNone, base]⟩

theorem OICLEEWAY_cannot : ∃ m : Model, ¬(Oi m ∧ ¬L m → ¬Wd m) :=
  ⟨{ base with pWd := True }, by simp [L, Oi, Wd, Dilemma.Oi, Dilemma.Can, oNone, base]⟩

end EthOught


/-! ## Newcomb: dominance and "why ain'cha rich"

Delegated: `Oj`, `Rj` and the payoff table `Newcomb.payoff` of
`Reasons.Newcomb`. The two prediction states are fixed before the choice
(the boxes are already filled), so they are the states the choice cannot
causally affect. Both premises here are proven. -/

namespace EthNewcomb

structure Model where
  n : Newcomb.Model

/-- in Newcomb's problem, taking only the opaque box is the rational choice (delegated) -/
def Oj (m : Model) : Prop := Newcomb.Oj m.n

/-- the predictor is highly reliable, and the one who chooses knows it (delegated) -/
def Rj (m : Model) : Prop := Newcomb.Rj m.n

/-- Causal dominance: an option that does better than every other option in
every state the choice cannot causally affect is the rational choice, so the
other options are not. -/
def Do (m : Model) : Prop :=
  ∀ o, (∀ o', o' ≠ o → ∀ s, Newcomb.payoff o' s < Newcomb.payoff o s) →
    m.n.rational o ∧ ∀ o', o' ≠ o → ¬ m.n.rational o'

/-- A choice is rational if those who make it can be predicted to end up
richer: its expected payoff, by the predictor's reliability as the chooser
knows it, exceeds that of every other option. -/
def Wr (m : Model) : Prop :=
  ∀ o, (∀ o', o' ≠ o → Newcomb.ev m.n o' < Newcomb.ev m.n o) → m.n.rational o

theorem DOMINANCETWOBOX (m : Model) : Do m → ¬Oj m := by
  intro h
  have dom : ∀ o', o' ≠ Newcomb.Opt.two → ∀ s, Newcomb.payoff o' s < Newcomb.payoff .two s := by
    intro o' ho s
    cases o' with
    | two => exact absurd rfl ho
    | one => cases s <;> decide
  exact (h .two dom).2 .one (by decide)

theorem RICHERONEBOX (m : Model) : Wr m ∧ Rj m → Oj m := by
  intro ⟨hw, hr, h1, h2, h3, h4⟩
  apply hw .one
  intro o' ho
  cases o' with
  | one => exact absurd rfl ho
  | two =>
    simp only [Newcomb.ev, Newcomb.payoff, h1, h2, h3, h4]
    have := m.n.rel_le
    omega

/-- The causal decision theorist's model: two-boxing is the rational choice. -/
def twoBoxer : Model :=
  ⟨{ rel := 0, rel_le := Nat.zero_le _, cr := fun _ _ => 500, rational := fun o => o = .two }⟩

theorem DOMINANCETWOBOX_atoms : (∃ m : Model, Do m) ∧ (∃ m : Model, Oj m) := by
  refine ⟨⟨twoBoxer, fun o h => ?_⟩, ⟨⟨Newcomb.perfect⟩, rfl⟩⟩
  cases o with
  | one => exact absurd (h .two (by decide) .predOne) (by decide)
  | two => exact ⟨rfl, fun _ ho e => ho e⟩

theorem RICHERONEBOX_atoms : (∃ m : Model, Oj m) ∧ (∃ m : Model, Rj m) ∧ (∃ m : Model, Wr m) := by
  have hlt : Newcomb.ev Newcomb.perfect .two < Newcomb.ev Newcomb.perfect .one := by decide
  refine ⟨⟨⟨Newcomb.perfect⟩, rfl⟩, ⟨⟨Newcomb.perfect⟩, by decide, rfl, rfl, rfl, rfl⟩,
    ⟨⟨Newcomb.perfect⟩, fun o h => ?_⟩⟩
  cases o with
  | one => rfl
  | two => exact absurd (h .one (by decide)) (Nat.lt_asymm hlt)

end EthNewcomb
