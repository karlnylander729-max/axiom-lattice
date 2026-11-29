"""Causation cluster: the exclusion principle vs difference-making, and preemption.

PRODUCTION (id kept) is the exclusion principle: causes compete, so a
sufficient cause leaves no causal work for another (Kim). It is not Hall's
production concept, on which both of two overdetermining causes produce the
effect. Mind imports it for Kim's exclusion argument.

DIFFMAKING (atom Cf) is simple counterfactual dependence (lean/Metaphysics.lean:
Causation.Cf), so PREEMPTFAIL is proved from that definition. Interventionist and
influence views keep "difference-making" in a richer sense and so reject PREEMPTFAIL
or PREEMPTION: they reject the simple definition.
Run: uv run causation.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Pr", "Cf", "Pe")

PRODUCTION = Axiom("PRODUCTION", "Causes compete: a sufficient cause leaves no causal work for "
                   "another (the exclusion principle).",
                   "Pr", lambda w: w["Pr"],
                   sources="Kim 1998; Kim 2005")

AXIOMS = [
    PRODUCTION,
    Axiom("DIFFMAKING", "Causation is difference-making.", "Cf",
          lambda w: w["Cf"],
          sources="Hume 1748 (second definition); the simple analysis is discussed in Lewis 1973"),
    Axiom("NOCOMPETE", "If causation is difference-making, sufficient causes need not compete.", "Cf → ¬Pr",
          lambda w: not w["Cf"] or not w["Pr"],
          sources="List & Menzies 2009; Yablo 1992",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOCOMPETE"),
    Axiom("PREEMPTION", "Preempting causes need not make a difference.", "Pe",
          lambda w: w["Pe"]),
    Axiom("PREEMPTFAIL", "So causation is not just difference-making.", "Pe → ¬Cf",
          lambda w: not w["Pe"] or not w["Cf"],
          proof="lean/Metaphysics.lean: Causation.PREEMPTFAIL"),
    # Proved from the simple definition: Cf reads difference-making as counterfactual dependence.
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PRODUCTION": "causes do not compete",
    "DIFFMAKING": "process theory: causation is a physical process, not difference-making "
                  "(Salmon 1984; Dowe 2000)",
    "NOCOMPETE": "difference-makers still compete",
    "PREEMPTION": "preemptors do make a difference (influence: Lewis 2000)",
    "PREEMPTFAIL": "difference-making, not simple dependence, survives preemption (Woodward, Hitchcock)",
}.items()}
NAME = namer(LABELS)

# Familiar difference-making views (the process theory is LABELS-named).
CORES = {frozenset(k): v for k, v in [
    ({"PREEMPTFAIL", "PRODUCTION"}, "interventionist difference-making: rejects the simple counterfactual "
                                    "definition (Woodward 2003; Hitchcock 2001)"),
    ({"PREEMPTION", "PRODUCTION"}, "causation as influence (Lewis 2000)"),
]}

# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    # Salmon 1984, Dowe 2000: two overdetermining processes both transmit a conserved
    # quantity, so both are causes; process theorists deny the exclusion principle.
    ({"DIFFMAKING"}, {"PRODUCTION"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
