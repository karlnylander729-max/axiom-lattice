"""Punishment and desert cluster: links free will and moral luck to legal
philosophy.

Shares atoms R (responsibility) and S (source freedom) with free will.
HARSHER (Pc) is free of desert, so a consequentialist can keep it; the
retributive step to equal punishment is CONTROLDESERT. Lt (retribution in
distribution) separates the mixed theory, which limits a consequentialist
practice by retribution, from rule consequentialism, which needs no such
limit. Run: uv run punishment.py
"""
import moral_luck
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

CONTROLP = next(a for a in moral_luck.AXIOMS if a.id == "CONTROLP")

ATOMS = atoms("Pn", "Rt", "Cs", "De", "Pi", "R", "S", "Pc", "Cp", "Lt")

AXIOMS = [
    Axiom("PUNISH", "Punishment is sometimes justified.", "Pn", lambda w: w["Pn"]),
    Axiom("GROUNDS", "Punishment needs retributive or consequentialist grounds.",
          "Pn → Rt ∨ Cs", lambda w: not w["Pn"] or w["Rt"] or w["Cs"],
          proof="lean/AuditEthics.lean: EthCore.GROUNDS"),
    Axiom("RETDESERT", "Retribution needs basic desert.", "Rt → De",
          lambda w: not w["Rt"] or w["De"],
          proof="lean/AuditEthics.lean: EthCore.RETDESERT"),
    Axiom("DESERTREQ", "Basic desert needs responsibility and source freedom.",
          "De → R ∧ S", lambda w: not w["De"] or (w["R"] and w["S"]),
          proof="lean/AuditEthics.lean: EthCore.DESERTREQ"),
    Axiom("SCAPEGOAT", "If punishment is justified by its consequences and no principle of "
          "retribution limits it to the guilty, punishing the innocent is sometimes justified.",
          "Cs ∧ ¬Lt → Pi", lambda w: not (w["Cs"] and not w["Lt"]) or w["Pi"],
          proof="lean/AuditEthics.lean: EthCore.SCAPEGOAT"),
    Axiom("NORETLIMIT", "If punishment is justified by its consequences, no principle of "
          "retribution that does not rest on consequences limits it to the guilty.",
          "Cs → ¬Lt", lambda w: not w["Cs"] or not w["Lt"],
          proof="lean/AuditEthics.lean: EthCore.NORETLIMIT"),
    Axiom("NOSCAPEGOAT", "Punishing the innocent is never justified.", "¬Pi",
          lambda w: not w["Pi"]),
    Axiom("NOMEANS", "Punishment may be justified by its consequences only if it is also justified "
          "by retribution: one may punish someone for the good it does only if that person "
          "deserves it.",
          "Cs → Rt", lambda w: not w["Cs"] or w["Rt"],
          sources="Kant 1785; Kant 1797",
          proof="lean/AuditEthics.lean: EthCore.NOMEANS"),
    Axiom("HARSHER", "Completed crimes ought to be punished more than failed attempts.", "Pc",
          lambda w: w["Pc"]),
    Axiom("CONTROLDESERT", 'If we are responsible only for what is under our control and punishment is justified by retribution, completed crimes ought not to be punished more than failed attempts.', "Cp ∧ Rt → ¬Pc",
          lambda w: not (w["Cp"] and w["Rt"]) or not w["Pc"],
          proof="lean/AuditEthics.lean: EthCore.CONTROLDESERT"),
    CONTROLP,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PUNISH": "no punishment is justified (e.g. quarantine: Pereboom 2001; Caruso 2021; restitution: "
              "Boonin 2008)",
    "GROUNDS": "other justifications (expressive: Feinberg 1965; restorative)",
    "RETDESERT": "retribution without basic desert",
    "DESERTREQ": "desert without source freedom (compatibilist desert)",
    "SCAPEGOAT": "consequentialism that never scapegoats",
    "NOSCAPEGOAT": "scapegoating is sometimes justified",
    "NOMEANS": "deterrence is permissible",
    "NORETLIMIT": "consequences justify punishment, but retribution limits it to the guilty",
    "HARSHER": "attempts ought to be punished as much as completions (Alexander & Ferzan 2009)",
    "CONTROLP": "reject the control principle (Williams 1976; M. Moore 1994)",
    "CONTROLDESERT": "retribution can punish success more than attempt even if "
                     "responsibility tracks only control",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. A tuple: several views held with one drop set.
CORES = {frozenset(k): v for k, v in [
    # Pure retributivism that lets results count: completed crimes deserve more (Kant 1797,
    # Rechtslehre, introduction: the bad results of a wrongful act can be imputed; Moore 1997, ch. 5).
    ({"CONTROLP"}, "retributivism: outcomes affect desert (Kant 1797; M. Moore 1997)"),
    ({"NOMEANS", "NOSCAPEGOAT"}, "act-consequentialist deterrence (Bentham 1789)"),
    ({"NOMEANS", "SCAPEGOAT"}, "rule-consequentialist deterrence (Rawls 1955)"),
    ({"NOMEANS", "NORETLIMIT"}, "mixed theory: deterrence as the aim, retribution limits "
                                "punishment to the guilty (Hart 1968)"),
]}
# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"PUNISH"}, {"HARSHER"}),  # no punishment is justified, so none more for success
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
