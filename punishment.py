"""Punishment and desert cluster: links free will and moral luck to legal
philosophy.

Shares atoms R (responsibility) and S (source freedom) with free will.
Run: uv run punishment.py
"""
import moral_luck
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

CONTROLP = next(a for a in moral_luck.AXIOMS if a.id == "CONTROLP")

ATOMS = atoms("Pn", "Rt", "Cs", "De", "Pi", "R", "S", "Pc", "Cp")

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
    Axiom("SCAPEGOAT", "Consequentialist grounds sometimes justify punishing the innocent.",
          "Cs → Pi", lambda w: not w["Cs"] or w["Pi"],
          proof="lean/AuditEthics.lean: EthCore.SCAPEGOAT"),
    Axiom("NOSCAPEGOAT", "Punishing the innocent is never justified.", "¬Pi",
          lambda w: not w["Pi"]),
    Axiom("NOMEANS", 'If punishment is justified by its consequences, it is also justified by retribution.',
          "Cs → Rt", lambda w: not w["Cs"] or w["Rt"],
          sources="Kant 1785; Kant 1797",
          proof="lean/AuditEthics.lean: EthCore.NOMEANS"),
    Axiom("HARSHER", "Completed crimes deserve more punishment than failed attempts.", "Pc",
          lambda w: w["Pc"]),
    Axiom("CONTROLDESERT", 'If we are responsible only for what is under our control and punishment is justified by retribution, completed crimes do not deserve more punishment than failed attempts.', "Cp ∧ Rt → ¬Pc",
          lambda w: not (w["Cp"] and w["Rt"]) or not w["Pc"],
          proof="lean/AuditEthics.lean: EthCore.CONTROLDESERT"),
    CONTROLP,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PUNISH": "no punishment is justified; quarantine instead (Pereboom 2001; Caruso 2021)",
    "GROUNDS": "other justifications (expressive, restorative)",
    "RETDESERT": "retribution without basic desert",
    "DESERTREQ": "desert without source freedom (compatibilist desert)",
    "SCAPEGOAT": "consequentialism that never scapegoats",
    "NOSCAPEGOAT": "scapegoating is sometimes justified",
    "NOMEANS": "deterrence is permissible",
    "HARSHER": "attempts deserve as much as completions (Alexander & Ferzan 2009)",
    "CONTROLP": "reject the control principle (Williams 1976; M. Moore 1994)",
    "CONTROLDESERT": "retributive desert can differ between attempt and success even if "
                     "responsibility tracks only control",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. A tuple: several views held with one drop set.
CORES = {frozenset(k): v for k, v in [
    ({"NOMEANS", "NOSCAPEGOAT"}, "act-consequentialist deterrence (Bentham 1789)"),
    ({"NOMEANS", "SCAPEGOAT"}, ("rule-consequentialist deterrence (Rawls 1955)",
                                "mixed theory: deterrence as the aim, only the guilty punished (Hart 1968)")),
]}
# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"PUNISH"}, {"HARSHER"}),  # no basic desert, so no desert of more punishment for success
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
