"""Sleeping Beauty cluster: halfers and thirders.

No shared atoms. Run: uv run sleeping_beauty.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Sp", "Nv", "Ic", "Mh")

AXIOMS = [
    Axiom("NOEVIDENCE", "On waking, Sleeping Beauty gains no new evidence about the coin that she "
          "lacked on Sunday.", "Nv",
          lambda w: w["Nv"],
          sources="Lewis 2001"),
    Axiom("NOCHANGE", "Without new evidence, her credence in heads ought to stay at its earlier "
          "value of one half.", "Nv → Sp", lambda w: not w["Nv"] or w["Sp"],
          sources="Lewis 2001",
          proof="lean/AuditEpistemology.lean: AEBeauty.NOCHANGE"),
    Axiom("CENTERED", "Given tails, she ought to give equal credence to its being Monday and "
          "its being Tuesday.", "Ic", lambda w: w["Ic"],
          sources="Elga 2000"),
    Axiom("MONDAYHALF", "If told that it is Monday, her credence in heads ought to be one half: "
          "the coin could be tossed after the Monday waking.", "Mh", lambda w: w["Mh"],
          sources="Elga 2000"),
    Axiom("THIRDER", "Updating on 'it is Monday' by conditionalization, these two give heads a "
          "credence of one third on waking, not one half.", "Ic ∧ Mh → ¬Sp",
          lambda w: not (w["Ic"] and w["Mh"]) or not w["Sp"],
          sources="Elga 2000",
          proof="lean/AuditEpistemology.lean: AEBeauty.THIRDER"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "NOEVIDENCE": "thirder: waking gives new evidence (Horgan 2004)",
    "NOCHANGE": "thirder: credence can change without new evidence (Elga 2000)",
    "CENTERED": "halfer: unequal credence in Monday and Tuesday",
    "MONDAYHALF": "halfer: told it is Monday, her credence in heads is two thirds (Lewis 2001)",
    "THIRDER": "double halfer: no conditionalization on evidence about the day (Bostrom 2007)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
