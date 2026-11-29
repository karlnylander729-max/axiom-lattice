"""Induction cluster: Hume's problem and explanatory inference.

Shares IBE (atom Ie) with science: the no-miracles argument is an
inference to the best explanation. Run: uv run induction.py
"""
import science
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

IBE = next(a for a in science.AXIOMS if a.id == "IBE")

ATOMS = atoms("Ij", "Nj", "Ie")

AXIOMS = [
    Axiom("INDUCTIONJ", "Inductive inference is justified.", "Ij", lambda w: w["Ij"]),
    Axiom("NEEDSNONCIRC", "Induction is justified only if a non-circular justification "
          "exists.", "Ij → Nj", lambda w: not w["Ij"] or w["Nj"],
          proof="lean/AuditEpistemology.lean: AEKnow.NEEDSNONCIRC"),
    Axiom("NOINDJUST", "No non-circular justification of induction exists.", "¬Nj",
          lambda w: not w["Nj"],
          sources="Hume 1739"),
    Axiom("IBEIND", "If induction is unjustified, so is reliance on explanatory "
          "inference.", "¬Ij → ¬Ie", lambda w: w["Ij"] or not w["Ie"],
          proof="lean/AuditEpistemology.lean: AEKnow.IBEIND"),
    IBE,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "INDUCTIONJ": "induction is not justified",
    "NEEDSNONCIRC": "induction needs no non-circular justification (rule-circular or reliabilist: "
                    "Braithwaite 1953; Van Cleve 1984; dissolution: P. F. Strawson 1952)",
    "NOINDJUST": "an a priori justification exists (BonJour 1998)",
    "IBEIND": "explanation without induction",
    "IBE": "inference to the best explanation is not a rational rule (van Fraassen 1989)",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. Popper keeps IBE in the weak sense of a
# tentative preference for the best-tested explanation (see ENCODING_REVIEW.md).
CORES = {frozenset(k): v for k, v in [
    ({"INDUCTIONJ", "IBE"}, "inductive skepticism: neither induction nor explanatory inference "
                            "is justified (Hume 1739; Hume 1748)"),
    ({"INDUCTIONJ", "IBEIND"}, "deductivism or falsificationism: science needs no inductive "
                               "inference, only conjectures and tests (Popper 1959)"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
