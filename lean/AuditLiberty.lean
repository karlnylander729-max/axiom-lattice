/-!
# Premise audit: everyday liberty debates

Formula-checked file (see `leancheck.py`). Each namespace has a `Model` of
primitives, one `def` per atlas atom, and theorems named by premise id.

Namespaces:
- `Speech`: free speech (hate speech, misuse of a ban, platforms).
- `Dying`: assisted dying (autonomy, mercy, pressure, sanctity, killing and letting die).
- `Drugs`: drug laws (harm to others, harm principle, addiction, costs, alcohol, self-ownership).
- `Borders`: immigration (free movement, birth luck, self-determination, the poorest citizens, self-ownership).

Every atom here is normative or empirical and stays primitive, so each bridge
is independent: `ID_can` and `ID_cannot` give two concrete models.

Check: `lake build AuditLiberty`.
-/

/-! ## Free speech -/

namespace Speech

structure Model where
  pZa : Prop
  pZb : Prop
  pZc : Prop
  pZe : Prop
  pZf : Prop
  pZg : Prop
  pZh : Prop

/-- the law may ban hate speech (primitive) -/
def Za (m : Model) : Prop := m.pZa

/-- hate speech harms the people it targets, beyond offending them (primitive) -/
def Zb (m : Model) : Prop := m.pZb

/-- in open debate, true views tend in time to win out over false ones (marketplace of ideas) (primitive) -/
def Zc (m : Model) : Prop := m.pZc

/-- large social media platforms may remove lawful posts for the views they express (primitive) -/
def Ze (m : Model) : Prop := m.pZe

/-- a few large social media platforms are now the main place of public debate (primitive) -/
def Zf (m : Model) : Prop := m.pZf

/-- a law against hate speech would in time be used to silence views that are only unpopular (primitive) -/
def Zg (m : Model) : Prop := m.pZg

/-- the government may limit the liberty of adults only to prevent harm to others (harm principle) (primitive) -/
def Zh (m : Model) : Prop := m.pZh

def base : Model := { pZa := False, pZb := False, pZc := False, pZe := False, pZf := False, pZg := False, pZh := False }

theorem HARMONLY_can : ∃ m : Model, Zh m ∧ ¬Zb m → ¬Za m :=
  ⟨base, by simp [Za, Zb, Zh, base]⟩

theorem HARMONLY_cannot : ∃ m : Model, ¬(Zh m ∧ ¬Zb m → ¬Za m) :=
  ⟨{ base with pZa := True, pZh := True }, by simp [Za, Zb, Zh, base]⟩

theorem MOREHATE_can : ∃ m : Model, Zc m → ¬Za m :=
  ⟨base, by simp [Za, Zc, base]⟩

theorem MOREHATE_cannot : ∃ m : Model, ¬(Zc m → ¬Za m) :=
  ⟨{ base with pZa := True, pZc := True }, by simp [Za, Zc]⟩

theorem MISUSEBAN_can : ∃ m : Model, Zg m → ¬Za m :=
  ⟨base, by simp [Za, Zg, base]⟩

theorem MISUSEBAN_cannot : ∃ m : Model, ¬(Zg m → ¬Za m) :=
  ⟨{ base with pZa := True, pZg := True }, by simp [Za, Zg]⟩

theorem SQUARERULE_can : ∃ m : Model, Zf m → ¬Ze m :=
  ⟨base, by simp [Ze, Zf, base]⟩

theorem SQUARERULE_cannot : ∃ m : Model, ¬(Zf m → ¬Ze m) :=
  ⟨{ base with pZe := True, pZf := True }, by simp [Ze, Zf]⟩

end Speech

/-! ## Assisted dying -/

namespace Dying

structure Model where
  pDa : Prop
  pYa : Prop
  pYb : Prop
  pYe : Prop
  pYf : Prop
  pYu : Prop
  pZh : Prop

/-- the duty not to kill someone outweighs the duty to save others from death, even five others (a strong form of the doctrine of doing and allowing) (primitive) -/
def Da (m : Model) : Prop := m.pDa

/-- the law may forbid assisted dying for adults of sound mind who are terminally ill and ask for it (primitive) -/
def Ya (m : Model) : Prop := m.pYa

/-- even with safeguards, a law that allows assisted dying would lead some vulnerable people, such as the old, the disabled or the poor, to end their lives under pressure (primitive) -/
def Yb (m : Model) : Prop := m.pYb

/-- killing someone is not in itself morally worse than letting them die (primitive) -/
def Ye (m : Model) : Prop := m.pYe

/-- intentionally ending an innocent person's life is always wrong, even when that person asks for it (sanctity of life) (primitive) -/
def Yf (m : Model) : Prop := m.pYf

/-- some patients who are terminally ill suffer in ways that no care can relieve without ending their lives (primitive) -/
def Yu (m : Model) : Prop := m.pYu

/-- the government may limit the liberty of adults only to prevent harm to others (harm principle) (primitive) -/
def Zh (m : Model) : Prop := m.pZh

def base : Model := { pDa := False, pYa := False, pYb := False, pYe := False, pYf := False, pYu := False, pZh := False }

theorem OWNLIFE_can : ∃ m : Model, Zh m → ¬Ya m :=
  ⟨base, by simp [Ya, Zh, base]⟩

theorem OWNLIFE_cannot : ∃ m : Model, ¬(Zh m → ¬Ya m) :=
  ⟨{ base with pYa := True, pZh := True }, by simp [Ya, Zh]⟩

theorem PRESSUREBAN_can : ∃ m : Model, Yb m → Ya m :=
  ⟨base, by simp [Ya, Yb, base]⟩

theorem PRESSUREBAN_cannot : ∃ m : Model, ¬(Yb m → Ya m) :=
  ⟨{ base with pYb := True }, by simp [Ya, Yb, base]⟩

theorem SANCTITYLAW_can : ∃ m : Model, Yf m → Ya m :=
  ⟨base, by simp [Ya, Yf, base]⟩

theorem SANCTITYLAW_cannot : ∃ m : Model, ¬(Yf m → Ya m) :=
  ⟨{ base with pYf := True }, by simp [Ya, Yf, base]⟩

theorem MERCYLAW_can : ∃ m : Model, Yu m → ¬Ya m :=
  ⟨base, by simp [Ya, Yu, base]⟩

theorem MERCYLAW_cannot : ∃ m : Model, ¬(Yu m → ¬Ya m) :=
  ⟨{ base with pYa := True, pYu := True }, by simp [Ya, Yu]⟩

theorem ACTIVEPASSIVE_can : ∃ m : Model, Ye m → ¬Yf m :=
  ⟨base, by simp [Ye, Yf, base]⟩

theorem ACTIVEPASSIVE_cannot : ∃ m : Model, ¬(Ye m → ¬Yf m) :=
  ⟨{ base with pYe := True, pYf := True }, by simp [Ye, Yf]⟩

theorem EQUIVALENCEDDA_can : ∃ m : Model, Ye m → ¬Da m :=
  ⟨base, by simp [Da, Ye, base]⟩

theorem EQUIVALENCEDDA_cannot : ∃ m : Model, ¬(Ye m → ¬Da m) :=
  ⟨{ base with pDa := True, pYe := True }, by simp [Da, Ye]⟩

end Dying

/-! ## Drug laws -/

namespace Drugs

structure Model where
  pOw : Prop
  pQa : Prop
  pQe : Prop
  pQf : Prop
  pQg : Prop
  pQh : Prop
  pZh : Prop

/-- each person completely owns their own body, talents and labour (self-ownership) (primitive) -/
def Ow (m : Model) : Prop := m.pOw

/-- the law may punish adults for using drugs such as cocaine or heroin (primitive) -/
def Qa (m : Model) : Prop := m.pQa

/-- addiction takes away the free choice of those who are addicted to a drug (primitive) -/
def Qe (m : Model) : Prop := m.pQe

/-- punishing drug use does more harm than the drug use it prevents (primitive) -/
def Qf (m : Model) : Prop := m.pQf

/-- the law may punish adults for drinking alcohol (primitive) -/
def Qg (m : Model) : Prop := m.pQg

/-- using drugs such as cocaine or heroin harms mainly those who use them, not other people (primitive) -/
def Qh (m : Model) : Prop := m.pQh

/-- the government may limit the liberty of adults only to prevent harm to others (harm principle) (primitive) -/
def Zh (m : Model) : Prop := m.pZh

def base : Model := { pOw := False, pQa := False, pQe := False, pQf := False, pQg := False, pQh := False, pZh := False }

theorem DRUGLIBERTY_can : ∃ m : Model, Zh m ∧ Qh m → ¬Qa m :=
  ⟨base, by simp [Qa, Qh, Zh, base]⟩

theorem DRUGLIBERTY_cannot : ∃ m : Model, ¬(Zh m ∧ Qh m → ¬Qa m) :=
  ⟨{ base with pQa := True, pQh := True, pZh := True }, by simp [Qa, Qh, Zh]⟩

theorem ADDICTIONBAN_can : ∃ m : Model, Qe m → Qa m :=
  ⟨base, by simp [Qa, Qe, base]⟩

theorem ADDICTIONBAN_cannot : ∃ m : Model, ¬(Qe m → Qa m) :=
  ⟨{ base with pQe := True }, by simp [Qa, Qe, base]⟩

theorem COSTSLAW_can : ∃ m : Model, Qf m → ¬Qa m :=
  ⟨base, by simp [Qa, Qf, base]⟩

theorem COSTSLAW_cannot : ∃ m : Model, ¬(Qf m → ¬Qa m) :=
  ⟨{ base with pQa := True, pQf := True }, by simp [Qa, Qf]⟩

theorem ALCOHOLPARITY_can : ∃ m : Model, Qa m → Qg m :=
  ⟨base, by simp [Qa, Qg, base]⟩

theorem ALCOHOLPARITY_cannot : ∃ m : Model, ¬(Qa m → Qg m) :=
  ⟨{ base with pQa := True }, by simp [Qa, Qg, base]⟩

theorem OWNBODY_can : ∃ m : Model, Ow m → ¬Qa m :=
  ⟨base, by simp [Ow, Qa, base]⟩

theorem OWNBODY_cannot : ∃ m : Model, ¬(Ow m → ¬Qa m) :=
  ⟨{ base with pOw := True, pQa := True }, by simp [Ow, Qa]⟩

end Drugs

/-! ## Immigration and borders -/

namespace Borders

structure Model where
  pJa : Prop
  pJb : Prop
  pJd : Prop
  pJe : Prop
  pJf : Prop
  pJg : Prop
  pOw : Prop

/-- a country may refuse to let in peaceful foreigners who are not fleeing persecution (right to exclude) (primitive) -/
def Ja (m : Model) : Prop := m.pJa

/-- freedom to move to and live in any part of one's own country is a human right (primitive) -/
def Jb (m : Model) : Prop := m.pJb

/-- a people has a right to govern itself, including a right to choose who joins it and to keep its shared culture (primitive) -/
def Jd (m : Model) : Prop := m.pJd

/-- a country ought to give more weight to the interests of its own citizens than to the interests of foreigners (primitive) -/
def Je (m : Model) : Prop := m.pJe

/-- immigration in large numbers makes the lowest-paid citizens worse off (primitive) -/
def Jf (m : Model) : Prop := m.pJf

/-- no one deserves the advantages of being born in a rich country (primitive) -/
def Jg (m : Model) : Prop := m.pJg

/-- each person completely owns their own body, talents and labour (self-ownership) (primitive) -/
def Ow (m : Model) : Prop := m.pOw

def base : Model := { pJa := False, pJb := False, pJd := False, pJe := False, pJf := False, pJg := False, pOw := False }

theorem CANTILEVER_can : ∃ m : Model, Jb m → ¬Ja m :=
  ⟨base, by simp [Ja, Jb, base]⟩

theorem CANTILEVER_cannot : ∃ m : Model, ¬(Jb m → ¬Ja m) :=
  ⟨{ base with pJa := True, pJb := True }, by simp [Ja, Jb]⟩

theorem BIRTHRIGHT_can : ∃ m : Model, Jg m → ¬Ja m :=
  ⟨base, by simp [Ja, Jg, base]⟩

theorem BIRTHRIGHT_cannot : ∃ m : Model, ¬(Jg m → ¬Ja m) :=
  ⟨{ base with pJa := True, pJg := True }, by simp [Ja, Jg]⟩

theorem SELFDETEXCLUDE_can : ∃ m : Model, Jd m → Ja m :=
  ⟨base, by simp [Ja, Jd, base]⟩

theorem SELFDETEXCLUDE_cannot : ∃ m : Model, ¬(Jd m → Ja m) :=
  ⟨{ base with pJd := True }, by simp [Ja, Jd, base]⟩

theorem WAGEBRIDGE_can : ∃ m : Model, Je m ∧ Jf m → Ja m :=
  ⟨base, by simp [Ja, Je, Jf, base]⟩

theorem WAGEBRIDGE_cannot : ∃ m : Model, ¬(Je m ∧ Jf m → Ja m) :=
  ⟨{ base with pJe := True, pJf := True }, by simp [Ja, Je, Jf, base]⟩

theorem OWNLABOUR_can : ∃ m : Model, Ow m → ¬Ja m :=
  ⟨base, by simp [Ja, Ow, base]⟩

theorem OWNLABOUR_cannot : ∃ m : Model, ¬(Ow m → ¬Ja m) :=
  ⟨{ base with pJa := True, pOw := True }, by simp [Ja, Ow]⟩

end Borders
