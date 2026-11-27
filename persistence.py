"""Persistence cluster: endurance vs perdurance (temporary intrinsics).

Shares ETERNAL (atom Et) with time and atom Ib (fission: the original is
both) with personal identity. Run: uv run persistence.py
"""
import time_fatalism
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ETERNAL = next(a for a in time_fatalism.AXIOMS if a.id == "ETERNAL")

ATOMS = atoms("Tp", "Ch", "Et", "Ib", "Sc", "Pz")

AXIOMS = [
    Axiom("CHANGE", "Objects change their intrinsic properties (bent, then straight).",
          "Ch", lambda w: w["Ch"]),
    Axiom("TEMPINTR", "Intrinsic change needs temporal parts or presentism.",
          "Ch → Tp ∨ Pz", lambda w: not w["Ch"] or w["Tp"] or w["Pz"],
          sources="Lewis",
          proof="lean/AuditMetaphysics.lean: MetaAudit.TEMPINTR"),
    Axiom("PRESENTNOTETERNAL", "If only the present exists, the future is not as real as "
          "the present.", "Pz → ¬Et", lambda w: not w["Pz"] or not w["Et"],
          proof="lean/Metaphysics.lean: Time.PRESENTNOTETERNAL"),
    Axiom("ENDURANCE", "Objects are wholly present at each time they exist.", "¬Tp",
          lambda w: not w["Tp"]),
    ETERNAL,
    Axiom("OCCUPANCY", "If the original survives fission as both, it needs temporal "
          "parts.",
          "Ib → Tp", lambda w: not w["Ib"] or w["Tp"]),
    Axiom("GENUINECHANGE", "Change needs one object to have both properties.", "Ch → Sc",
          lambda w: not w["Ch"] or w["Sc"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.GENUINECHANGE"),
    Axiom("PARTSCHANGE", "If objects perdure, only their parts have the properties, so no single "
                         "object has both.", "Tp → ¬Sc",
          lambda w: not w["Tp"] or not w["Sc"],
          sources="Thomson, Haslanger",
          proof="lean/AuditMetaphysics.lean: MetaAudit.PARTSCHANGE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "CHANGE": "no intrinsic change",
    "TEMPINTR": "shapes are relations to times (Mellor; adverbialism: Haslanger)",
    "ENDURANCE": "perdurantism (Lewis, Sider)",
    "ETERNAL": "presentist endurantism (Merricks)",
    "PRESENTNOTETERNAL": "presentism with an equally real future",
    "OCCUPANCY": "the original is both, without temporal parts",
    "GENUINECHANGE": "change is difference between temporal parts (Lewis)",
    "PARTSCHANGE": "stage theory: the stage itself has both, via counterparts (Sider)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
