"""Lucas-Penrose cluster: does Gödel's theorem show minds are not machines?

Shares FUNCTIONALISM (atom Fn) with machine minds. Run: uv run lucas_penrose.py
"""
import machine_minds
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

FUNCTIONALISM = next(a for a in machine_minds.AXIOMS if a.id == "FUNCTIONALISM")

ATOMS = atoms("Mc", "Gs", "Fn", "Ud")

AXIOMS = [
    Axiom("KNOWOWNGODEL", "We can know that our own Gödel sentence is true.",
          "Gs", lambda w: w["Gs"],
          sources="Lucas 1961; Penrose 1989"),
    Axiom("SYSTEMNOGODEL", "A consistent formal system cannot prove its own Gödel sentence, so "
          "if we are one, we cannot know it.", "Mc → ¬Gs",
          lambda w: not w["Mc"] or not w["Gs"],
          proof="lean/AuditMind.lean: MindAudit.SYSTEMNOGODEL"),
    Axiom("FUNCCOMP", "If functionalism is true, our reasoning is a consistent formal "
          "system (contested: functional roles might be realized non-computably, and our "
          "reasoning might be inconsistent).",
          "Fn → Mc", lambda w: not w["Fn"] or w["Mc"],
          proof="lean/AuditMind.lean: MindAudit.FUNCCOMP"),
    FUNCTIONALISM,
    Axiom("UNDECIDABLEIFSYS", "If our reasoning is a consistent formal system, some truths are "
          "absolutely undecidable for us.", "Mc → Ud",
          lambda w: not w["Mc"] or w["Ud"], sources="Gödel 1951",
          proof="lean/AuditMind.lean: MindAudit.UNDECIDABLEIFSYS"),
    Axiom("NOIGNORABIMUS", "No mathematical truth is absolutely undecidable.",
          "¬Ud", lambda w: not w["Ud"],
          sources="Hilbert 1900"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "KNOWOWNGODEL": "we cannot know our own consistency (Putnam; Benacerraf 1967)",
    "SYSTEMNOGODEL": "knowing is not proving",
    "FUNCCOMP": "functionalism without computationalism, or we are inconsistent (Turing 1950)",
    "FUNCTIONALISM": "the mind is not a machine (Lucas 1961; Penrose 1989)",
    "UNDECIDABLEIFSYS": "machines need not face undecidable truths",
    "NOIGNORABIMUS": "absolutely undecidable truths exist",
}.items()}
NAME = namer(LABELS)
# Named view, keyed by the axioms it drops.
CORES = {frozenset(k): v for k, v in [
    ({"KNOWOWNGODEL", "NOIGNORABIMUS"}, "mechanism (Putnam 1960; Benacerraf 1967)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
