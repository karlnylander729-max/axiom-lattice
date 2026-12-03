"""Aesthetics cluster: Hume's standard of taste vs faultless disagreement.

Shares NATONLY (atom Z) with the naturalism hub. Run: uv run aesthetics.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Af", "Bt", "Fd", "Z")

AXIOMS = [
    Axiom("BETTERTASTE", "Some judgments of taste are better than others (e.g. Milton over "
                         "Ogilby).",
          "Bt", lambda w: w["Bt"],
          sources="Hume 1757"),
    Axiom("BETTERFACT", "Better taste needs mind-independent aesthetic facts to be better about.", "Bt → Af",
          lambda w: not w["Bt"] or w["Af"],
          proof="lean/AuditScience.lean: SciMain.BETTERFACT"),
    Axiom("FAULTLESS", "All aesthetic disagreement is faultless.", "Fd",
          lambda w: w["Fd"]),
    Axiom("BETTERFAULT", "If some judgments of taste are better than others, then not all "
          "aesthetic disagreement is faultless: where a better and a worse judgment disagree, "
          "the worse side is at fault.", "Bt → ¬Fd",
          lambda w: not w["Bt"] or not w["Fd"],
          sources="Hume 1757; cf. Kölbel 2004",
          proof="lean/AuditScience.lean: SciMain.BETTERFAULT"),
    Axiom("FAULTNOFACT", "Faultless disagreement rules out mind-independent aesthetic facts.", "Fd → ¬Af",
          lambda w: not w["Fd"] or not w["Af"],
          proof="lean/AuditScience.lean: SciMain.FAULTNOFACT"),
    Axiom("AESTHNONNAT", "Aesthetic facts would not be natural facts.", "Af → Z",
          lambda w: not w["Af"] or w["Z"],
          proof="lean/AuditScience.lean: SciMain.AESTHNONNAT"),
    NATONLY,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "BETTERTASTE": "no taste is better (subjectivism; relativism: Kölbel 2004)",
    "BETTERFACT": "better taste without mind-independent facts (ideal critics: Hume 1757)",
    "FAULTLESS": "some aesthetic disagreement involves fault (realism: Zangwill)",
    "BETTERFAULT": "better taste, yet faultless disagreement (relative standards)",
    "FAULTNOFACT": "faultless disagreement with mind-independent facts",
    "AESTHNONNAT": "aesthetic naturalism",
    "NATONLY": "non-naturalist",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop: the ideal-critic view and realism, then what
# aesthetic facts are.
CORES = {frozenset(k): v for k, v in [
    ({"BETTERFACT", "FAULTLESS"}, "the ideal-critic view: better taste without mind-independent "
                                  "facts (Hume 1757)"),
    ({"FAULTLESS"}, "aesthetic realism (Zangwill 2001)"),
    ({"AESTHNONNAT"}, "aesthetic naturalism"),
    ({"NATONLY"}, "non-naturalism (Moore 1903)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
