"""Atlas English for the transcendental cluster."""
from cnl.lexicon import N, AP, PN, V2, V1have, add

N("statement"); N("sensation")
N("thing in itself", "things in themselves")
N("appearance in space and time", "appearances in space and time")
PN("space and time", plural=True); PN("the world in space and time")
PN("the geometry of space")
AP("features of things in themselves"); AP("forms of intuition")
V1have("a start in time")
V2(("know", "knew", "known")); V2("cause")
add("be about", "V2", 'v2be "about"')
add("know a priori", "VS",
    '{s = \\\\a => fin (irr "know" "knew" "known") ! a ++ "a" ++ "priori" ; '
    'inf = "know" ++ "a" ++ "priori" ; ger = "knowing" ++ "a" ++ "priori"}')

_TD = "space and time are features of things in themselves"
_GW = ("some statement that is about the geometry of space is such that we know a priori "
       "that that statement is true")
_IK = "space and time are forms of intuition"
_KX = "every object that we know is an appearance in space and time"
_TY = "we know that some thing in itself causes some sensation that we have"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "ANTINOMYTHESIS": f"If {_TD}, then the world in space and time has a start in time.",
    "ANTINOMYANTITHESIS": f"If {_TD}, then the world in space and time does not have a start "
                          "in time.",
    "GEOMETRY": _s(_GW),
    "GEOMETRYIDEAL": f"If {_GW}, then {_IK}.",
    "GEOMETRYAPRIORI": f"If {_GW}, then some statement is such that we know a priori that that "
                       "statement is true.",
    "ONLYFORMS": f"If {_IK}, then space and time are not features of things in themselves.",
    "KNOWINTUITION": _s(_KX),
    "HUMILITY": f"If {_KX} and space and time are not features of things in themselves, then "
                "it is necessary that we know no thing in itself.",
    "AFFECTION": _s(_TY),
    "AFFECTKNOW": f"If {_TY}, then we know some thing in itself.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): HUMILITY says 'cannot know', read as 'it is "
             "necessary that we know no thing in itself'. Without T it says nothing about the "
             "actual world, and the conflict with AFFECTKNOW does not hold.",
    "ANTINOMYTHESIS": "'space and time' is one plural name: the atoms never separate them. "
                      "'the world in space and time' is a proper name ('the world' would read "
                      "as a Russellian description over possible worlds). 'had a start in "
                      "time' loses its past tense: 'has a start in time' is timeless. The "
                      "bundled 'the world in them is a whole given in itself' is a step of the "
                      "argument, and the reason (an infinite past series could not have been "
                      "completed) is dropped.",
    "ANTINOMYANTITHESIS": "As ANTINOMYTHESIS. The reason (nothing in an empty time could "
                          "explain why it started then) is dropped.",
    "GEOMETRY": "'We know a priori which geometry space has' becomes 'some statement that is "
                "about the geometry of space is such that we know a priori that that statement "
                "is true' ('which' questions are outside the grammar). Lost: that the known "
                "statement settles which geometry it is. 'know a priori' is the apriori and "
                "language entry.",
    "GEOMETRYAPRIORI": "FINDING: true by form alone. The consequent is the apriori wording of "
                       "Ap, and the GEOMETRY wording entails it. The claim is analytic, as "
                       "its Lean proof suggests.",
    "ONLYFORMS": "'they are not also features of things in themselves'. With 'space and time' "
                 "as one name, the consequent is exactly the negation of Td.",
    "KNOWINTUITION": "'We know objects only as they appear to us in space and time' becomes "
                     "'every object that we know is an appearance in space and time'. This "
                     "reads Kant's 'as they appear' as 'what we know is an appearance'. The "
                     "gloss 'concepts without intuitions are empty' is dropped.",
    "HUMILITY": "'things in themselves are not in space and time' is the negation of Td. "
                "'cannot know things as they are in themselves' becomes 'it is necessary that "
                "we know no thing in itself'.",
    "AFFECTION": "'things in themselves affect us, causing our sensations' becomes 'some thing "
                 "in itself causes some sensation that we have' (no 'us' or 'our' in the "
                 "grammar; 'affect' is read as the causing).",
    "AFFECTKNOW": "'we know something of things as they are in themselves' becomes 'we know "
                  "some thing in itself'. This uses the same 'know' (objectual) as HUMILITY; "
                  "Jacobi's 'something of' (partial knowledge) is read as knowing some thing in itself, "
                  "a stronger reading than the original.",
}
