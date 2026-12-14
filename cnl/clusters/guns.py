"""Atlas English for the guns cluster."""
from cnl.clusters.war import _KI
from cnl.lexicon import N, A, PN, V1, V2, V3, V1have

N("adult"); N("state"); N("person", "people"); N("gun"); N("armed citizenry", "armed citizenries")
A("law-abiding")
PN("more guns in private hands", plural=True); PN("more deaths from guns", plural=True)
V1have("a right to own a gun"); V1have("a right to own a gun for self-defence")
V1("help", "protect a people against a government that turns tyrannical")
V1("ban", "most private ownership of guns")
V2(("lead", "led", "led"), "to")
V3(("make", "made", "made"), "get a licence after a background check before owning")


def _s(text):
    return text[0].upper() + text[1:] + "."


_UR = "every law-abiding adult has a right to own a gun"
_UH = ("every armed citizenry helps protect a people against a government that turns "
       "tyrannical")
_UY = "more guns in private hands lead to more deaths from guns"
_BAN = "every state is {} to ban most private ownership of guns"
_LIC = ("every state is such that every {} is such that that state is {} to make that {} get "
        "a licence after a background check before owning some gun")

CLAIMS = {
    "MEANSRIGHT": f"If {_KI}, then every law-abiding adult has a right to own a gun for "
                  "self-defence.",
    "TYRANNY": _s(_UH),
    "TYRANNYRIGHT": f"If {_UH}, then {_UR}.",
    "MOREGUNS": _s(_UY),
    "SAFETYBAN": f"If {_UY}, then {_BAN.format('permitted')}.",
    "RIGHTBARSBAN": f"If {_UR}, then {_BAN.format('forbidden')}.",
    "MONOPOLY": "No law-abiding adult has a right to own a gun.",
    "LICENSING": _s(_LIC.format("person", "permitted", "person")),
    "NOLICENCE": f"If {_UR}, then {_LIC.format('law-abiding adult', 'forbidden', 'adult')}.",
}

HIDDEN = {
    "STATEEXISTS": "Some state exists.",
    "ADULTEXISTS": "Some law-abiding adult exists.",
    "ADULTPERSON": "Every law-abiding adult is a person.",
    "FORSELFDEFENCE": "Every law-abiding adult that has a right to own a gun for self-defence "
                      "has a right to own a gun.",
}

NOTES = {
    "MEANSRIGHT": "The antecedent is SELFDEFENCE of war, word for word (atom Ki). 'law-abiding "
                  "adults have a right' is read as universal: every law-abiding adult. The "
                  "reason 'a right to defend life includes a right to effective means' is "
                  "dropped. 'for self-defence' is kept in the predicate; see FORSELFDEFENCE.",
    "FORSELFDEFENCE": "Hidden: MEANSRIGHT gives a right to own a gun for self-defence; the "
                      "other claims speak of a plain right to own a gun (one atom Ur). The "
                      "bridge is close to analytic, but Atlas English treats both rights as "
                      "opaque predicates, so it must be stated.",
    "TYRANNY": "'Armed citizens' becomes 'every armed citizenry' (one collective per people), "
               "not a bare plural: the same generic in TYRANNY and TYRANNYRIGHT would compile "
               "to two unlinked atoms. 'help protect a people against a government that turns "
               "tyrannical' is one opaque predicate (no control verbs, no 'against' phrases).",
    "TYRANNYRIGHT": "'against tyranny' is read as TYRANNY's predicate, word for word.",
    "MOREGUNS": "UNSUPPORTED in part: comparison between quantities ('more guns lead to more "
                "deaths'). Kept as a relation between two opaque plural names, so the "
                "correlation it asserts has no logical structure. 'by murder, suicide and "
                "accident' is dropped (a list of ways).",
    "SAFETYBAN": "'the state' becomes 'every state': the Russellian 'the state' would assert "
                 "that exactly one state exists. 'ban most private ownership of guns' is one "
                 "opaque predicate; the 'most' inside it is not a quantifier.",
    "RIGHTBARSBAN": "'may not' becomes 'is forbidden to'. 'even to reduce deaths' is dropped: "
                    "the prohibition is unconditional, so the concession adds no content.",
    "MONOPOLY": "'Law-abiding adults do not have a right' becomes 'no law-abiding adult has a "
                "right'. The reason 'protecting people with deadly force is a job for the "
                "state and its police alone' is dropped (no 'alone' over agents).",
    "LICENSING": "'make a person get a licence, after a background check, before owning a "
                 "gun' is one three-place predicate (state, person, gun). 'a person' is read "
                 "as every person.",
    "NOLICENCE": "'them' (law-abiding adults) is kept; 'first' is the 'before owning' of "
                 "LICENSING's predicate. The reason 'a right needs no permission' is dropped.",
    "STATEEXISTS": "Hidden: 'the state may' and 'the state may not' only conflict if some "
                   "state exists.",
    "ADULTEXISTS": "Hidden: 'every law-abiding adult has a right' and 'no law-abiding adult "
                   "has a right' only conflict if some law-abiding adult exists.",
    "ADULTPERSON": "Hidden: LICENSING is about every person, NOLICENCE about law-abiding "
                   "adults.",
}
