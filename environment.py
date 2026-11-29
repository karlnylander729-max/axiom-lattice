"""Environmental ethics cluster: anthropocentrism, the last man and
ecocentric holism.

Shares atom Sa (animal suffering counts) with eating animals.
Run: uv run environment.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Nh", "Lx", "Ho", "Ez", "Sa")

AXIOMS = [
    Axiom("LASTMAN", "The last human alive would act wrongly in destroying all remaining plants "
          "and animals.", "Lx", lambda w: w["Lx"],
          sources="Routley 1973"),
    Axiom("LASTMANVALUE", "No human would be the worse for it, so the wrong must be a loss of "
          "intrinsic value in non-human nature.", "Lx → Nh", lambda w: not w["Lx"] or w["Nh"],
          sources="Routley 1973",
          proof="lean/AuditEthics.lean: EthLives.LASTMANVALUE"),
    Axiom("ANTHROPOCENTRISM", "Only humans have intrinsic value: neither non-human beings nor "
          "natural wholes have it.", "¬Nh ∧ ¬Ho", lambda w: not w["Nh"] and not w["Ho"],
          sources="cf. Passmore 1974",
          proof="lean/AuditEthics.lean: EthLives.ANTHROPOCENTRISM"),
    Axiom("SENTIENCE", "Animals are non-human natural beings, so if their suffering has direct "
          "moral weight, some non-human natural things have intrinsic value.", "Sa → Nh",
          lambda w: not w["Sa"] or w["Nh"],
          sources="cf. Singer 1975",
          proof="lean/AuditEthics.lean: EthLives.SENTIENCE"),
    Axiom("LANDETHIC", "Wholes such as species and ecosystems have intrinsic value that can "
          "outweigh the good of individual organisms.", "Ho", lambda w: w["Ho"],
          sources="Leopold 1949; Callicott 1980"),
    Axiom("HOLISMSACRIFICE", "If wholes can outweigh individuals, it can be right to sacrifice "
          "individual people for the good of an ecosystem.", "Ho → Ez",
          lambda w: not w["Ho"] or w["Ez"],
          sources="Regan 1983",
          proof="lean/AuditEthics.lean: EthLives.HOLISMSACRIFICE"),
    Axiom("NOECOFASCISM", "It is never right to sacrifice individual people for the good of an "
          "ecosystem.", "¬Ez", lambda w: not w["Ez"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LASTMAN": "the last human does nothing wrong",
    "LASTMANVALUE": "the act shows a vice, not a loss of value (cf. Hill 1983)",
    "ANTHROPOCENTRISM": "non-anthropocentrism",
    "SENTIENCE": "suffering counts without intrinsic value in nature",
    "LANDETHIC": "individualism: only individual beings have intrinsic value",
    "HOLISMSACRIFICE": "holism that adds to duties to people, not overriding them (Callicott 1999)",
    "NOECOFASCISM": "people may be sacrificed for ecosystems",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the axioms they drop.
CORES = {frozenset(k): v for k, v in [
    ({"LANDETHIC", "LASTMAN"}, "anthropocentrism (Passmore 1974)"),
    ({"LANDETHIC", "LASTMANVALUE"}, "environmental virtue ethics (Hill 1983)"),
    ({"ANTHROPOCENTRISM", "LANDETHIC"}, "moral extensionism (Singer 1975; Regan 1983; Taylor 1986)"),
    ({"ANTHROPOCENTRISM", "NOECOFASCISM"}, "the land ethic (Leopold 1949; Callicott 1980)"),
    ({"ANTHROPOCENTRISM", "HOLISMSACRIFICE"}, "the land ethic, with duties to people first "
                                              "(Callicott 1999)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
