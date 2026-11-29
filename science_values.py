"""Values in science cluster: value-free, value-laden, or either? Encodes
the argument from inductive risk, the reply that scientists only assign
probabilities, pure research, and the toxicology case.

No shared atoms. Run: uv run science_values.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ha", "Pu", "Lv", "Vl", "Tz")

AXIOMS = [
    Axiom("ACCEPTANCE", "Scientists, as scientists, accept or reject hypotheses.", "Ha",
          lambda w: w["Ha"],
          sources="Rudner 1953; denied by Jeffrey 1956"),
    Axiom("ALLRISKY", "Every hypothesis, if wrongly accepted, could do practical harm.", "¬Pu",
          lambda w: not w["Pu"],
          sources="Rudner 1953"),
    Axiom("PURERESEARCH", "Some hypotheses, e.g. in pure research, would do no practical harm if "
          "wrongly accepted.", "Pu", lambda w: w["Pu"],
          sources="Hempel 1965"),
    Axiom("INDUCTIVERISK", "If scientists accept hypotheses, and every wrong acceptance could do "
          "harm, then how much evidence is enough always depends on how bad the harm would be: "
          "non-epistemic values properly affect every acceptance.", "Ha ∧ ¬Pu → Lv",
          lambda w: not w["Ha"] or w["Pu"] or w["Lv"],
          sources="Rudner 1953; Douglas 2000; Douglas 2009",
          proof="lean/AuditScience.lean: SciValues.INDUCTIVERISK"),
    Axiom("PUREFREE", "Where a wrong acceptance would do no harm, non-epistemic values need not "
          "affect every acceptance.", "Pu → ¬Lv", lambda w: not w["Pu"] or not w["Lv"],
          proof="lean/AuditScience.lean: SciValues.PUREFREE"),
    Axiom("EVERYSOME", "If non-epistemic values properly affect every acceptance, they properly "
          "affect some.", "Lv → Vl", lambda w: not w["Lv"] or w["Vl"],
          proof="lean/Reasons.lean: Values.EVERYSOME"),
    Axiom("TOXICOLOGY", "In toxicology, how much evidence is enough to call a chemical safe "
          "depends on how bad it would be to call it safe wrongly.", "Tz", lambda w: w["Tz"],
          sources="Douglas 2000"),
    Axiom("TOXICLADEN", "If so, non-epistemic values properly affect the acceptance of some "
          "hypotheses.", "Tz → Vl", lambda w: not w["Tz"] or w["Vl"],
          proof="lean/AuditScience.lean: SciValues.TOXICLADEN"),
    Axiom("VALUEFREEIDEAL", "Non-epistemic values ought never to affect which hypotheses "
          "scientists accept.", "¬Vl", lambda w: not w["Vl"],
          sources="Lacey 1999; Betz 2013"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"VALUEFREEIDEAL", "PURERESEARCH"}): "necessarily value-laden: inductive risk "
                                                   "reaches every hypothesis (Rudner 1953)",
    frozenset({"VALUEFREEIDEAL", "ALLRISKY"}): "can be either: values enter where error does "
                                               "harm, and not in pure research (Douglas 2009)",
    frozenset({"ALLRISKY"}): "value-free: neither pure nor applied science needs such values",
    frozenset({"PURERESEARCH", "ACCEPTANCE"}): "value-free: scientists only assign probabilities "
                                               "(Jeffrey 1956)",
    frozenset({"PURERESEARCH", "INDUCTIVERISK"}): "value-free: the harm of error does not bear "
                                                  "on acceptance",
    frozenset({"PURERESEARCH", "EVERYSOME"}): "value-free, by denying that every implies some",
}
MODIFIERS = {
    "TOXICOLOGY": "evidence thresholds in toxicology are fixed by convention",
    "TOXICLADEN": "costs fix a policy, not an acceptance",
}
NAME = namer(LABELS, MODIFIERS)
# Named value-free views, keyed by the axioms they drop. Both read the toxicology case as a
# policy choice (TOXICLADEN dropped), not as an acceptance.
CORES = {frozenset(k): v for k, v in [
    ({"ACCEPTANCE", "PURERESEARCH", "TOXICLADEN"},
     "the value-free ideal: scientists give probabilities, and others choose what to do "
     "(Jeffrey 1956)"),
    ({"INDUCTIVERISK", "PURERESEARCH", "TOXICLADEN"},
     "the value-free ideal: only epistemic standards fix how much evidence is enough (Levi 1960; Betz 2013)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
