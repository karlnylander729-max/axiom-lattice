"""Causation cluster: production vs difference-making, and preemption.

Mind imports PRODUCTION: Kim's exclusion argument assumes that a
sufficient physical cause leaves no causal work for another cause.
Run: uv run causation.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Pr", "Cf", "Pe")

PRODUCTION = Axiom("PRODUCTION", "A sufficient cause leaves no causal work for another.",
                   "Pr", lambda w: w["Pr"])

AXIOMS = [
    PRODUCTION,
    Axiom("DIFFMAKING", "Causation is difference-making.", "Cf",
          lambda w: w["Cf"],
          sources="Lewis, Woodward"),
    Axiom("NOCOMPETE", "If causation is difference-making, sufficient causes need not compete.", "Cf → ¬Pr",
          lambda w: not w["Cf"] or not w["Pr"],
          sources="List & Menzies 2009; Yablo 1992",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOCOMPETE"),
    Axiom("PREEMPTION", "Preempting causes need not make a difference.", "Pe",
          lambda w: w["Pe"]),
    Axiom("PREEMPTFAIL", "So causation is not just difference-making.", "Pe → ¬Cf",
          lambda w: not w["Pe"] or not w["Cf"],
          proof="lean/Metaphysics.lean: Causation.PREEMPTFAIL"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PRODUCTION": "causes do not compete",
    "DIFFMAKING": "causation is production (process theories: Salmon, Dowe)",
    "NOCOMPETE": "difference-makers still compete",
    "PREEMPTION": "preemptors do make a difference (influence: Lewis 2000)",
    "PREEMPTFAIL": "difference-making survives preemption (Woodward, Hitchcock)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
