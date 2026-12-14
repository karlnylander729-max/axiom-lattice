"""Atlas English for the apriori cluster."""
from cnl.lexicon import N, A, AP, Adv, V2, add

N("statement"); N("agent"); N("concept"); N("experience"); N("hypothesis", "hypotheses")
N("principled distinction between analytic and synthetic truths",
  "principled distinctions between analytic and synthetic truths")
A("mathematical"); A("true"); A("synthetic"); A("analytic"); A("innate")
AP("rationally revisable because of experience"); AP("built from other concepts")
Adv("already")
V2("learn"); V2("use"); V2(("come", "came", "come"), "from")
# "test" is already a noun (induction); the verb gets its own slug, same surface.
add("test verb", "V2", 'v2 (mkV "test") []')
add("know a priori", "VS",
    '{s = \\\\a => fin (irr "know" "knew" "known") ! a ++ "a" ++ "priori" ; '
    'inf = "know" ++ "a" ++ "priori" ; ger = "knowing" ++ "a" ++ "priori"}')

_AP = "some statement is such that we know a priori that that statement is true"
_CL = ("every agent that learns some concept tests some hypothesis that already uses that "
       "concept")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MATHAP": "Every mathematical statement that we know is such that we know a priori that "
              "that statement is true.",
    "MATHSYNTHETIC": "Every mathematical statement is synthetic.",
    "EMPIRICISM": "No synthetic statement is such that we know a priori that that statement "
                  "is true.",
    "APDISTINCTION": f"If {_AP}, then some principled distinction between analytic and "
                     "synthetic truths exists.",
    "REVISABLE": "Every statement is rationally revisable because of experience.",
    "ANALYTICFIXED": "No analytic statement is rationally revisable because of experience.",
    "APUNREV": "Every statement is such that if we know a priori that that statement is true, "
               "then that statement is not rationally revisable because of experience.",
    "CONCEPTLEARN": _s(_CL),
    "LEARNNATIVE": f"If {_CL}, then every concept that is not built from other concepts is "
                   "innate.",
    "CONCEPTEMP": "Every concept comes from some experience.",
}

ARGUMENTS = {
    "MATHSYNTHETIC": [
        "Every mathematical statement is synthetic.",
        "Every mathematical statement that we know is such that we know a priori that that "
        "statement is true.",
        "so, if we know some mathematical statement, then some synthetic statement is such "
        "that we know a priori that that statement is true.",
    ],
}

HIDDEN = {
    "DISTINCTIONHASANALYTIC": "If some principled distinction between analytic and synthetic "
                              "truths exists, then some statement is analytic.",
    "INNATENOTLEARNED": "No innate concept comes from some experience.",
    "SOMEPRIMITIVE": "Some concept is not built from other concepts.",
}

NOTES = {
    "KNOWLEDGE": "Knowledge is written as knowing statements, as in the mathematics cluster "
                 "(MATHKNOW: 'we know some mathematical statement'). 'a priori knowledge' "
                 "becomes 'we know a priori that that statement is true' ('know a priori' is "
                 "the language cluster's entry). Claims about a priori knowledge in general "
                 "(EMPIRICISM, APDISTINCTION, APUNREV) are narrowed to our knowledge.",
    "MATHAP": "'Mathematical knowledge is a priori' becomes: every mathematical statement we "
              "know, we know a priori to be true.",
    "MATHSYNTHETIC": "The claim is 'mathematics is synthetic', read as 'every mathematical "
                     "statement is synthetic'. The colon gloss (the atom form) is a "
                     "consequence, not a reason; it is in ARGUMENTS as a conclusion. It "
                     "follows only with MATHAP: the gloss's 'some a priori knowledge' must be "
                     "the mathematical knowledge.",
    "EMPIRICISM": "'of synthetic truths' becomes 'synthetic statement ... true'. The label "
                  "'moderate empiricism' is dropped.",
    "REVISABLE": "'could rationally be revised because of experience' is one opaque "
                 "predicate, 'rationally revisable because of experience'. The modal 'could' "
                 "is inside the word.",
    "ANALYTICFIXED": "'Analytic truths' becomes 'analytic statement' (the predicate is the "
                     "same for true ones). The atom form Ad -> ¬Im adds the antecedent 'a "
                     "principled distinction exists'; the claim has none. See "
                     "DISTINCTIONHASANALYTIC.",
    "APUNREV": "'A priori knowledge could not be revised' becomes: a statement we know a "
               "priori is not revisable. Revising knowledge is read as revising the "
               "statement known.",
    "CONCEPTLEARN": "Identity of acts ('learning a concept is testing a hypothesis') has no "
                    "form in the grammar. The sentence keeps the necessary condition: every "
                    "agent that learns a concept tests a hypothesis that already uses that "
                    "concept. 'test' as a verb has the slug test_verb because the noun "
                    "'test' owns the slug 'test'.",
    "LEARNNATIVE": "'If so' is replaced by the CONCEPTLEARN sentence. 'not built from others' "
                   "becomes 'not built from other concepts' (one opaque predicate).",
    "CONCEPTEMP": "'All concepts come from experience' becomes 'every concept comes from some "
                  "experience'. The label 'concept empiricism' is dropped.",
    "DISTINCTIONHASANALYTIC": "Hidden: ANALYTICFIXED speaks of analytic statements; "
                              "APDISTINCTION says only that a distinction exists. The atom "
                              "layer reads Ad as both.",
    "INNATENOTLEARNED": "Hidden: LEARNNATIVE says some concepts are innate, CONCEPTEMP that "
                        "all come from experience. They conflict only if innate concepts do "
                        "not come from experience.",
    "SOMEPRIMITIVE": "Hidden: LEARNNATIVE is about concepts not built from other concepts. It "
                     "says nothing if there are none; the atom Ni ('some concept is innate') "
                     "assumes some.",
}
