"""Ontological arguments cluster: the classical argument from the idea of a
greatest thinkable being, with the objections from existence not being a
real predicate and from the parody island; and the modal argument from
the possibility of a maximally great being, with the symmetry objection.

Both arguments conclude that a maximally great being exists (atom Mb).
A maximally great being is God (Mb → Y), so the arguments meet
theology's arguments from evil. Shares GODNONNAT and NATONLY (atoms Y, Z)
with theology and the hub, as moral_argument does.
Run: uv run ontological.py
"""
import theology
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


GODNONNAT = next(a for a in theology.AXIOMS if a.id == "GODNONNAT")

ATOMS = atoms("Gg", "Eo", "Xi", "Go", "Gz", "Mb", "Y", "Z")

AXIOMS = [
    Axiom("GREATESTIDEA", "We understand the idea of a greatest thinkable being: one than which no "
          "greater being can be thought of.", "Gg", lambda w: w["Gg"],
          sources="Anselm, Proslogion 2"),
    Axiom("REALPREDICATE", "Existing in reality makes a thing greater than existing only in the "
          "understanding.", "Eo", lambda w: w["Eo"],
          sources="Anselm, Proslogion 2; denied by Kant 1781, A592-602/B620-630"),
    Axiom("ANSELM", "If so, a greatest thinkable being exists in reality: otherwise a greater one "
          "could be thought of. And such a being is maximally great.", "Gg ∧ Eo → Mb",
          lambda w: not (w["Gg"] and w["Eo"]) or w["Mb"],
          sources="Anselm, Proslogion 2",
          proof="lean/AuditTheology.lean: TheoAnselm.ANSELM"),
    Axiom("ISLANDPARODY", "If that reasoning works, the same reasoning proves that a greatest "
          "thinkable island exists.", "Gg ∧ Eo → Xi",
          lambda w: not (w["Gg"] and w["Eo"]) or w["Xi"],
          sources="Gaunilo, On Behalf of the Fool",
          proof="lean/AuditTheology.lean: TheoAnselm.ISLANDPARODY"),
    Axiom("NOISLAND", "No greatest thinkable island exists.", "¬Xi", lambda w: not w["Xi"],
          sources="Gaunilo, On Behalf of the Fool"),
    Axiom("POSSIBLEGREAT", "Possibly a maximally great being exists.", "Go", lambda w: w["Go"],
          sources="Plantinga 1974"),
    Axiom("MODALONTOLOGICAL", "If a maximally great being possibly exists, it exists: maximal "
          "greatness includes existing necessarily, and in modal logic S5 what is possibly "
          "necessary is necessary.", "Go → Mb", lambda w: not w["Go"] or w["Mb"],
          sources="Hartshorne 1962; Plantinga 1974, who holds only that the argument is "
                  "rationally acceptable, not that it proves its conclusion",
          proof="lean/Theology.lean: Theism.MODALONTOLOGICAL"),
    Axiom("POSSIBLENOGREAT", "Possibly no maximally great being exists.", "Gz", lambda w: w["Gz"],
          sources="Oppy 1995 (symmetry objection)"),
    Axiom("MODALSYMMETRY", "By the same modal logic, if possibly no maximally great being exists, "
          "none exists: a maximally great being would exist necessarily.", "Gz → ¬Mb",
          lambda w: not w["Gz"] or not w["Mb"],
          sources="Oppy 1995",
          proof="lean/Theology.lean: Theism.MODALSYMMETRY"),
    Axiom("GREATISGOD", "A maximally great being is God: omnipotent, omniscient and "
          "wholly good.", "Mb → Y", lambda w: not w["Mb"] or w["Y"],
          sources="Anselm, Proslogion 5; Plantinga 1974",
          proof="lean/Theology.lean: Theism.GREATISGOD"),
    GODNONNAT,
    NATONLY,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "GREATESTIDEA": "we do not understand the idea of a greatest thinkable being",
    "REALPREDICATE": "existence is not a real predicate (Kant 1781)",
    "ANSELM": "the step from the idea to reality fails",
    "ISLANDPARODY": "the parody fails: islands have no intrinsic maximum (Plantinga 1974)",
    "NOISLAND": "a greatest thinkable island exists",
    "POSSIBLEGREAT": "a maximally great being is not possible",
    "MODALONTOLOGICAL": "modal logic S5 does not hold for what is possible and necessary "
                        "(Salmon 1989)",
    "POSSIBLENOGREAT": "ontological arguments can succeed: a maximally great being exists "
                       "(Anselm; cf. Plantinga 1974)",
    "MODALSYMMETRY": "a maximally great being possibly fails to exist, yet exists, against S5",
    "GREATISGOD": "a maximally great being is not God",
    "GODNONNAT": "naturalistic theism (see Spinoza 1677)",
    "NATONLY": "non-natural facts exist: God is not a natural being",
}.items()}
NAME = namer(LABELS)

# Familiar views, in textbook order: the classical argument, the modal argument, then theism.
CORES = {frozenset(k): v for k, v in [
    ({"REALPREDICATE"}, "existence is not a real predicate (Kant 1781)"),
    ({"ISLANDPARODY"}, "the parody fails: islands have no intrinsic maximum (Plantinga 1974)"),
    ({"POSSIBLENOGREAT"}, "modal ontological argument: a maximally great being exists necessarily (Hartshorne 1962; Plantinga 1974)"),
    ({"POSSIBLEGREAT"}, "ontological disproof: a maximally great being is impossible (Findlay 1948)"),
    ({"MODALONTOLOGICAL"}, "modal logic S5 does not hold for what is possible and necessary (Salmon 1989)"),
    ({"NATONLY"}, "supernatural theism (Swinburne 1977)"),
    # Summa Theologiae I q.2 a.1 ad 2: not everyone who hears "God" grasps that it means
    # something than which nothing greater can be thought; God's existence is not evident to us.
    ({"GREATESTIDEA", "NATONLY", "POSSIBLENOGREAT"},
     "God exists, but the idea of God is not understood well enough for this proof (Aquinas c. 1270)"),
    ({"GODNONNAT"}, "naturalistic theism (see Spinoza 1677)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
