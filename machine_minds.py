"""Machine minds cluster: functionalism, the Chinese room, absent qualia.

Shares QUALIA (atom Q) and atom N (non-physical mind) with mind, via the
zombie argument. Run: uv run machine_minds.py
"""
import mind
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

QUALIA = next(a for a in mind.AXIOMS if a.id == "QUALIA")

ATOMS = atoms("Fn", "Ai", "Aq", "Q", "N")

AXIOMS = [
    Axiom("FUNCTIONALISM", "Mental states are functional roles.", "Fn", lambda w: w["Fn"]),
    Axiom("FUNCAI", "If so, the right program has genuine understanding "
          "(contested: psychofunctionalists need not accept).", "Fn → Ai",
          lambda w: not w["Fn"] or w["Ai"],
          proof="lean/AuditMind.lean: MindAudit.FUNCAI"),
    Axiom("CHINESEROOM", "Running a program is not enough for understanding.",
          "¬Ai", lambda w: not w["Ai"],
          sources="Searle 1980"),
    Axiom("ZOMBIEPOSS", "A zombie world (a physical duplicate of our world without "
          "consciousness) is possible.", "Aq", lambda w: w["Aq"]),
    Axiom("AQNOTFN", "If zombies are possible, consciousness is not a functional "
          "role, so functionalism about all mental states fails.",
          "Aq → ¬Fn", lambda w: not w["Aq"] or not w["Fn"],
          proof="lean/AuditMind.lean: MindAudit.AQNOTFN"),
    Axiom("ZOMBIE", "If consciousness exists and a zombie world is possible, consciousness "
                    "does not supervene on the physical.", "Q ∧ Aq → N",
          lambda w: not (w["Q"] and w["Aq"]) or w["N"],
          proof="lean/Mind.lean: zombie_nonphysical",
          sources="Chalmers 1996"),
    QUALIA,
    Axiom("PHYSICALISM", "Mental states are physical (physicalism).", "¬N",
          lambda w: not w["N"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "FUNCTIONALISM": "anti-functionalism",
    "FUNCAI": "functionalism without strong AI",
    "CHINESEROOM": "strong AI: the systems reply",
    "ZOMBIEPOSS": "zombies are impossible (Dennett 1991; type-B physicalism: Loar 1990; Papineau 2002)",
    "AQNOTFN": "functionalism survives zombies",
    "QUALIA": "no phenomenal consciousness (illusionism)",
    "PHYSICALISM": "dualism: zombies show consciousness is non-physical (Chalmers 1996)",
}.items()}
LABELS[frozenset({"FUNCTIONALISM", "ZOMBIEPOSS"})] = "biological naturalism (Searle 1992)"
LABELS[frozenset({"ZOMBIE"})] = "zombies possible, yet consciousness physical"
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop: programs and minds, then zombies.
CORES = {frozenset(k): v for k, v in [
    ({"CHINESEROOM"}, "strong AI: the systems reply"),
    # Block 1978 names and attacks psychofunctionalism: "see".
    ({"FUNCAI"}, "psychofunctionalism (Fodor 1968; see Block 1978)"),
    ({"FUNCTIONALISM", "ZOMBIEPOSS"}, "biological naturalism (Searle 1992)"),
    ({"FUNCTIONALISM", "PHYSICALISM"}, "dualism: zombies show consciousness is non-physical (Chalmers 1996)"),
    ({"ZOMBIEPOSS"}, "zombies are impossible (Dennett 1991; type-B physicalism: Loar 1990; Papineau 2002)"),
    ({"AQNOTFN", "QUALIA"}, "illusionism (Dennett 1991; Frankish 2016)"),
]}

# Chalmers 1996 (ch. 9) also rejects the Chinese room: the right computation suffices for a mind
# (organizational invariance), though he denies that consciousness is a functional role.
REJECTS = {frozenset({"FUNCTIONALISM", "PHYSICALISM"}): frozenset({"CHINESEROOM"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
