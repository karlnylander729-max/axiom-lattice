"""Atlas English for the forms cluster."""
from cnl.lexicon import N, A, V2, add

N("universal"); N("place"); N("property", "properties")
A("transcendent")
V2("instantiate"); V2("correspond", "to")
add("be wholly located in", "V2", 'v2be "wholly located in"')

_UA = "some universal exists"
_UU = "some universal that no thing instantiates exists"
_UB = "some transcendent universal exists"
_FS = ("every transcendent universal is such that that universal instantiates that "
       "universal")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "UNIVERSALS": _s(_UA),
    "UNINSTANTIATED": f"{_s(_UA)[:-1]} and {_UU}.",
    "NOWHERE": f"If {_UU}, then {_UB}.",
    "IMMANENTLOCATION": f"If {_UA} and no transcendent universal exists, then every universal "
                        "is wholly located in at least two places.",
    "NOMULTILOCATION": "It is necessary that no thing is wholly located in at least two places.",
    "ABSTRACTNONNATURAL": "No transcendent universal is natural.",
    "SELFPREDICATION": _s(_FS),
    "THIRDMAN": f"If {_FS}, then not every property is such that the transcendent universal "
                "that corresponds to that property exists.",
}

HIDDEN = {
    "ONEFORMEACH": f"If {_UB}, then every property is such that the transcendent universal "
                   "that corresponds to that property exists.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): NOMULTILOCATION says 'nothing can', read as "
             "necessity. Without T it says nothing about the actual world.",
    "UNIVERSALS": "The gloss 'one and the same property is had by many things' is the meaning "
                  "of 'universal' and is dropped. Same sentence as Ua in properties.",
    "UNINSTANTIATED": "'have no instances' becomes 'that no thing instantiates'. The example "
                      "(perfect equality) is dropped.",
    "NOWHERE": "The reason 'would be in no place and at no time' is dropped; the claim is the "
               "conditional.",
    "IMMANENTLOCATION": "The claim is the 'and so' conclusion 'in two or more places at once'; "
                        "the step 'each is wholly located in each of its instances' is its "
                        "reason and is dropped. 'At once' is the evaluation point (one time). "
                        "As in the original, the conclusion is said of every universal, also "
                        "of one with a single instance.",
    "NOMULTILOCATION": "'Nothing can' becomes 'it is necessary that no thing'.",
    "ABSTRACTNONNATURAL": "'Would make non-natural facts' becomes 'is not natural' of the "
                          "universal itself, so that it meets NATONLY ('every thing that "
                          "exists is natural'). The gloss 'outside space and time' is dropped.",
    "SELFPREDICATION": "'has the property it is' becomes 'instantiates itself'. The example "
                       "(largeness is large) is dropped.",
    "THIRDMAN": "The regress (largeness and the large things are many large things, so a further "
                "universal exists over them) is the reason and is dropped. 'There is no single "
                "transcendent universal for each property' is kept as it is: not every property "
                "has exactly one transcendent universal ('the' is Russellian). This is weaker "
                "than the atom (not (Ub and Fs)): the regress multiplies forms, it does not "
                "remove them. See ONEFORMEACH.",
    "ONEFORMEACH": "Hidden: the atom layer reads THIRDMAN as 'no transcendent universal exists if "
                   "they self-predicate'. The regress gives that only with Plato's uniqueness "
                   "thesis: if transcendent universals exist, each property has exactly one. "
                   "Parmenides 132b ('each form will no longer be one for you, but unlimited "
                   "in multitude') attacks exactly this premise.",
}
