"""Extended mind cluster: Otto's notebook. Encodes the parity argument
(through functionalism), the coupling argument, and the mark-of-the-
cognitive reply from non-derived content; dropping the coupling bridge is
the coupling-constitution objection.

Shares FUNCTIONALISM (atom Fn) with machine_minds.
Run: uv run extended_mind.py
"""
import machine_minds
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

FUNCTIONALISM = next(a for a in machine_minds.AXIOMS if a.id == "FUNCTIONALISM")

ATOMS = atoms("Om", "Xm", "Fn", "Kq", "Ng", "Nn")

AXIOMS = [
    Axiom("OTTO", "Otto's notebook plays the same role in guiding his behaviour as biological "
          "memory plays in other people.", "Om", lambda w: w["Om"],
          sources="Clark & Chalmers 1998"),
    FUNCTIONALISM,
    Axiom("FUNCTIONALPARITY", "If mental states are functional roles, Otto's notebook entries, "
          "which play the role of memory, are part of his beliefs (the parity principle).", "Fn ∧ Om → Xm",
          lambda w: not (w["Fn"] and w["Om"]) or w["Xm"],
          sources="Clark & Chalmers 1998; Sprevak 2009",
          proof="lean/AuditMind.lean: MindAudit.FUNCTIONALPARITY"),
    Axiom("COUPLED", "Otto's notebook is coupled with his brain in a reliable way: always "
          "available, consulted at once and automatically trusted.", "Kq", lambda w: w["Kq"],
          sources="Clark & Chalmers 1998"),
    Axiom("COUPLINGCONSTITUTES", "A resource so coupled with the brain is part of the cognitive "
          "system: so Otto's notebook entries are part of his beliefs.", "Kq → Xm", lambda w: not w["Kq"] or w["Xm"],
          sources="Clark & Chalmers 1998; denied by Adams & Aizawa 2001",
          proof="lean/AuditMind.lean: MindAudit.COUPLINGCONSTITUTES"),
    Axiom("NONDERIVED", "Every cognitive state has non-derived content.", "Ng",
          lambda w: w["Ng"],
          sources="Adams & Aizawa 2001"),
    Axiom("NOTEBOOKDERIVED", "The marks in a notebook have only derived content, which comes from "
          "conventions.", "Nn", lambda w: w["Nn"],
          sources="Adams & Aizawa 2001"),
    Axiom("MARKOFCOGNITIVE", "If so, the notebook's entries are not part of any belief.",
          "Ng ∧ Nn → ¬Xm", lambda w: not (w["Ng"] and w["Nn"]) or not w["Xm"],
          sources="Adams & Aizawa 2001",
          proof="lean/AuditMind.lean: MindAudit.MARKOFCOGNITIVE"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"NONDERIVED"}): "extended mind: some cognitive states have only derived content",
    frozenset({"NOTEBOOKDERIVED"}): "extended mind: the notebook's content is not merely derived",
    frozenset({"MARKOFCOGNITIVE"}): "extended mind: the whole system's belief has non-derived "
                                    "content though its parts do not (Clark 2005)",
    frozenset({"OTTO"}): "no extended mind: the notebook does not play the role of memory "
                         "(Rupert 2004)",
    frozenset({"FUNCTIONALPARITY"}): "no extended mind: a like role is not enough for a like state",
    frozenset({"FUNCTIONALISM"}): "no extended mind, and no functionalism",
}
MODIFIERS = {
    "COUPLED": "the notebook is not reliably coupled",
    "COUPLINGCONSTITUTES": "coupling is not constitution (coupling-constitution objection: Adams "
                           "& Aizawa 2001)",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop.
CORES = {frozenset(k): v for k, v in [
    ({"OTTO"}, "embedded cognition (Rupert 2004)"),
    ({"COUPLINGCONSTITUTES"}, "coupling is not constitution (Adams & Aizawa 2001)"),
    ({"COUPLINGCONSTITUTES", "FUNCTIONALPARITY"},
     "coupling is not constitution, and a like role is not enough for a like state "
     "(Adams & Aizawa 2001; Adams & Aizawa 2008)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
