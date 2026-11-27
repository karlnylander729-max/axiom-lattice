"""Normative ethics cluster: act consequentialism and its classic objections.

Shares atom Cs (punishment justified by consequences) with punishment.
Run: uv run ethics.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ac", "Dm", "Fb", "Ri", "Cs")

AXIOMS = [
    Axiom("ACTCONS", "Act consequentialism is true.", "Ac", lambda w: w["Ac"]),
    Axiom("DEMAND", "Act consequentialism demands giving most things away.",
          "Ac → Dm", lambda w: not w["Ac"] or w["Dm"],
          sources="cf. Singer 1972; Kagan 1989",
          proof="lean/AuditEthics.lean: EthCore.DEMAND"),
    Axiom("NODEMAND", "Morality is not that demanding.", "¬Dm", lambda w: not w["Dm"]),
    Axiom("FOOTBRIDGE", "Act consequentialism allows pushing in the footbridge case.",
          "Ac → Fb", lambda w: not w["Ac"] or w["Fb"],
          proof="lean/AuditEthics.lean: EthCore.FOOTBRIDGE"),
    Axiom("NOPUSH", "Pushing in the footbridge case is wrong.", "¬Fb",
          lambda w: not w["Fb"]),
    Axiom("CONSTRAINTS", "Agent-relative constraints against harming exist.", "Ri",
          lambda w: w["Ri"]),
    Axiom("CONSTRFB", "Constraints against harming forbid pushing in the footbridge case.",
          "Ri → ¬Fb", lambda w: not w["Ri"] or not w["Fb"],
          proof="lean/AuditEthics.lean: EthCore.CONSTRFB"),
    Axiom("CONSTRNOTAC", "Constraints are incompatible with act consequentialism.",
          "Ri → ¬Ac", lambda w: not w["Ri"] or not w["Ac"],
          proof="lean/AuditEthics.lean: EthCore.CONSTRNOTAC"),
    Axiom("PUNCONS", "Act consequentialism justifies punishment by its consequences.",
          "Ac → Cs", lambda w: not w["Ac"] or w["Cs"],
          proof="lean/AuditEthics.lean: EthCore.PUNCONS"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "ACTCONS": "non-consequentialism (Kant, Ross)",
    "DEMAND": "act consequentialism is undemanding in practice",
    "NODEMAND": "morality is very demanding (Singer, Kagan)",
    "FOOTBRIDGE": "act consequentialism forbids pushing once side effects count",
    "NOPUSH": "pushing is permissible (Greene)",
    "CONSTRAINTS": "no agent-relative constraints",
    "CONSTRFB": "constraints that allow pushing",
    "CONSTRNOTAC": "constraints inside consequentialism (consequentializing: Portmore)",
    "PUNCONS": "consequentialism without consequentialist punishment",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
