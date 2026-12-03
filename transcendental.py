"""Transcendental idealism cluster: can we know things as they are in
themselves? Encodes the first antinomy, the argument from geometry, the
neglected alternative, and the objection that we know things in
themselves affect us.

Shares atom Ap (a priori knowledge) with a priori knowledge.
Run: uv run transcendental.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Td", "Wg", "Gw", "Ik", "Ap", "Kx", "Kt", "Ty")

AXIOMS = [
    Axiom("ANTINOMYTHESIS", "If space and time are features of things in themselves, the world "
          "in them is a whole given in itself, and it had a start in time: an infinite series of "
          "past states could not have been completed.", "Td → Wg",
          lambda w: not w["Td"] or w["Wg"],
          sources="Kant 1781, A426/B454 (thesis of the first antinomy)",
          proof="lean/AuditEpistemology.lean: AEKant.ANTINOMYTHESIS"),
    Axiom("ANTINOMYANTITHESIS", "If space and time are features of things in themselves, the "
          "world had no start in time: nothing in an empty time before it could explain why it "
          "started then and not at another time.", "Td → ¬Wg",
          lambda w: not w["Td"] or not w["Wg"],
          sources="Kant 1781, A427/B455 (antithesis of the first antinomy)",
          proof="lean/AuditEpistemology.lean: AEKant.ANTINOMYANTITHESIS"),
    Axiom("GEOMETRY", "We know a priori which geometry space has.", "Gw",
          lambda w: w["Gw"],
          sources="Kant 1787, B40-41"),
    Axiom("GEOMETRYIDEAL", 'If we know a priori which geometry space has, space and time are forms of intuition.', "Gw → Ik",
          lambda w: not w["Gw"] or w["Ik"],
          sources="Kant 1783, sec. 9-13",
          proof="lean/AuditEpistemology.lean: AEKant.GEOMETRYIDEAL"),
    Axiom("GEOMETRYAPRIORI", "If we know a priori which geometry space has, we have some a priori "
          "knowledge.",
          "Gw → Ap", lambda w: not w["Gw"] or w["Ap"],
          proof="lean/Reasons.lean: APriori.GEOMETRYAPRIORI"),
    Axiom("ONLYFORMS", "If space and time are forms of intuition, they are not also features of "
          "things in themselves.", "Ik → ¬Td", lambda w: not w["Ik"] or not w["Td"],
          sources="Kant 1781, A26/B42; denied: Trendelenburg 1840, 2nd ed. 1862 (neglected alternative)",
          proof="lean/AuditEpistemology.lean: AEKant.ONLYFORMS"),
    Axiom("KNOWINTUITION", "We know objects only as they appear to us in space and time: concepts "
          "without intuitions are empty.", "Kx", lambda w: w["Kx"],
          sources="Kant 1781, A51/B75"),
    Axiom("HUMILITY", "If so, and things in themselves are not in space and time, we cannot know "
          "things as they are in themselves.", "Kx ∧ ¬Td → ¬Kt",
          lambda w: not (w["Kx"] and not w["Td"]) or not w["Kt"],
          sources="Kant 1787, Bxxv-xxvi",
          proof="lean/AuditEpistemology.lean: AEKant.HUMILITY"),
    Axiom("AFFECTION", "We know that things in themselves affect us, causing our sensations.",
          "Ty", lambda w: w["Ty"],
          sources="Kant 1783, sec. 13 remark II; Jacobi 1787"),
    Axiom("AFFECTKNOW", "If so, we know something of things as they are in themselves.",
          "Ty → Kt", lambda w: not w["Ty"] or w["Kt"],
          sources="Jacobi 1787 (appendix on transcendental idealism)",
          proof="lean/AuditEpistemology.lean: AEKant.AFFECTKNOW"),
]

# One name per response; a position joins the responses it makes.
LABELS = {
    frozenset({"AFFECTION"}): "transcendental idealism: we do not know that things in themselves "
                              "affect us (Kant 1781; Allison 2004)",
    frozenset({"AFFECTKNOW"}): "transcendental idealism with humility: knowing that things affect "
                               "us is not knowing them as they are in themselves (Langton 1998)",
    frozenset({"HUMILITY"}): "knowledge of the thing in itself from within, as will, though not "
                             "through outer intuition (Schopenhauer 1819)",
    frozenset({"KNOWINTUITION"}): "the intellect knows things in themselves: forms of intuition "
                                  "for appearances, pure concepts for things as they are (Kant "
                                  "1770)",
    frozenset({"ANTINOMYTHESIS", "GEOMETRY"}): "transcendental realism: the thesis argument fails, "
                                               "and which geometry space has is not known a "
                                               "priori (Russell 1914; Reichenbach 1928)",
    frozenset({"ANTINOMYTHESIS", "GEOMETRYIDEAL"}): "transcendental realism: the thesis argument fails, "
                                                    "and a priori geometry does not need forms of "
                                                    "intuition",
    frozenset({"ANTINOMYTHESIS", "ONLYFORMS"}): "neglected alternative: space is both our form of "
                                                "intuition and a feature of things in themselves, "
                                                "and the thesis argument fails (Trendelenburg "
                                                "1840)",
    frozenset({"ANTINOMYANTITHESIS", "GEOMETRY"}): "transcendental realism: the world had a start "
                                                   "in time, and which geometry space has is not "
                                                   "known a priori",
    frozenset({"ANTINOMYANTITHESIS", "GEOMETRYIDEAL"}): "transcendental realism: the world had a "
                                                        "start in time, and a priori geometry "
                                                        "does not need forms of intuition",
    frozenset({"ANTINOMYANTITHESIS", "ONLYFORMS"}): "neglected alternative: space is both our form "
                                                    "of intuition and a feature of things in "
                                                    "themselves, and the world had a start in time",
}
MODIFIERS = {
    "GEOMETRYAPRIORI": "a priori geometry without a priori knowledge",
}
NAME = namer(LABELS, MODIFIERS)
# The neglected alternative with a start in time has no sure holder: a label, not a view.
UNNAMED = {frozenset({"ANTINOMYANTITHESIS", "ONLYFORMS"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
