"""Theology cluster: the problems of evil and divine hiddenness, on the
primitives in lean/Theology.lean (worlds, betterness, evil, feasibility).

"God" means omnipotent, omniscient and wholly good (atom Y). BESTCREATION
says such a God creates a feasible world that no feasible world beats;
its formal content is Creation.Perfect (atom Bc). Mackie's logical
problem is then a theorem with three premises; Plantinga's free will
defense rejects one of them (not every world is feasible), and
infeasibility needs libertarian freedom, which links theology to free will.
Shares NATONLY (atom Z) with the naturalism hub and atoms S, D with free
will. Run: uv run theology.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

THEOLOGY = "lean/Theology.lean"

ATOMS = atoms("Y", "V", "S", "D", "Z", "Bc", "Fe", "Bw", "Ne", "Fa", "Gr", "Nr")

AXIOMS = [
    Axiom("THEISM", "God exists.", "Y", lambda w: w["Y"]),
    Axiom("EVIL", "Evil exists.", "V", lambda w: w["V"]),
    Axiom("BESTCREATION", "God creates a world that no feasible world beats.",
          "Y → Bc", lambda w: not w["Y"] or w["Bc"],
          proof="lean/AuditTheology.lean: TheoGod.BESTCREATION"),
    Axiom("ALLFEASIBLE", 'Every possible world is feasible for God to create.', "Fe",
          lambda w: w["Fe"]),
    Axiom("BETTERNOEVIL", "Some possible world without evil beats every world with evil.", "Bw", lambda w: w["Bw"],
          sources="Mackie"),
    Axiom("NOEVILIFBEST", "An unbeaten creation, all worlds feasible, and a better evil-free "
          "world leave no evil.", "Bc ∧ Fe ∧ Bw → ¬V",
          lambda w: not (w["Bc"] and w["Fe"] and w["Bw"]) or not w["V"],
          proof=f"{THEOLOGY}: mackie (fails without Fe: plantinga)"),
    Axiom("INFEASIBLEFREE", "If some world is infeasible for God, that is through creatures' libertarian freedom: we have source freedom and determinism is false.", "¬Fe → S ∧ ¬D",
          lambda w: w["Fe"] or (w["S"] and not w["D"]),
          sources="Plantinga",
          proof="lean/AuditTheology.lean: TheoGod.INFEASIBLEFREE"),
    Axiom("GODNONNAT", "God is not a natural being.", "Y → Z",
          lambda w: not w["Y"] or w["Z"],
          proof="lean/AuditTheology.lean: TheoGod.GODNONNAT"),
    NATONLY,
    Axiom("NATEVIL", "Natural evil exists (earthquakes, disease).", "Ne", lambda w: w["Ne"]),
    Axiom("NATURALISEVIL", "Natural evil is evil.", "Ne → V", lambda w: not w["Ne"] or w["V"],
          proof="lean/Theology.lean: Theism.NATURALISEVIL"),
    Axiom("GRATUITOUSISEVIL", "Gratuitous evil is evil.", "Gr → V",
          lambda w: not w["Gr"] or w["V"],
          proof="lean/Theology.lean: Theism.GRATUITOUSISEVIL"),
    Axiom("NATFREE", "God allows natural evil only if free creatures cause it.",
          "Y ∧ Ne → Fa", lambda w: not (w["Y"] and w["Ne"]) or w["Fa"],
          sources="what the free will defense needs to cover natural evil (Plantinga 1974)",
          proof="lean/AuditTheology.lean: TheoGod.NATFREE"),
    Axiom("NOANGELS", "Natural evil is not caused by free non-human creatures.", "¬Fa",
          lambda w: not w["Fa"],
          sources="Plantinga 1974 holds only that its denial (fallen angels) is possible"),
    Axiom("GRATUITOUS", "Some evil is gratuitous: a better feasible world lacks it "
                        "(e.g. a fawn dying slowly in a forest fire).", "Gr", lambda w: w["Gr"],
          sources="Rowe 1979, who argues only that this is probable"),
    Axiom("NOGRATUITOUS", "A God who creates an unbeaten feasible world allows no "
          "gratuitous evil.", "Bc → ¬Gr", lambda w: not w["Bc"] or not w["Gr"],
          proof=f"{THEOLOGY}: perfect_no_gratuitous (by definition)"),
    Axiom("HIDDEN", "Nonresistant nonbelief exists.", "Nr", lambda w: w["Nr"]),
    Axiom("LOVENOHIDING", "A perfectly loving God would allow no nonresistant nonbelief.",
          "Y → ¬Nr", lambda w: not w["Y"] or not w["Nr"],
          proof="lean/AuditTheology.lean: TheoGod.LOVENOHIDING"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"THEISM"}): "atheism (Mackie, Rowe, Schellenberg)",
    frozenset({"NATONLY"}): "theism",
    frozenset({"GODNONNAT"}): "naturalistic theism",
}
MODIFIERS = {
    "EVIL": "evil is unreal",
    "BESTCREATION": "no duty to create the best (Adams 1972; no best world: van Inwagen)",
    "ALLFEASIBLE": "free will defense: not every world is feasible (Plantinga)",
    "BETTERNOEVIL": "greater-good theodicy: evil serves goods no evil-free world has "
                    "(soul-making: Hick; Leibniz)",
    "NOEVILIFBEST": "reject the creation semantics",
    "INFEASIBLEFREE": "infeasibility without libertarian freedom",
    "NATEVIL": "no natural evil",
    "NATURALISEVIL": "natural evil is not evil",
    "GRATUITOUSISEVIL": "gratuitous evil is not evil",
    "NATFREE": "natural evil serves other goods (stable laws: Swinburne; soul-making: Hick)",
    "NOANGELS": "natural evil comes from free non-human creatures (fallen angels)",
    "GRATUITOUS": "no gratuitous evil (theodicy, or skeptical theism: Wykstra, Bergmann)",
    "NOGRATUITOUS": "reject the creation semantics (gratuitous evil)",
    "HIDDEN": "all nonbelief is resistant",
    "LOVENOHIDING": "God has reasons for hiddenness",
}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
