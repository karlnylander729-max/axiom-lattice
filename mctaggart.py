"""McTaggart cluster: is time real, and is there an objective present?

Shares ETERNAL (atom Et) with time and persistence: the B-theory supports
eternalism. Run: uv run mctaggart.py
"""
import time_fatalism
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ETERNAL = next(a for a in time_fatalism.AXIOMS if a.id == "ETERNAL")

ATOMS = atoms("Tr", "As", "Xa", "Et", "Tg")

AXIOMS = [
    Axiom("TIMEREAL", "Time is real.", "Tr", lambda w: w["Tr"]),
    Axiom("NEEDSA", "Real time needs change, and change needs A-properties.",
          "Tr → As", lambda w: not w["Tr"] or w["As"],
          sources="McTaggart 1908",
          proof="lean/AuditMetaphysics.lean: MetaAudit.NEEDSA"),
    Axiom("ACONTRA", "No A-property (being past, present or future) is an objective feature "
          "of events.", "¬As", lambda w: not w["As"],
          sources="McTaggart 1908; Russell 1903; Mellor 1998"),
    Axiom("MCTAGGART", "If events had objective A-properties, some event would have "
          "incompatible ones.", "As → Xa", lambda w: not w["As"] or w["Xa"],
          sources="McTaggart 1908; Dummett 1960; Mellor 1998",
          proof="lean/AuditMetaphysics.lean: MetaAudit.MCTAGGART"),
    Axiom("NOINCOMPAT", "No event has incompatible A-properties.", "¬Xa",
          lambda w: not w["Xa"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.NOINCOMPAT"),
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
          sources="Prior 1959",
          proof="lean/AuditMetaphysics.lean: MetaAudit.THANKGOODNESS"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "TIMEREAL": "time is unreal (McTaggart)",
    "NEEDSA": "B-theory: change without A-properties (Russell, Mellor)",
    "ACONTRA": "A-theory: A-properties are objective (Prior)",
    "MCTAGGART": "McTaggart's argument fails",
    "NOINCOMPAT": "some event has incompatible A-properties",
    "APRESENT": "A-theory with all times real (moving spotlight: Skow)",
    "BETERNAL": "no objective present, yet only the present exists",
    "ETERNAL": "presentism or growing block",
    "RELIEFPAST": "the relief is not about pastness",
    "THANKGOODNESS": "tenseless relief: token-reflexive truth conditions (Mellor)",
}.items()}
NAME = namer(LABELS)

# Familiar views, in textbook order: is time real, then the A/B debate, then the relief.
# A B-theorist may also reject McTaggart's argument: with ACONTRA accepted, that rejection is
# about the argument as a principle, and the site still matches the B-theory.
CORES = {frozenset(k): v for k, v in [
    ({"TIMEREAL"}, "time is unreal (McTaggart 1908)"),
    ({"NEEDSA"}, "B-theory: change without A-properties (Russell 1903; Mellor 1998)"),
    ({"ACONTRA", "MCTAGGART", "ETERNAL"},
     "dynamic A-theory: presentism or growing block (Prior 1967; Broad 1923; Tooley 1997)"),
    ({"ACONTRA", "MCTAGGART", "APRESENT"},
     "moving spotlight theory (Skow 2015; Cameron 2015; Sullivan 2012; see Broad 1923)"),
    ({"THANKGOODNESS"}, "tenseless relief: token-reflexive truth conditions (Mellor 1981)"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
