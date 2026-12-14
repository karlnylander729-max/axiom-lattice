"""Atlas English for the language cluster."""
from cnl.lexicon import N, PN, V1, V2, add

N("thought content"); N("thought about water", "thoughts about water")
N("brain in a vat", "brains in vats")
PN("water"); PN("the environment")
V2("depend", "on")
add("know a priori", "VS",
    '{s = \\\\a => fin (irr "know" "knew" "known") ! a ++ "a" ++ "priori" ; '
    'inf = "know" ++ "a" ++ "priori" ; ger = "knowing" ++ "a" ++ "priori"}')

_EX = "thought contents depend on the environment"
_PA = ("every thought content that we have is such that we know a priori that we have that "
       "thought content")
_EA = f"we can know a priori that {_EX}"
_WT = ("we can know a priori that we are such that if we have some thought about water, then "
       "water exists")
_AW = "we can know a priori that water exists"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "EXTERNALISM": _s(_EX),
    "PRIVACCESS": _s(_PA),
    "EXAPRIORI": f"If {_EX}, then {_EA}.",
    "WATERCONDITIONAL": f"If {_EA}, then {_WT}.",
    "APRIORIWATER": f"If {_WT} and {_PA}, then {_AW}.",
    "NOAPWATER": "It is necessary that we do not know a priori that water exists.",
    "SEMANTICNOBIV": f"If {_EX} and {_PA}, then we know that we are not brains in vats.",
}

NOTES = {
    "EXTERNALISM": "'Thought content depends on the environment' is a generic (bare plural). "
                   "It compiles to one opaque generic atom, so no instance follows from it.",
    "PRIVACCESS": "'We know our own thought contents a priori' becomes: for every thought "
                  "content that we have, we know a priori that we have it. 'know a priori' is "
                  "one attitude verb, separate from 'know'.",
    "EXAPRIORI": "'knowable a priori' becomes 'we can know a priori' (possibility over "
                 "accessible worlds). 'it' is spelled out as the EXTERNALISM sentence.",
    "WATERCONDITIONAL": "An attitude verb takes one clause, not 'if A, then B'. The conditional "
                        "is embedded as 'we are such that if A, then B' (the subject is "
                        "idle). 'thoughts about water' becomes 'some thought about water'.",
    "APRIORIWATER": "'A priori knowledge of the water conditional' is read as 'we can know a "
                    "priori ...' (as in WATERCONDITIONAL), as the atom layer does (one atom "
                    "Wt). 'give a priori knowledge' becomes 'we can know a priori'. The "
                    "parenthetical reason (transmission across known entailment) is dropped. "
                    "'a priori access' is the PRIVACCESS sentence. Lost: the access premise "
                    "McKinsey needs is that we know a priori that we have some thought about "
                    "water; PRIVACCESS gives it only if we have one.",
    "NOAPWATER": "'cannot know' becomes 'it is necessary that we do not know' (the dual of "
                 "'can').",
    "SEMANTICNOBIV": "'let us know' becomes 'we know' (actual knowledge), the negation of "
                     "the epistemology cluster's NOBIV sentence.",
}
