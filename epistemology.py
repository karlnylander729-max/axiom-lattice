"""Epistemology cluster: skepticism and epistemic normativity.

Shares NATONLY (atom Z) and atom T (mind-independent moral facts) with
metaethics, via the companions-in-guilt argument. Run: uv run epistemology.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Kw", "X", "W", "T", "Z")

AXIOMS = [
    Axiom("EXTKNOW", "We know we have hands.", "Kw", lambda w: w["Kw"]),
    Axiom("KCLOSURE", 'If we know ordinary facts about the external world, we know we are not brains in vats.', "Kw → X",
          lambda w: not w["Kw"] or w["X"],
          proof="lean/AuditEpistemology.lean: AEKnow.KCLOSURE"),
    Axiom("NOBIV", "We do not know we are not brains in vats.", "¬X",
          lambda w: not w["X"]),
    Axiom("EPISTREAL", "Epistemic reasons exist (denying them undermines itself).", "W",
          lambda w: w["W"]),
    Axiom("PARITY", "No moral facts means no epistemic reasons (companions in guilt).",
          "¬T → ¬W", lambda w: w["T"] or not w["W"],
          proof="lean/AuditEpistemology.lean: AEParity.PARITY"),
    Axiom("EPNONNAT", "Epistemic reasons are not natural facts.", "W → Z",
          lambda w: not w["W"] or w["Z"],
          proof="lean/AuditEpistemology.lean: AEParity.EPNONNAT"),
    NATONLY,
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"EXTKNOW"}): "external-world skepticism",
    frozenset({"KCLOSURE"}): "closure denial (Dretske, Nozick)",
    frozenset({"NOBIV"}): "common-sense knowledge answers the skeptic (Moore, Pryor)",
}
MODIFIERS = {
    "EPISTREAL": "epistemic nihilism",
    "PARITY": "moral and epistemic facts come apart",
    "EPNONNAT": "naturalized epistemology (Quine, Kornblith)",
    "NATONLY": "epistemic non-naturalism (Cuneo)",
}
NAME = namer(LABELS, MODIFIERS)
# Named views: one per answer to skepticism, one per answer on epistemic reasons.
CORES = {frozenset(k): v for k, v in [
    ({"EXTKNOW"}, "external-world skepticism (Unger 1975; see Stroud 1984)"),
    ({"KCLOSURE"}, "closure denial (Dretske 1970; Nozick 1981)"),
    ({"NOBIV"}, "common-sense knowledge answers the skeptic (Moore 1939; Pryor 2000)"),
    ({"EPISTREAL"}, "epistemic error theory (Olson 2014; Streumer 2017)"),
    ({"EPNONNAT"}, "epistemic naturalism (Quine 1969; Kornblith 2002)"),
    ({"NATONLY"}, "epistemic non-naturalism (Cuneo 2007)"),
]}
# A rival answer with the same drop: the atlas cannot encode a shift of context, so
# contextualism shows as an also line on the common-sense rows.
ALSO = {frozenset({"NOBIV"}): ("contextualism: in ordinary contexts we know we are not brains "
                               "in vats (DeRose 1995; Lewis 1996)",)}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
