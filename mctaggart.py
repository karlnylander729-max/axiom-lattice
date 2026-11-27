"""McTaggart cluster: is time real, and is there an objective present?

Shares ETERNAL (atom Et) with time and persistence: the B-theory supports
eternalism. Run: uv run mctaggart.py
"""
import time_fatalism
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ETERNAL = next(a for a in time_fatalism.AXIOMS if a.id == "ETERNAL")

ATOMS = atoms("Tr", "As", "Et", "Tg")

AXIOMS = [
    Axiom("TIMEREAL", "Time is real.", "Tr", lambda w: w["Tr"]),
    Axiom("NEEDSA", "Real time needs change, and change needs A-properties.",
          "Tr → As", lambda w: not w["Tr"] or w["As"],
          sources="McTaggart",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NEEDSA"),
    Axiom("ACONTRA", "A-properties are contradictory, so none are real.", "¬As",
          lambda w: not w["As"],
          sources="McTaggart"),
    Axiom("BETERNAL", "Without an objective present, all times are equally real.",
          "¬As → Et", lambda w: w["As"] or w["Et"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.BETERNAL"),
    ETERNAL,
    Axiom("APRESENT", "If A-properties are real, the future is not as real as the present "
          "(presentism or growing block).",
          "As → ¬Et", lambda w: not w["As"] or not w["Et"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.APRESENT"),
    Axiom("RELIEFPAST", "Relief that a pain is over is rational and concerns its being past.",
          "Tg", lambda w: w["Tg"]),
    Axiom("THANKGOODNESS", "Such relief needs A-properties.", "Tg → As",
          lambda w: not w["Tg"] or w["As"],
          sources="Prior",
          proof="lean/AuditMetaphysics.lean: MetaAudit.THANKGOODNESS"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "TIMEREAL": "time is unreal (McTaggart)",
    "NEEDSA": "B-theory: change without A-properties (Russell, Mellor)",
    "ACONTRA": "A-theory: the paradox fails (Prior)",
    "APRESENT": "A-theory with all times real (moving spotlight: Skow)",
    "BETERNAL": "no objective present, yet only the present exists",
    "ETERNAL": "presentism or growing block",
    "RELIEFPAST": "the relief is not about pastness",
    "THANKGOODNESS": "tenseless relief: token-reflexive truth conditions (Mellor)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
