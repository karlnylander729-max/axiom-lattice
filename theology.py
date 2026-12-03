"""Theology cluster: the problems of evil and divine hiddenness, on the
primitives in lean/Theology.lean (worlds, betterness, evil, feasibility).

"God" means omnipotent, omniscient and wholly good (atom Y). BESTCREATION
says such a God creates a feasible world that no feasible world beats;
its formal content is Creation.Perfect (atom Bc). Mackie's logical
problem is then a theorem with three premises; Plantinga's free will
defense rejects one of them (not every world is feasible), and
infeasibility needs libertarian freedom, which links theology to free will.
Rowe's evidential problem runs through inscrutable evil (INSCRUTABLE) and
the noseeum step to gratuitous evil (NOSEEUM), which skeptical theism rejects.
Shares NATONLY (atom Z) with the naturalism hub and atoms S, D with free
will. Run: uv run theology.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

THEOLOGY = "lean/Theology.lean"

ATOMS = atoms("Y", "V", "S", "D", "Z", "Bc", "Fe", "Bw", "Ne", "Fa", "Gr", "Uv", "Nr")

AXIOMS = [
    Axiom("THEISM", "God exists.", "Y", lambda w: w["Y"]),
    Axiom("EVIL", "Evil exists.", "V", lambda w: w["V"]),
    Axiom("BESTCREATION", "If God exists, God creates a world that no feasible world beats.",
          "Y → Bc", lambda w: not w["Y"] or w["Bc"],
          proof="lean/AuditTheology.lean: TheoGod.BESTCREATION"),
    Axiom("ALLFEASIBLE", 'Every possible world is feasible for God to create.', "Fe",
          lambda w: w["Fe"]),
    Axiom("BETTERNOEVIL", "Some possible world without evil beats every world with evil.", "Bw", lambda w: w["Bw"],
          sources="Mackie 1955, who argues that God could have made beings who always freely "
                  "choose the good"),
    Axiom("NOEVILIFBEST", "An unbeaten creation, all worlds feasible, and a better evil-free "
          "world leave no evil.", "Bc ∧ Fe ∧ Bw → ¬V",
          lambda w: not (w["Bc"] and w["Fe"] and w["Bw"]) or not w["V"],
          sources="the atlas's reconstruction: Mackie 1955 argues that a wholly good being eliminates evil "
                  "as far as it can, and that an omnipotent being can do anything",
          proof=f"{THEOLOGY}: mackie (fails without Fe: plantinga)"),
    Axiom("INFEASIBLEFREE", "If some world is infeasible for God, that is through creatures' libertarian freedom: we have source freedom and determinism is false.", "¬Fe → S ∧ ¬D",
          lambda w: w["Fe"] or (w["S"] and not w["D"]),
          sources="Plantinga 1974",
          proof="lean/AuditTheology.lean: TheoGod.INFEASIBLEFREE"),
    Axiom("GODNONNAT", "If God exists, God is not a natural being.", "Y → Z",
          lambda w: not w["Y"] or w["Z"],
          proof="lean/AuditTheology.lean: TheoGod.GODNONNAT"),
    NATONLY,
    Axiom("NATEVIL", "Natural evil exists: suffering from earthquakes and disease.", "Ne", lambda w: w["Ne"]),
    Axiom("NATURALISEVIL", "Natural evil is evil.", "Ne → V", lambda w: not w["Ne"] or w["V"],
          proof="lean/Theology.lean: Theism.NATURALISEVIL"),
    Axiom("GRATUITOUSISEVIL", "Gratuitous evil is evil.", "Gr → V",
          lambda w: not w["Gr"] or w["V"],
          proof="lean/Theology.lean: Theism.GRATUITOUSISEVIL"),
    Axiom("NATFREE", "If God exists, God allows natural evil only if free non-human creatures cause it.",
          "Y ∧ Ne → Fa", lambda w: not (w["Y"] and w["Ne"]) or w["Fa"],
          sources="what the free will defense needs to cover natural evil (Plantinga 1974)",
          proof="lean/AuditTheology.lean: TheoGod.NATFREE"),
    Axiom("NOANGELS", "Natural evil is not caused by free non-human creatures.", "¬Fa",
          lambda w: not w["Fa"],
          sources="Plantinga 1974 holds only that its denial (fallen angels) is possible"),
    Axiom("GRATUITOUS", "Some evil is gratuitous: a better feasible world lacks it "
                        "(e.g. a fawn dying slowly in a forest fire).", "Gr", lambda w: w["Gr"],
          sources="Rowe 1979, who argues only that this is probable"),
    Axiom("INSCRUTABLE", "For some evil, we know of no good that would justify God in allowing it.", "Uv",
          lambda w: w["Uv"],
          sources="Rowe 1979; skeptical theists grant it (Wykstra 1984; Bergmann 2001)"),
    Axiom("NOSEEUM", "If for some evil we know of no good that would justify God in allowing it, "
          "some evil is gratuitous.", "Uv → Gr", lambda w: not w["Uv"] or w["Gr"],
          sources="Rowe 1979, who holds the step probable, not certain; skeptical theism rejects it "
                  "(Wykstra 1984; Bergmann 2001)",
          proof="lean/AuditTheology.lean: TheoGod.NOSEEUM"),
    Axiom("NOGRATUITOUS", 'If the actual world is feasible and no feasible world beats it, no gratuitous evil exists.', "Bc → ¬Gr", lambda w: not w["Bc"] or not w["Gr"],
          proof=f"{THEOLOGY}: perfect_no_gratuitous (by definition)"),
    Axiom("HIDDEN", "Nonresistant nonbelief exists.", "Nr", lambda w: w["Nr"]),
    Axiom("LOVENOHIDING", "If God exists, no nonresistant nonbelief exists.",
          "Y → ¬Nr", lambda w: not w["Y"] or not w["Nr"],
          proof="lean/AuditTheology.lean: TheoGod.LOVENOHIDING"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"THEISM"}): "atheism (Mackie 1955; Schellenberg 1993)",
    frozenset({"NATONLY"}): "not only natural facts exist",
    frozenset({"GODNONNAT"}): "God, if there is one, could be natural",
}
MODIFIERS = {
    "EVIL": "evil is unreal",
    "BESTCREATION": "no duty to create the best (R. M. Adams 1972; no minimum of evil: van Inwagen 2006)",
    "ALLFEASIBLE": "free will defense: not every world is feasible (Plantinga 1974)",
    "BETTERNOEVIL": "greater-good theodicy: evil serves goods no evil-free world has "
                    "(soul-making: Hick 1966; Leibniz 1710)",
    "NOEVILIFBEST": "the step from a best creation to no evil fails",
    "INFEASIBLEFREE": "infeasibility without libertarian freedom",
    "NATEVIL": "no natural evil",
    "NATURALISEVIL": "natural evil is not evil",
    "GRATUITOUSISEVIL": "gratuitous evil is not evil",
    "NATFREE": "natural evil does not come from free non-human creatures (e.g. stable laws: Swinburne 1979; "
               "soul-making: Hick 1966)",
    "NOANGELS": "natural evil comes from free non-human creatures (fallen angels)",
    "GRATUITOUS": "no gratuitous evil",
    "INSCRUTABLE": "we know a good that justifies God in allowing each evil",
    "NOSEEUM": "seeing no reason for an evil does not show that it is gratuitous",
    "NOGRATUITOUS": "a best feasible world can still hold gratuitous evil",
    "HIDDEN": "all nonbelief is resistant",
    "LOVENOHIDING": "God has reasons for hiddenness",
}
NAME = namer(LABELS, MODIFIERS)

# The main views, in textbook order: atheism (every argument succeeds: the logical problem,
# Mackie; hiddenness, Schellenberg; an atheist keeps every premise), evidential atheism (Rowe
# 1979 grants that the free will defense answers the logical problem: a variant core, REJECTS
# adds ALLFEASIBLE), the three answers to the logical problem, then skeptical theism, the answer
# to the evidential problem. Rowe's argument is the conflict {THEISM, BESTCREATION,
# NOGRATUITOUS, INSCRUTABLE, NOSEEUM}: inscrutable evil exists; the noseeum step makes it
# gratuitous; a perfect creation has no gratuitous evil. A theist who keeps BESTCREATION
# rejects GRATUITOUS and either NOSEEUM (skeptical theism: Wykstra 1984; Bergmann 2001) or
# INSCRUTABLE (we know the goods: theodicy, Hick 1966; Swinburne 1998, a SIDE core; with the
# free will answer it is Swinburne's free will theodicy, a core). Skeptical theism always comes
# with an answer to the logical problem, so its names read "the free will defense; skeptical
# theism". Which God, natural evil and hiddenness are SIDE cores, shown as a
# second line. A position with another drop (evil is unreal, the step to no evil fails, no
# natural evil, ...) stays unnamed. M. M. Adams 1999 (horrendous evils defeated within each
# life) has no claim yet (ENCODING_REVIEW.md).
CORES = {frozenset(k): v for k, v in [
    ({"THEISM"}, "atheism: the problems of evil and hiddenness succeed (Mackie 1955; Schellenberg 1993)"),
    ({"THEISM", "ALLFEASIBLE"}, "evidential atheism: the logical problem of evil fails, the evidential "
     "problem succeeds (Rowe 1979)"),
    # Plantinga 1974: natural evil from fallen angels; on the evidential problem the defense
    # goes with skeptical theism. This core, listed first, makes that form the main one of "the
    # free will defense; skeptical theism"; the {ALLFEASIBLE} core (same label) covers the others.
    ({"ALLFEASIBLE", "NOSEEUM", "NOANGELS"}, "the free will defense (Plantinga 1974)"),
    ({"ALLFEASIBLE"}, "the free will defense (Plantinga 1974)"),
    # We know the goods: free will, and stable laws for natural evil (Swinburne 1998).
    ({"ALLFEASIBLE", "GRATUITOUS", "INSCRUTABLE"}, "free will theodicy (Swinburne 1998)"),
    ({"BETTERNOEVIL"}, "greater-good theodicy, such as soul-making (Hick 1966; Leibniz 1710)"),
    ({"BESTCREATION"}, "God need not create the best world (no duty to create the best: R. M. Adams 1972; "
     "no minimum of evil: van Inwagen 2006)"),
    ({"GRATUITOUS", "NOSEEUM"}, "skeptical theism (Wykstra 1984; Bergmann 2001)"),
]}
REJECTS = {frozenset({"THEISM", "ALLFEASIBLE"}): frozenset({"ALLFEASIBLE"})}
SIDE = {frozenset(k): v for k, v in [
    ({"NATONLY"}, "not only natural facts exist"),
    ({"GODNONNAT"}, "God is part of nature (naturalistic theism)"),
    ({"GRATUITOUS", "INSCRUTABLE"}, "no evil is gratuitous, and we know the goods that justify it "
     "(Hick 1966; Swinburne 1998)"),
    ({"NATFREE"}, "natural evil does not come from free non-human creatures (e.g. stable laws: Swinburne 1979; "
                  "soul-making: Hick 1966)"),
    ({"NOANGELS"}, "fallen-angel defense (Plantinga 1974)"),
    ({"LOVENOHIDING"}, "God hides for good reasons (Murray 2002; Swinburne 1998)"),
    ({"HIDDEN"}, "all nonbelief is resistant (Calvin 1559; Plantinga 2000)"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
