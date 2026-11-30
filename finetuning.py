"""Fine-tuning cluster: design, multiverse, or brute fact.

Shares GODNONNAT and NATONLY (atoms Y, Z) with theology and the
naturalism hub. Run: uv run finetuning.py
"""
import theology
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

GODNONNAT = next(a for a in theology.AXIOMS if a.id == "GODNONNAT")

ATOMS = atoms("Ft", "Dg", "Mv", "Y", "Z")

AXIOMS = [
    Axiom("FINETUNED", "The constants are fine-tuned for life.", "Ft", lambda w: w["Ft"]),
    Axiom("EXPLAIN", "Fine-tuning needs design or a physical multiverse to explain it.",
          "Ft → Dg ∨ Mv", lambda w: not w["Ft"] or w["Dg"] or w["Mv"],
          proof="lean/AuditTheology.lean: TheoGod.EXPLAIN"),
    Axiom("NOMULTIVERSE", "There is no physical multiverse: no many universes in which the "
          "physical constants differ.", "¬Mv", lambda w: not w["Mv"]),
    Axiom("DESIGNGOD", 'If the universe was designed, God exists.', "Dg → Y",
          lambda w: not w["Dg"] or w["Y"],
          sources="denied by Hume 1779, Dialogues V, XI (Philo)",
          proof="lean/AuditTheology.lean: TheoGod.DESIGNGOD"),
    GODNONNAT,
    NATONLY,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "FINETUNED": "no real fine-tuning (Stenger 2011; McGrew, McGrew & Vestrup 2001)",
    "EXPLAIN": "fine-tuning needs no further explanation: a brute fact, or observation selection "
               "(Sober 2003)",
    "NOMULTIVERSE": "multiverse explanation (Carter 1974; Rees 1999)",
    "DESIGNGOD": "designer that is not God (Hume 1779; see Bostrom 2003)",
    "GODNONNAT": "naturalistic theism",
    "NATONLY": "design argument (Swinburne 2004; Collins 2009)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
