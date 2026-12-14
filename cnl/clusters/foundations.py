"""Atlas English for the foundations cluster."""
from cnl.lexicon import N, A, AP, PN, V1, add

N("law of logic", "laws of logic"); N("number"); N("set"); N("structure"); N("fact")
N("object"); N("constructive proof"); N("thing")
N("game played with symbols by rules", "games played with symbols by rules")
A("mathematical"); A("arithmetical"); A("true")
AP("literally true")
PN("arithmetic"); PN("mathematics"); PN("logic"); PN("logic alone"); PN("excluded middle")
V1("prove", "that infinitely many things exist")
V1("fix", "which sets the numbers are")
add("be part of", "V2", 'v2be "part of"')
add("be about", "V2", 'v2be "about"')
add("be a place in", "V2", 'v2be ("a" ++ "place" ++ "in")')

_LA = "arithmetic is part of logic"
_KO = "every mathematical statement that is true has some constructive proof"
_FG = ("mathematics is a game played with symbols by rules and no mathematical statement is "
       "about some thing")
_NT = "every number is a set"
_WO = "some fact fixes which sets the numbers are"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LOGICISM": _s(_LA),
    "LOGICINFINITY": f"If {_LA}, then logic alone proves that infinitely many things exist.",
    "LOGICNOEXISTENCE": "Logic alone does not prove that infinitely many things exist.",
    "FORMALISM": f"{_s(_FG)[:-1]} and no number is a set and no structure is such that "
                 "mathematics is about that structure.",
    "LOGICNOTGAME": f"If {_LA}, then arithmetic is such that either arithmetic is not a game played with symbols by "
                    "rules or some arithmetical statement is about some thing.",
    "INTUITIONISM": f"{_s(_KO)[:-1]} and not every mathematical object is a set and "
                    "mathematics is such that either mathematics is not a game played with "
                    "symbols by rules or some mathematical statement is about some thing.",
    "INTUITIONISTLEM": f"If {_KO}, then excluded middle is not a law of logic.",
    "SETFOUNDATION": "Every number is a mathematical object and every mathematical object is "
                     "a set.",
    "WHICHSETS": f"If {_NT}, then {_WO}.",
    "NOFACT": "No fact fixes which sets the numbers are.",
    "STRUCTURALISM": "Mathematics is about some structure and every number is a place in some structure and not every mathematical "
                     "object is a set and some mathematical statement that is true has no "
                     "constructive proof.",
    "LOGICNOTSTRUCT": f"If {_LA}, then no number is a place in some structure.",
    "FORMALISMNOTRUTH": f"If {_FG}, then no mathematical statement is literally true.",
}

HIDDEN = {
    "SOMENUMBER": "Some number exists.",
    "ARITHMETICGAME": "If mathematics is a game played with symbols by rules, then arithmetic "
                      "is a game played with symbols by rules.",
    "ARITHMETICMATH": "Every arithmetical statement is a mathematical statement.",
}

NOTES = {
    "LOGICISM": "The colon gloss 'it follows from laws of logic and definitions alone' is "
                "dropped: 'follows from ... alone' needs derivability, which the grammar lacks. "
                "'part of' is the copular two-place verb of the core lexicon.",
    "LOGICINFINITY": "'infinitely many' is not a quantifier of the grammar. 'proves that "
                     "infinitely many things exist' is one opaque predicate of the name 'logic "
                     "alone'. The reason 'since every number has a successor' is dropped: "
                     "without a cardinality quantifier it cannot be a checked argument.",
    "FORMALISM": "The colon gloss is content (atoms Fg, not Nt, not Us), so all parts are "
                 "kept. 'its statements are not about anything' becomes 'no mathematical "
                 "statement is about some thing'. 'numbers are not sets' becomes 'no number is "
                 "a set'; it conflicts with SETFOUNDATION only if some number exists (see "
                 "SOMENUMBER). 'not about structures' becomes 'no structure is such that "
                 "mathematics is about that structure' (copular verbs have no negation).",
    "LOGICNOTGAME": "'not both A and B' becomes 'if A, then not B'. 'a game about nothing' is "
                    "spelled out as in FORMALISM, now of arithmetic. The reason 'laws of logic "
                    "are literally true' is dropped. The claim is about arithmetic, FORMALISM "
                    "about mathematics: see ARITHMETICGAME and ARITHMETICMATH.",
    "INTUITIONISM": "'true only if it has a constructive proof' becomes 'every mathematical "
                    "statement that is true has some constructive proof'. 'not a game ... "
                    "whose statements are about nothing' is the negation of FORMALISM's "
                    "conjunction (either not a game or some statement is about something); the "
                    "grammar has no 'whose'.",
    "INTUITIONISTLEM": "'If so' is the first sentence of INTUITIONISM (atom Ko). The reason "
                       "'we have no construction that proves or refutes every statement' is "
                       "dropped. 'excluded middle is a law of logic' is the logic cluster's "
                       "opaque wording (LEM).",
    "SETFOUNDATION": "'the numbers included' is kept as its own conjunct: every number is a "
                     "mathematical object.",
    "WHICHSETS": "'which sets they are' is an embedded question; the grammar has none. 'fixes "
                 "which sets the numbers are' is one opaque predicate.",
    "NOFACT": "The reason 'rival ways of building them from sets serve arithmetic equally "
              "well' is dropped: 'equally well' is a comparative the grammar lacks.",
    "STRUCTURALISM": "'a number is a place in a structure' is read as universal: every number "
                     "is a place in some structure. 'true without a constructive proof' "
                     "becomes 'some mathematical statement that is true has no constructive "
                     "proof'.",
    "LOGICNOTSTRUCT": "'not both part of logic and about mere places in a structure' becomes "
                      "'if part of logic, then no number is a place in some structure'. "
                      "'mere' is dropped (the place predicate is STRUCTURALISM's); the reason "
                      "'logicism takes numbers to be logical objects' is dropped.",
    "FORMALISMNOTRUTH": "'a game about nothing' is FORMALISM's first two conjuncts. "
                        "'literally true' is an opaque adjective.",
    "SOMENUMBER": "Hidden: FORMALISM and LOGICNOTSTRUCT say 'no number is ...'; SETFOUNDATION "
                  "and STRUCTURALISM say 'every number is ...'. They conflict only if some "
                  "number exists. A formalist can deny it (numbers are not objects at all); "
                  "the atom layer reads 'numbers are not sets' as 'not every number is a set'.",
    "ARITHMETICGAME": "Hidden: LOGICNOTGAME speaks of arithmetic, FORMALISM of mathematics; "
                      "the atom Fg covers both. The game view of mathematics must carry over "
                      "to arithmetic.",
    "ARITHMETICMATH": "Hidden: with ARITHMETICGAME, needed for [FORMALISM, LOGICISM, "
                      "LOGICNOTGAME]: a statement of arithmetic is a mathematical statement.",
    "NEWCONFLICT": "NEW [LOGICISM, LOGICNOTSTRUCT, NOFACT, STRUCTURALISM, WHICHSETS] is the "
                   "atom conflict [LOGICISM, LOGICNOTSTRUCT, STRUCTURALISM] reached without "
                   "SOMENUMBER: NOFACT and WHICHSETS give 'not every number is a set', so some "
                   "number exists. Real, and not minimal at the level of claims.",
}
