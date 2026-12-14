"""Atlas English for the gender_categories cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2

N("woman", "women"); N("person", "people"); A("social"); N("position")
N("trans woman", "trans women"); N("gender category", "gender categories")
N("concept of woman", "concepts of woman")
A("acceptable")
AP("the best definition of woman")
PN("the hierarchy analysis"); PN("our present gender concepts", plural=True)
V1("define", "gender terms so that they best help to end gender injustice")
V1("help", "best to end gender injustice")
V1("work", "toward a society without gender categories")
V1("value", "being women or men")
V2("keep", "the present meaning of"); V2("occupy"); V2("apply", "to")

_GA = "we ought to define gender terms so that they best help to end gender injustice"
_HG = "the hierarchy analysis is the best definition of woman"
_WS = ("some social position is such that every woman is such that in virtue of the fact that "
       "that woman occupies that position, that woman is a woman")
_NOTKG = ("every gender category is such that we ought not to keep the present meaning of "
          "that gender category")

CLAIMS = {
    "AMELIORATE": f"{_GA[0].upper() + _GA[1:]} and {_NOTKG}.",
    "KEEPMEANING": "Every gender category is such that we ought to keep the present meaning of "
                   "that gender category.",
    "HIERARCHY": f"If {_GA}, then {_HG}.",
    "HIERARCHYSHARED": f"If {_HG}, then {_WS}.",
    "HIERARCHYEND": f"If {_HG}, then we ought to work toward a society without gender "
                    "categories.",
    "LIVEDCATEGORIES": "We ought not to work toward a society without gender categories.",
    "INCLUSION": "Every acceptable concept of woman applies to every trans woman.",
    "HIERARCHYEXCLUDES": "Some trans woman is such that the hierarchy analysis does not apply "
                         "to that trans woman.",
}

ARGUMENTS = {
    "AMELIORATE": [_GA[0].upper() + _GA[1:] + ".",
                   "Our present gender concepts do not help best to end gender injustice.",
                   "so, " + _NOTKG + "."],
    "LIVEDCATEGORIES": ["Many people value being women or men.",
                        "so, we ought not to work toward a society without gender categories."],
}

HIDDEN = {
    "SOMEGENDERCATEGORY": "Some gender category exists.",
    "BESTISACCEPTABLE": f"If {_HG}, then the hierarchy analysis is an acceptable concept of "
                        "woman.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D: each conflict sets a duty against its negation ('ought to keep' vs 'ought to "
             "not keep'; 'ought to work toward' vs 'ought not to work toward').",
    "AMELIORATE": "The claim asserts both duties (atom formula Ga ∧ ¬Kg). The ameliorative "
                  "duty is one opaque predicate: purpose clauses ('so that they best help to "
                  "end') are not in the grammar. The premise 'our present gender concepts do "
                  "not' goes to ARGUMENTS; the step is open there, because it needs a bridge "
                  "from the purpose clause to keeping meanings that the claim does not state. "
                  "The label 'ameliorative project' is dropped.",
    "SOMEGENDERCATEGORY": "Hidden: AMELIORATE and KEEPMEANING quantify over gender "
                          "categories; their duties clash only if some gender category exists.",
    "KEEPMEANING": "'keep gender categories with their present meaning' becomes 'keep the "
                   "present meaning of' each gender category (same predicate as the race "
                   "cluster).",
    "HIERARCHY": "'the best definition of woman' is one predicate; the quotation marks around "
                 "'woman' are dropped (no quotation in the grammar). 'so' resolved to the "
                 "ameliorative duty.",
    "HIERARCHYSHARED": "'On the hierarchy analysis' is read, as the atom layer reads it, as "
                       "'if the hierarchy analysis is the best definition of woman'. A closer "
                       "reading ('according to the analysis') is an intensional operator the "
                       "grammar lacks. The colon gloss (subordination because of female "
                       "bodily features) is dropped. The consequent is the gender cluster's "
                       "'single social position' sentence, word for word.",
    "HIERARCHYEND": "The antecedent 'being a woman is being subordinated' is the hierarchy "
                    "analysis; it is written as HIERARCHY's consequent, as the atom layer "
                    "does. The middle step (the goal is a society where no one is a woman in "
                    "that sense) is dropped.",
    "LIVEDCATEGORIES": "The claim is the duty after 'so'; 'many people value being women or "
                       "men' goes to ARGUMENTS ('live by' and 'trans people among them' are "
                       "dropped there). The step is open: the claim's reason does not entail "
                       "the duty.",
    "INCLUSION": "'An acceptable concept of woman' is generic-indefinite, read as 'every'. "
                 "'counts trans women as women' becomes 'applies to every trans woman'.",
    "HIERARCHYEXCLUDES": "The claim is the unconditional conclusion: the hierarchy analysis "
                         "leaves out some trans woman. The reason (it counts as women only "
                         "people seen as female and subordinated for it) is dropped. The atom "
                         "formula Hg → ¬Ti needs BESTISACCEPTABLE.",
    "BESTISACCEPTABLE": "Hidden: the atom layer writes HIERARCHYEXCLUDES as Hg → ¬Ti. In the "
                        "claims' own words the analysis leaves out a trans woman, and INCLUSION "
                        "says every acceptable concept includes every trans woman. They clash "
                        "with 'the best definition' only if the best definition is an "
                        "acceptable concept of woman. Rejecting this bridge is one way out "
                        "(the best definition for ending injustice need not be the acceptable "
                        "concept for inclusion).",
}
