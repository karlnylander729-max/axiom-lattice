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
          sources="Lewis 1986",
          proof="lean/AuditMetaphysics.lean: MetaAudit.TEMPINTR"),
    Axiom("PRESENTNOTETERNAL", "If only the present exists, the future is not as real as "
          "the present.", "Pz → ¬Et", lambda w: not w["Pz"] or not w["Et"],
          proof="lean/Metaphysics.lean: Time.PRESENTNOTETERNAL"),
    Axiom("ENDURANCE", "Objects are wholly present at each time they exist.", "¬Tp",
          lambda w: not w["Tp"]),
    ETERNAL,
    Axiom("OCCUPANCY", "If, in fission, the original is identical to both later people, "
          "objects persist by having temporal parts.",
          "Ib → Tp", lambda w: not w["Ib"] or w["Tp"]),
    Axiom("GENUINECHANGE", 'If objects change their intrinsic properties, change needs one single object to have incompatible properties at different times.', "Ch → Sc",
          lambda w: not w["Ch"] or w["Sc"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.GENUINECHANGE"),
    Axiom("PARTSCHANGE", 'If objects persist by having temporal parts, change does not need one single object to have incompatible properties at different times.', "Tp → ¬Sc",
          lambda w: not w["Tp"] or not w["Sc"],
          sources="Thomson 1983; Haslanger 1989",
          proof="lean/AuditMetaphysics.lean: MetaAudit.PARTSCHANGE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "CHANGE": "no intrinsic change",
    "TEMPINTR": "temporary intrinsics relativized to times (relationalism: Mellor 1981; van Inwagen 1990; "
                "adverbialism: Johnston 1987; Lowe 1988; Haslanger 1989)",
    "ENDURANCE": "objects have temporal parts",
    "ETERNAL": "the future is not as real as the present",
    "OCCUPANCY": "the original is both, without temporal parts",
    "GENUINECHANGE": "change is difference between temporal parts",
    "PARTSCHANGE": "change through stages that have counterparts at other times",
}.items()}
# Dropping PRESENTNOTETERNAL rejects a claim proven from the meaning of presentism: the
# position is labelled but never named.
NAME = namer({**LABELS, frozenset({"PRESENTNOTETERNAL"}):
              "only the present exists, yet the future is as real as the present"})

# Familiar views, in textbook order.
CORES = {frozenset(k): v for k, v in [
    # Keeping endurance and the temporary-intrinsics premise forces presentism on this drop.
    ({"ETERNAL"}, "presentist endurantism (Merricks 1999)"),
    ({"ENDURANCE", "GENUINECHANGE"}, "perdurantism (worm theory) (Lewis 1986; Heller 1990)"),
    ({"ENDURANCE", "PARTSCHANGE"}, "stage theory (Sider 1996; Sider 2001; Hawley 2001)"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
