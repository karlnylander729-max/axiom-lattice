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
          sources="Hume"),
    Axiom("IBEIND", "If induction is unjustified, so is reliance on explanatory "
          "inference.", "¬Ij → ¬Ie", lambda w: w["Ij"] or not w["Ie"],
          proof="lean/AuditEpistemology.lean: AEKnow.IBEIND"),
    IBE,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "INDUCTIONJ": "inductive skepticism (Hume)",
    "NEEDSNONCIRC": "reliabilist justification of induction (Braithwaite, van Cleve)",
    "NOINDJUST": "an a priori justification exists (BonJour 1998)",
    "IBEIND": "explanation without induction",
    "IBE": "inference to the best explanation is not a rational rule (van Fraassen 1989)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
