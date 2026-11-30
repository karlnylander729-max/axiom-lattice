"""Induction cluster: Hume's problem and explanatory inference.

Shares IBE (atom Ie) with science: the no-miracles argument is an
inference to the best explanation. Run: uv run induction.py
"""
import science
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

IBE = next(a for a in science.AXIOMS if a.id == "IBE")

ATOMS = atoms("Ij", "Nj", "Ie", "Qc")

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
    Axiom("CORROBORATION", "Passing hard tests gives a reason to prefer a theory to other "
          "theories, though no reason to believe it true.", "Qc", lambda w: w["Qc"],
          sources="Popper 1959; Popper 1972"),
    Axiom("PREFERNEEDSIND", "If induction is unjustified, passing hard tests gives no reason to "
          "prefer a theory to other theories.", "¬Ij → ¬Qc", lambda w: w["Ij"] or not w["Qc"],
          sources="Salmon 1981",
          proof="lean/AuditEpistemology.lean: AEKnow.PREFERNEEDSIND"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "INDUCTIONJ": "induction is not justified",
    "NEEDSNONCIRC": "induction needs no non-circular justification (rule-circular or reliabilist: "
                    "Braithwaite 1953; Van Cleve 1984; dissolution: P. F. Strawson 1952; "
                    "Goodman 1955)",
    "NOINDJUST": "a non-circular justification exists (a priori: BonJour 1998; pragmatic "
                 "vindication: Reichenbach 1938)",
    "IBEIND": "explanation without induction",
    "IBE": "inference to the best explanation is not a rational rule (van Fraassen 1989)",
    "CORROBORATION": "passing tests gives no reason to prefer a theory",
    "PREFERNEEDSIND": "a reason to prefer without induction",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. Popper drops IBE (no ampliative inference
# justifies belief) and keeps CORROBORATION, a reason to prefer the best-tested theory;
# Salmon 1981 objects that this preference needs induction (PREFERNEEDSIND).
CORES = {frozenset(k): v for k, v in [
    ({"INDUCTIONJ", "IBE", "CORROBORATION"}, "inductive skepticism: neither induction nor "
                                             "explanatory inference is justified (Hume 1739; "
                                             "Hume 1748)"),
    ({"INDUCTIONJ", "IBE", "PREFERNEEDSIND"}, "deductivism or falsificationism: science needs no "
                                              "inductive inference, only conjectures and tests "
                                              "(Popper 1959; Popper 1972)"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
