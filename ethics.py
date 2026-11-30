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
    "ACTCONS": "act consequentialism is false (non-consequentialism: Kant 1785; Ross 1930; rule consequentialism: Hooker 2000)",
    "DEMAND": "act consequentialism is undemanding in practice",
    "NODEMAND": "morality is very demanding (Singer 1972; Kagan 1989)",
    "FOOTBRIDGE": "act consequentialism forbids pushing",
    "NOPUSH": "pushing is permissible (Greene 2013)",
    "CONSTRAINTS": "no agent-relative constraints",
    "CONSTRFB": "constraints that allow pushing",
    "CONSTRNOTAC": "constraints inside consequentialism (consequentializing: Portmore 2011)",
    "PUNCONS": "consequentialism without consequentialist punishment",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
# Act consequentialism forbids pushing for one of two reasons: its side effects are bad
# (no constraints), or constraints sit inside the ranking of outcomes (consequentializing).
# SIDE: how demanding morality is, which every act-consequentialist position must answer.
CORES = {frozenset(k): v for k, v in [
    # Sidgwick and Smart predate the footbridge case: their act consequentialism implies the
    # verdict, but they did not state it, so they are "see".
    ({"CONSTRAINTS", "NOPUSH"}, "act consequentialism: pushing is permissible (Greene 2013; see "
     "Sidgwick 1907; see Smart 1973)"),
    # Rule consequentialism (Hooker 2000) also rejects act consequentialism, accepts
    # constraints and forbids pushing: it lands on this drop set too.
    ({"ACTCONS"}, "act consequentialism is false (non-consequentialism: Kant 1785; Ross 1930; "
                  "rule consequentialism: Hooker 2000)"),
    ({"CONSTRAINTS", "FOOTBRIDGE"}, "act consequentialism: pushing is wrong once its side "
     "effects count"),
    ({"CONSTRNOTAC", "FOOTBRIDGE"}, "consequentializing: constraints inside the ranking of "
     "outcomes forbid pushing (Portmore 2011)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"NODEMAND"}, "morality is very demanding (Singer 1972; Kagan 1989)"),
    ({"DEMAND"}, "act consequentialism is undemanding in practice"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
