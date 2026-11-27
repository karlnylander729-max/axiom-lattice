"""Molinism cluster: middle knowledge, feasibility and its critics.

Built on lean/Theology.lean (Molinist: feasibility follows the true
counterfactuals of freedom) and lean/NoChoice.lean (hasker: hard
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

ATOMS = atoms("Mk", "Cc", "Gd", "Hc", "Tw", "Fe", "Kp", "L")

AXIOMS = [
    Axiom("MIDDLEKNOW", "God has middle knowledge.", "Mk", lambda w: w["Mk"],
          sources="Molina"),
    Axiom("MKCCF", "Middle knowledge needs true counterfactuals of creaturely freedom.",
          "Mk → Cc", lambda w: not w["Mk"] or w["Cc"],
          proof="lean/Theology.lean: MiddleKnowledge.MKCCF"),
    Axiom("TRANSWORLD", "Transworld depravity holds (stronger than the defense needs: "
          "the defense asserts only that it possibly holds).", "Tw", lambda w: w["Tw"],
          sources="Plantinga 1974 (possibility only)"),
    Axiom("CCFINFEAS", "True counterfactuals and transworld depravity make some worlds "
          "infeasible.", "Cc ∧ Tw → ¬Fe",
          lambda w: not (w["Cc"] and w["Tw"]) or not w["Fe"],
          proof="lean/Theology.lean: ccf_not_all_feasible"),
    ALLFEASIBLE,
    Axiom("GROUNDING", "True counterfactuals need grounds.", "Cc → Gd",
          lambda w: not w["Cc"] or w["Gd"],
          sources="Adams 1977, Hasker",
          proof="lean/AuditTheology.lean: TheoGrounding.GROUNDING"),
    Axiom("NOGROUNDS", "Nothing grounds counterfactuals of libertarian freedom.", "¬Gd",
          lambda w: not w["Gd"]),
    Axiom("HARDCCF", "True counterfactuals of freedom are hard facts from before creation.", "Hc", lambda w: w["Hc"],
          sources="Hasker"),
    Axiom("HARDCCFFIX", "Hard true counterfactuals, with the past kept, leave no leeway.",
          "Cc ∧ Hc ∧ Kp → ¬L", lambda w: not (w["Cc"] and w["Hc"] and w["Kp"]) or not w["L"],
          proof="lean/NoChoice.lean: hasker (soft counterfactuals escape: ockham_soft)"),
    KEEPPAST,
    LEEWAY,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MIDDLEKNOW": "no middle knowledge (open theism: Hasker; simple foreknowledge)",
    "MKCCF": "middle knowledge without true counterfactuals",
    "TRANSWORLD": "no transworld depravity",
    "CCFINFEAS": "reject the feasibility semantics",
    "ALLFEASIBLE": "middle-knowledge defense: not every world is feasible (Plantinga, Flint)",
    "GROUNDING": "counterfactuals of freedom are true without grounds (Plantinga, Flint)",
    "NOGROUNDS": "counterfactuals of freedom are grounded (e.g. in the creature's character)",
    "HARDCCF": "counterfactuals of freedom are soft facts (Flint, Craig)",
    "HARDCCFFIX": "reject the no-choice semantics (hard counterfactuals)",
    "KEEPPAST": "power over the past (backtracking)",
    "LEEWAY": "no leeway",
}.items()}
LABELS[frozenset({"ALLFEASIBLE", "GROUNDING", "HARDCCF"})] = (
    "the middle-knowledge view: infeasible worlds, ungrounded and soft counterfactuals (Molina, Flint, Craig)")
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
