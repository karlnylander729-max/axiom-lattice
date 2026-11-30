"""Spacetime cluster: substantivalism against relationism. Encodes the
rotating bucket, the shift argument from sufficient reason and the hole
argument (a smooth rearrangement of material things over spacetime points).

Imports PSR (atom Pd) from sufficient reason: the static shift argument
rests on it. Run: uv run spacetime.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster
from sufficient_reason import PSR

ATOMS = atoms("Ss", "Rw", "Hh", "Gy", "Pd")

AXIOMS = [
    Axiom("ABSOLUTEROTATION", "Whether an object rotates does not depend only on its relations "
          "to other material things: the water in a spinning bucket curves when it rotates, not when "
          "it moves relative to the bucket; and two globes joined by a cord show tension when they "
          "rotate, even in otherwise empty space.", "Rw", lambda w: w["Rw"],
          sources="Newton 1687, Scholium; Clarke 1717"),
    Axiom("BUCKET", "If so, spacetime is a substance: relations among material things cannot "
          "fix which objects rotate.", "Rw → Ss", lambda w: not w["Rw"] or w["Ss"],
          sources="Newton 1687, Scholium; cf. Earman 1989 (structure, not substance)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.BUCKET"),
    Axiom("SHIFTDISTINCT", "If spacetime is a substance, a world like ours but with its material "
          "things (or fields) smoothly rearranged over the spacetime points is a distinct "
          "possibility.",
          "Ss → Hh", lambda w: not w["Ss"] or w["Hh"],
          sources="Earman & Norton 1987",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SHIFTDISTINCT"),
    PSR,
    Axiom("SHIFTNOREASON", "If every fact has an explanation, no two possibilities differ only by "
          "such a rearrangement: nothing could explain why one holds rather than the other.",
          "Pd → ¬Hh", lambda w: not w["Pd"] or not w["Hh"],
          sources="Leibniz, third letter to Clarke (1716)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SHIFTNOREASON"),
    Axiom("HOLE", "If such rearranged worlds are distinct possibilities, a rearrangement confined "
          "to a region of the future gives many futures that match the past, so the laws of general "
          "relativity, with the state of the world at one time, do not fix exactly one possible "
          "future.",
          "Hh → ¬Gy", lambda w: not w["Hh"] or not w["Gy"],
          sources="Earman & Norton 1987",
          proof="lean/AuditMetaphysics.lean: MetaAudit.HOLE"),
    Axiom("GRDETERMINISM", "The laws of general relativity, with the state of the world at one "
          "time, fix exactly one possible future.", "Gy", lambda w: w["Gy"],
          sources="Earman & Norton 1987 (as a demand on a metaphysics of spacetime)"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"ABSOLUTEROTATION"}): "relationism: rotation is relative to other material things "
                                     "(Mach 1883; Barbour & Bertotti 1982)",
    frozenset({"BUCKET"}): "rotation is real, but fixed by laws or spacetime structure, not by a "
                           "substance (regularity relationism: Huggett 2006; structure, not "
                           "substance: Earman 1989; true motion grounded in force: Leibniz 1716)",
    frozenset({"SHIFTDISTINCT"}): "sophisticated substantivalism: rearranged worlds are one "
                                  "possibility (Hoefer 1996; Pooley 2013)",
    frozenset({"PSR", "HOLE"}): "substantivalism with a brute choice among rearranged worlds, and "
                                "determinism kept",
    frozenset({"PSR", "GRDETERMINISM"}): "substantivalism with a brute choice among rearranged "
                                         "worlds, and general relativity indeterministic",
    frozenset({"SHIFTNOREASON", "HOLE"}): "substantivalism with an explained choice among "
                                          "rearranged worlds, and determinism kept (see Clarke 1717)",
    frozenset({"SHIFTNOREASON", "GRDETERMINISM"}): "substantivalism with an explained choice among "
                                                   "rearranged worlds, and general relativity "
                                                   "indeterministic",
}
NAME = namer(LABELS)

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
