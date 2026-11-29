"""Molinism cluster: middle knowledge, feasibility and its critics.

Built on lean/Theology.lean (MiddleKnowledge: any true counterfactual of
freedom makes some world infeasible; transworld depravity leaves no feasible
world with moral good and no moral evil) and lean/NoChoice.lean (hasker: hard
counterfactuals fix our acts). Shares ALLFEASIBLE (atom Fe) with theology,
and KEEPPAST, LEEWAY (atoms Kp, L) with free will. Run: uv run molinism.py
"""
import freewill
import theology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ALLFEASIBLE = next(a for a in theology.AXIOMS if a.id == "ALLFEASIBLE")
KEEPPAST = next(a for a in freewill.AXIOMS if a.id == "KEEPPAST")
LEEWAY = next(a for a in freewill.AXIOMS if a.id == "LEEWAY")

ATOMS = atoms("Mk", "Cc", "Gd", "Hc", "Tw", "Fw", "Fe", "Kp", "L")

AXIOMS = [
    Axiom("MIDDLEKNOW", "There is a God who has middle knowledge.", "Mk", lambda w: w["Mk"],
          sources="Molina 1588"),
    Axiom("MKCCF", "Middle knowledge needs true counterfactuals of creaturely freedom.",
          "Mk → Cc", lambda w: not w["Mk"] or w["Cc"],
          proof="lean/Theology.lean: MiddleKnowledge.MKCCF"),
    Axiom("CCFINFEAS", "If true counterfactuals of creaturely freedom exist, not every "
          "possible world is feasible for God.", "Cc → ¬Fe",
          lambda w: not w["Cc"] or not w["Fe"],
          sources="Plantinga 1974; Flint 1998",
          proof="lean/Theology.lean: MiddleKnowledge.CCFINFEAS"),
    ALLFEASIBLE,
    Axiom("TRANSWORLD", "Transworld depravity holds (stronger than the defense needs: "
          "the defense asserts only that it possibly holds).", "Tw", lambda w: w["Tw"],
          sources="Plantinga 1974 (possibility only)"),
    Axiom("TWCCF", "If transworld depravity holds, true counterfactuals of creaturely freedom "
          "exist.", "Tw → Cc", lambda w: not w["Tw"] or w["Cc"],
          sources="Plantinga 1974",
          proof="lean/Theology.lean: MiddleKnowledge.TWCCF"),
    Axiom("TWDNOGOOD", "If transworld depravity holds, no feasible world has moral good and "
          "no moral evil.", "Tw → ¬Fw", lambda w: not w["Tw"] or not w["Fw"],
          sources="Plantinga 1974",
          proof="lean/Theology.lean: MiddleKnowledge.TWDNOGOOD"),
    Axiom("GOODFEASIBLE", "There is a God who could make a world in which free creatures do some good and "
          "never do wrong.", "Fw", lambda w: w["Fw"],
          sources="Mackie 1955"),
    Axiom("GROUNDING", "True counterfactuals need grounds.", "Cc → Gd",
          lambda w: not w["Cc"] or w["Gd"],
          sources="R. M. Adams 1977; Hasker 1989",
          proof="lean/AuditTheology.lean: TheoGrounding.GROUNDING"),
    Axiom("NOGROUNDS", "Nothing grounds counterfactuals of libertarian freedom.", "¬Gd",
          lambda w: not w["Gd"]),
    Axiom("HARDCCF", "True counterfactuals of freedom are hard facts from before creation.", "Hc", lambda w: w["Hc"],
          sources="Hasker 1989"),
    Axiom("HARDCCFFIX", "Hard true counterfactuals, with the past kept, leave no leeway.",
          "Cc ∧ Hc ∧ Kp → ¬L", lambda w: not (w["Cc"] and w["Hc"] and w["Kp"]) or not w["L"],
          proof="lean/NoChoice.lean: hasker (soft counterfactuals escape: ockham_soft)"),
    KEEPPAST,
    LEEWAY,
]

# One name per response; a position joins the responses it makes. Dropping MKCCF
# (middle knowledge without true counterfactuals) is incoherent and has no holder:
# it is labelled, but it is never an exact LABELS key (every position also answers
# the transworld triad), so it stays unnamed.
LABELS = {frozenset({k}): v for k, v in {
    "MIDDLEKNOW": "no middle knowledge (open theism: Hasker 1989; simple foreknowledge)",
    "MKCCF": "middle knowledge without true counterfactuals",
    "TRANSWORLD": "no transworld depravity",
    "TWCCF": "transworld depravity without true counterfactuals of freedom",
    "TWDNOGOOD": "transworld depravity with a feasible world free of moral evil",
    "GOODFEASIBLE": "no feasible world has moral good without moral evil",
    "CCFINFEAS": "true counterfactuals of freedom leave every world feasible",
    "ALLFEASIBLE": "middle-knowledge defense: not every world is feasible (Plantinga 1974; Flint 1998)",
    "GROUNDING": "counterfactuals of freedom are true without grounds (Plantinga 1974; Flint 1998)",
    "NOGROUNDS": "counterfactuals of freedom are grounded (e.g. in the creature's character)",
    "HARDCCF": "counterfactuals of freedom are soft facts (Flint 1998; Craig 1987)",
    "HARDCCFFIX": "truths about free choices fixed before creation take away no choice",
    "KEEPPAST": "power over the past (backtracking: Plantinga 1986; Flint 1998)",
    "LEEWAY": "no leeway",
}.items()}
LABELS[frozenset({"ALLFEASIBLE", "GROUNDING", "HARDCCF"})] = (
    "the middle-knowledge view: infeasible worlds, ungrounded and soft counterfactuals (Molina 1588; Flint 1998; Craig 1987)")
NAME = namer(LABELS)

# Familiar views: the full middle-knowledge view first, then its parts, then its
# critics. Transworld depravity is a secondary choice (SIDE): Flint 1998 keeps middle
# knowledge without asserting actual depravity; the defense needs only its possibility.
CORES = {frozenset(k): v for k, v in [
    ({"ALLFEASIBLE", "GROUNDING", "HARDCCF"}, "the middle-knowledge view: infeasible worlds, ungrounded and soft counterfactuals (Molina 1588; Flint 1998; Craig 1987)"),
    ({"ALLFEASIBLE"}, "middle-knowledge defense: not every world is feasible (Plantinga 1974; Flint 1998)"),
    ({"GROUNDING"}, "counterfactuals of freedom are true without grounds (Plantinga 1974; Flint 1998)"),
    ({"MIDDLEKNOW"}, "no middle knowledge (open theism: Hasker 1989; simple foreknowledge)"),
    ({"KEEPPAST"}, "power over the past (backtracking: Plantinga 1986; Flint 1998)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"TRANSWORLD"}, "no transworld depravity: some creature God could make would never freely go wrong"),
    ({"GOODFEASIBLE"}, "transworld depravity holds: no feasible world has moral good without moral evil"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
