"""Lucas-Penrose cluster: does Gödel's theorem show minds are not machines?

The step from functionalism to the Gödel argument has two links: functionalism
makes our reasoning the output of a formal system (FUNCCOMP: Fn → Oa), and
that system is consistent (CONSISTENTREASON: Oa → Mc). Each link is a
separate reply: non-computable functionalism drops the first, the
inconsistency reply (Turing 1950) the second.

Shares FUNCTIONALISM (atom Fn) with machine minds. Run: uv run lucas_penrose.py
"""
import machine_minds
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

FUNCTIONALISM = next(a for a in machine_minds.AXIOMS if a.id == "FUNCTIONALISM")

ATOMS = atoms("Mc", "Oa", "Gs", "Fn", "Ud")

AXIOMS = [
    Axiom("KNOWOWNGODEL", "We can know that our own Gödel sentence is true.",
          "Gs", lambda w: w["Gs"],
          sources="Lucas 1961; Penrose 1989"),
    Axiom("SYSTEMNOGODEL", "A consistent formal system cannot prove its own Gödel sentence, so "
          "if we are one, we cannot know it.", "Mc → ¬Gs",
          lambda w: not w["Mc"] or not w["Gs"],
          proof="lean/AuditMind.lean: MindAudit.SYSTEMNOGODEL"),
    Axiom("FUNCCOMP", "If functionalism is true, human mathematical reasoning is the output of "
          "some formal system.",
          "Fn → Oa", lambda w: not w["Fn"] or w["Oa"],
          sources="Lucas 1961; Penrose 1989",
          proof="lean/AuditMind.lean: MindAudit.FUNCCOMP"),
    Axiom("CONSISTENTREASON", "If human mathematical reasoning is the output of some formal "
          "system, that system is consistent.",
          "Oa → Mc", lambda w: not w["Oa"] or w["Mc"],
          sources="Lucas 1961; denied by Turing 1950",
          proof="lean/AuditMind.lean: MindAudit.CONSISTENTREASON"),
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
    "FUNCCOMP": "functionalism without computationalism: functional roles realized in a way no "
                "formal system captures",
    "CONSISTENTREASON": "we are an inconsistent formal system (Turing 1950)",
    "FUNCTIONALISM": "mental states are not functional roles",
    "UNDECIDABLEIFSYS": "machines need not face undecidable truths",
    "NOIGNORABIMUS": "absolutely undecidable truths exist",
}.items()}
NAME = namer(LABELS)
# Named view, keyed by the axioms it drops.
CORES = {frozenset(k): v for k, v in [
    ({"KNOWOWNGODEL", "NOIGNORABIMUS"}, "mechanism (Putnam 1960; Benacerraf 1967)"),
    # Keeping the Gödel premises while dropping functionalism forces this; Searle-style
    # anti-functionalists who keep mechanism drop a Gödel premise instead.
    ({"FUNCTIONALISM"}, "human mathematical reasoning is the output of no formal system (Lucas 1961; "
                        "Penrose 1989)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
