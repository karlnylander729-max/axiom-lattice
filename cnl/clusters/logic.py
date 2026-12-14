"""Atlas English for the logic cluster."""
from cnl.lexicon import N, A, AP, PN, add

N("law of logic", "laws of logic"); N("contradiction"); N("number"); N("statement")
A("true")
AP("enough for a heap"); AP("rationally revisable because of experience")
PN("excluded middle"); PN("explosion")
PN("the liar sentence"); PN("the truth predicate")
A("meaningful"); A("transparent")
add("know a priori", "VS",
    '{s = \\\\a => fin (irr "know" "knew" "known") ! a ++ "a" ++ "priori" ; '
    'inf = "know" ++ "a" ++ "priori" ; ger = "knowing" ++ "a" ++ "priori"}')

_EL = "excluded middle is a law of logic"
_EC = "explosion is a law of logic"
_CUT = ("some number is such that both the successor of that number is enough for a heap "
        "and that number is not enough for a heap")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LEM": _s(_EL),
    "EXPLOSION": _s(_EC),
    "LIARCONTRADICTION": f"If {_EL} and the liar sentence is meaningful and the truth "
                         "predicate is transparent, then some contradiction is true.",
    "NOTRIVIALITY": f"If {_EC}, then no contradiction is true.",
    "SORITESLEM": f"If {_EL} and some heap exists, then {_CUT}.",
    "EXCEPTIONALISM": f"If {_EL}, then both we know a priori that {_EL} and excluded middle "
                      "is not rationally revisable because of experience.",
    "REVISABLELOGIC": "If every statement is rationally revisable because of experience, then "
                      "every law of logic is rationally revisable because of experience.",
}

ARGUMENTS = {
    "SORITESLEM": [
        "Not every number is such that if the successor of that number is enough for a heap, "
        "then that number is enough for a heap.",
        f"So, {_CUT}.",
    ],
    "NOTRIVIALITY": [
        f"If {_EC} and some contradiction is true, then every statement is true.",
        "Not every statement is true.",
        f"So, if {_EC}, then no contradiction is true.",
    ],
}

NOTES = {
    "LEM": "'Excluded middle' is a name of the principle, and 'is a law of logic' an opaque "
           "predicate. The gloss ''S or not S' holds for every statement S' is dropped: the "
           "compiled FOL is classical, so the schema would be true by form alone and could "
           "not be denied (INTUITIONISTLEM). The same holds for EXPLOSION and its gloss.",
    "LIARCONTRADICTION": "The claim is the conclusion 'some contradiction is true'; the step "
                         "'the liar is both true and false' is dropped. The liar reasoning "
                         "needs self-reference and the T-schema as content, which the grammar "
                         "lacks (see the truth cluster). 'transparent truth' uses the truth "
                         "cluster's name 'the truth predicate'.",
    "NOTRIVIALITY": "The reason 'otherwise every statement would be true' goes to ARGUMENTS. "
                    "The argument needs the premise 'not every statement is true' "
                    "(non-triviality), which the claim leaves implicit.",
    "SORITESLEM": "'n + 1 grains make a heap and n grains do not' uses the vagueness cluster "
                  "wording (successor, 'enough for a heap'). The reason ('classical reasoning "
                  "from not every number is tolerated') goes to ARGUMENTS: the step is valid in "
                  "the classical FOL that Atlas English compiles to. The role of excluded "
                  "middle in that step cannot show: the antecedent 'excluded middle is a law "
                  "of logic' is opaque.",
    "EXCEPTIONALISM": "'it is known a priori' becomes 'we know a priori that excluded middle "
                      "is a law of logic' (the apriori cluster's 'know a priori'). 'no "
                      "experience could rationally revise it' uses the apriori cluster's "
                      "opaque predicate 'rationally revisable because of experience'.",
    "REVISABLELOGIC": "'any statement could' is the universal reading (Quine: no statement is "
                      "immune), as in REVISABLE. 'so could the laws of logic' becomes 'every "
                      "law of logic is rationally revisable because of experience'. Excluded "
                      "middle is not said to be a statement, so REVISABLE alone does not reach "
                      "it: the conflict runs through this claim.",
}
