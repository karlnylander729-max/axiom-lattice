"""Forms cluster: realism about universals, and whether universals are
transcendent (abstract, able to exist without instances) or immanent
(wholly located in each instance). Encodes uninstantiated universals,
multiple location, the naturalist objection and the third man.

Shares atom Ua (universals) with properties, and NATONLY (atom Z) with
the naturalism hub. Run: uv run forms.py
"""
from dictionary import atoms
from hub import NATONLY
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ua", "Uu", "Ub", "Wh", "Fs", "Z")

AXIOMS = [
    Axiom("UNIVERSALS", "Universals exist: one and the same property is had by many things.",
          "Ua", lambda w: w["Ua"],
          sources="Plato, Republic V-VII; Armstrong 1978"),
    Axiom("UNINSTANTIATED", 'Universals exist, and some have no instances, e.g. a perfect equality that no pair of sticks or stones ever has.', "Ua ∧ Uu", lambda w: w["Ua"] and w["Uu"],
          sources="Plato, Phaedo 74a-c; Tooley 1977",
          proof="lean/AuditMetaphysics.lean: MetaAudit.UNINSTANTIATED"),
    Axiom("NOWHERE", "A universal with no instances would be in no place and at no time, so "
          "if some universals have no instances, transcendent universals exist.", "Uu → Ub", lambda w: not w["Uu"] or w["Ub"],
          proof="lean/Metaphysics.lean: Universals.NOWHERE"),
    Axiom("IMMANENTLOCATION", "If universals exist and none is transcendent, each is wholly "
          "located in each of its instances, and so in two or more places at once.", "Ua ∧ ¬Ub → Wh",
          lambda w: not (w["Ua"] and not w["Ub"]) or w["Wh"],
          sources="Armstrong 1978",
          proof="lean/AuditMetaphysics.lean: MetaAudit.IMMANENTLOCATION"),
    Axiom("NOMULTILOCATION", "Nothing can be wholly located in two places at once.", "¬Wh",
          lambda w: not w["Wh"],
          sources="Lewis 1986, sec. 4.2 (discusses it)"),
    Axiom("ABSTRACTNONNATURAL", "Transcendent universals, outside space and time, would make "
          "non-natural facts.", "Ub → Z", lambda w: not w["Ub"] or w["Z"],
          sources="Armstrong 1978; Armstrong 1989",
          proof="lean/AuditMetaphysics.lean: MetaAudit.ABSTRACTNONNATURAL"),
    NATONLY,
    Axiom("SELFPREDICATION", "Every transcendent universal has the property it is: largeness itself "
          "would be large.", "Fs", lambda w: w["Fs"],
          sources="Plato, Parmenides 132a; Vlastos 1954"),
    Axiom("THIRDMAN", "If so, largeness and the large things together are many large things, so "
          "by the one over many a further universal of largeness exists over them, and so on "
          "without end: there is no single transcendent universal for each property.",
          "¬(Ub ∧ Fs)", lambda w: not (w["Ub"] and w["Fs"]),
          sources="Plato, Parmenides 132a-b; Vlastos 1954",
          proof="lean/AuditMetaphysics.lean: MetaAudit.THIRDMAN"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"UNIVERSALS", "UNINSTANTIATED"}): "nominalism: no universals",
    frozenset({"UNINSTANTIATED", "NOMULTILOCATION"}): "immanent universals, wholly located in "
        "each instance, none without instances (Armstrong 1978)",
    frozenset({"UNINSTANTIATED", "IMMANENTLOCATION"}): "universals in space and time, none "
        "without instances, and none wholly located in many places",
    frozenset({"NOWHERE", "NOMULTILOCATION"}): "universals in space and time, wholly located in "
        "each instance, some located without instances",
    frozenset({"NOWHERE", "IMMANENTLOCATION"}): "universals in space and time, some without "
        "instances, none wholly located in many places",
    frozenset({"ABSTRACTNONNATURAL", "SELFPREDICATION"}): "transcendent universals as natural, "
        "and not instances of themselves",
    frozenset({"ABSTRACTNONNATURAL", "THIRDMAN"}): "transcendent universals as natural, and the "
        "third man regress is harmless",
    frozenset({"NATONLY", "SELFPREDICATION"}): "transcendent universals, outside nature and not "
        "instances of themselves (Russell 1912)",
    frozenset({"NATONLY", "THIRDMAN"}): "transcendent universals, outside nature, with a "
        "harmless third man regress",
}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
