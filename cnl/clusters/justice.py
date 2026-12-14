"""Atlas English for the justice cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, Adv

N("market income"); N("natural talent"); N("thing"); N("person", "people")
N("pattern")
N("distribution of holdings", "distributions of holdings")
N("principle"); N("basis", "bases")
A("just")
AP("chosen behind the veil of ignorance")
PN("basic desert"); PN("the basic structure of society")
V1("exist"); V1("need", "continual interference with holdings and transfers")
V2("deserve"); V2("earn"); V2("underlie"); V2("fit"); V2("keep"); V2("transfer")
V2("justly possess"); V2("govern")
Adv("freely")

_DD = "every person deserves every market income that that person earns"
_PP = ("some pattern is such that it is necessary that every just distribution "
       "of holdings fits that pattern")
_LI = ("every thing that some person justly possesses is such that that person is permitted to "
       "freely transfer that thing")
_VI = ("every just principle is chosen behind the veil of ignorance and every principle that is "
       "chosen behind the veil of ignorance is just")
_BJ = "every just principle governs the basic structure of society"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MERIT": _s(_DD),
    "BASES": "It is necessary that every person that deserves some thing deserves every basis "
             "that underlies that thing.",
    "LOTTERY": "No person deserves some natural talent that that person has.",
    "INCOMEDESERT": f"If {_DD}, then basic desert exists.",
    "PATTERNED": _s(_PP),
    "LIBERTY": _s(_LI),
    "LIBERTYUPSETS": f"If {_PP} and {_LI}, then keeping that pattern needs continual "
                     "interference with holdings and transfers.",
    "NOINTERFERE": "Every pattern is such that if it is necessary that every "
                   "just distribution of holdings fits that pattern, then keeping that pattern "
                   "does not need continual interference with holdings and transfers.",
    "VEILSTRUCTURE": f"If {_VI}, then {_BJ}.",
    "STRUCTUREPATTERN": f"If {_BJ}, then {_PP}.",
    "VEIL": _s(_VI),
}

HIDDEN = {
    "INCOMEFROMTALENT": "Some person is such that some natural talent that that person has "
                        "is such that both that natural talent is a basis and that natural "
                        "talent underlies some market income that that person earns.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): BASES says 'needs', read as necessity. Without T "
             "the BASES-LOTTERY-MERIT conflict does not hold.",
    "MERIT": "'People deserve their market income' is read as universal (the atom layer "
             "uses it so); 'their' becomes 'every market income that that person earns'.",
    "BASES": "'the bases of X' becomes 'every basis that underlies that thing'. A plain "
             "'every thing that underlies that thing' binds 'that thing' to itself.",
    "LOTTERY": "'No one deserves their natural talents' becomes: no person deserves some "
               "natural talent that that person has.",
    "INCOMEDESERT": "'basic desert exists' uses a name 'basic desert', shared with the atom De "
                    "of the punishment cluster only by wording.",
    "INCOMEFROMTALENT": "Hidden: MERIT, BASES and LOTTERY conflict only if some person's "
                        "market income has, as a basis, a natural talent of that person. "
                        "This is Rawls's premise that income depends on talents; no claim "
                        "states it.",
    "PATTERNED": "'Justice needs what people hold to fit a pattern of distribution' is read as "
                 "one pattern: some pattern is such that, necessarily, every just distribution "
                 "of holdings fits it. 'a pattern of distribution' becomes 'pattern' (the noun "
                 "needs a one-word head for 'that pattern'). The one-pattern reading lets "
                 "LIBERTYUPSETS and NOINTERFERE refer to 'the pattern'.",
    "LIBERTY": "'may' is deontic permission. 'justly hold' becomes 'justly possess' (one verb; "
               "'hold' is already a one-place verb). Read per thing: every thing a person "
               "justly possesses is such that the person may freely transfer it.",
    "LIBERTYUPSETS": "'keeping the pattern' is an act type with 'that pattern' bound by the "
                     "antecedent's 'some pattern' (donkey). 'needs continual interference "
                     "with holdings and transfers' is one opaque predicate of that act type.",
    "NOINTERFERE": "'Either not P or not I' about 'the pattern' becomes: every pattern is such "
                   "that if justice needs it, keeping it does not need continual interference. "
                   "Same truth conditions; Atlas English has no clause negation.",
    "VEIL": "'The just principles are those chosen behind a veil of ignorance' becomes "
            "identity of extension in both directions. 'a veil' becomes 'the veil' inside "
            "one predicate.",
    "VEILSTRUCTURE": "'the principles of justice' is 'every just principle'.",
}
