"""Atlas English for the perception cluster."""
from cnl.lexicon import N, A, V2, add

N("object"); N("experience"); N("hallucination"); N("subject"); A("mental"); N("state")
N("veridical perception"); N("sensible quality", "sensible qualities")
V2("represent", "exactly the same things as"); V2("differ", "in phenomenal character from")
A("conscious"); A("mind-dependent"); A("transparent to introspection")
add("present verb", "V2", 'v2 (mkV "present") []'); V2("appear", "to"); V2("directly perceive")
add("have", "V2", "v2 haveV []")
add("be part of", "V2", 'v2be "part of"')
add("be conscious of", "V2", 'v2be "conscious of"')
add("be subjectively indistinguishable from", "V2", 'v2be "subjectively indistinguishable from"')
add("be of the same fundamental kind as", "V2", 'v2be "of the same fundamental kind as"')

_HN = "some hallucination is subjectively indistinguishable from some veridical perception"
_CK = ("every hallucination that is subjectively indistinguishable from some veridical "
       "perception is of the same fundamental kind as that veridical perception")
_NK = ("every veridical perception is such that every object that that veridical perception "
       "presents is part of that veridical perception")
_PM = ("every subject is such that every sensible quality that appears to that subject is "
       "such that some object that that subject is conscious of has that sensible quality")
_SJ = "every object that some subject directly perceives is mind-dependent"
_NOSJ = "some object that some subject directly perceives is not mind-dependent"
_TX = "every experience is transparent to introspection"
_PAIR = ("some experience both represents exactly the same things as some experience other than "
         "that experience and differs in phenomenal character from that experience")
_RH = f"it is not the case that it is possible that {_PAIR}"
_IV = f"it is possible that {_PAIR}"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "HALLUCINATION": _s(_HN),
    "COMMONFACTOR": f"If {_HN}, then {_CK}.",
    "NAIVEREALISM": _s(_NK),
    "NAIVEDISJUNCTION": f"If {_NK}, then no hallucination is of the same fundamental kind as "
                        "some veridical perception.",
    "PHENOMENALPRINCIPLE": _s(_PM),
    "FROMHALLUCINATION": f"If {_PM} and {_HN} and {_CK}, then {_SJ}.",
    "NOSENSEDATA": _s(_NOSJ),
    "NAIVENOSENSEDATA": f"If {_NK}, then {_NOSJ}.",
    "TRANSPARENCY": _s(_TX),
    "TRANSPARENTCONTENT": f"If {_TX}, then {_RH}.",
    "INVERTEDSPECTRUM": _s(_IV),
    "INVERTEDQUALIA": f"If {_IV}, then it is not the case that {_RH}.",
    "INVERTEDNEEDSQ": f"If {_IV}, then some conscious mental state exists.",
}

NOTES = {
    "HALLUCINATION": "'is, for its subject, indistinguishable from' becomes the opaque "
                     "two-place 'is subjectively indistinguishable from' (no possessive 'its' "
                     "in the grammar).",
    "COMMONFACTOR": "'the perception and the hallucination are experiences of one fundamental "
                    "kind' becomes a donkey sentence: every hallucination that is subjectively "
                    "indistinguishable from some veridical perception is of the same "
                    "fundamental kind as that veridical perception.",
    "NAIVEREALISM": "'the perceived objects themselves partly make up the experience' becomes "
                    "'every object that that veridical perception presents is part of that "
                    "veridical perception'.",
    "NAIVEDISJUNCTION": "'a hallucination, which lacks them, is an experience of another kind' "
                        "becomes 'no hallucination is of the same fundamental kind as some "
                        "veridical perception'. This is the English generic, stronger than "
                        "the atom (not Ck). The reason 'which lacks them' is dropped.",
    "PHENOMENALPRINCIPLE": "'something appears to have sensible qualities' is read from the "
                           "subject's side: every sensible quality that appears to a subject "
                           "is had by some object that subject is conscious of. 'something "
                           "appears' (the bearer of the appearance) is folded into the "
                           "quality that appears.",
    "FROMHALLUCINATION": "The claim is the atom conditional (Pm and Hn and Ck -> Sj); the "
                         "steps ('nothing ordinary has the qualities that appear', 'by the "
                         "common factor, the same holds in veridical perception') are the "
                         "reasons and are dropped. Sj is 'every object that some subject "
                         "directly perceives is mind-dependent', with the idealism verb "
                         "'directly perceive'. Lost: the restriction to perceptual experience.",
    "NOSENSEDATA": "'In some perceptual experiences, what we are directly conscious of is not "
                   "a mind-dependent object' becomes 'some object that some subject directly "
                   "perceives is not mind-dependent' ('what' free relatives are outside the "
                   "grammar). The label '(a sense datum)' is dropped.",
    "NAIVENOSENSEDATA": "'we are directly conscious of them, not of sense data' is read as the "
                        "negation of Sj (the NOSENSEDATA wording). Lost: that the directly "
                        "perceived objects are the ones that make up the perception.",
    "TRANSPARENCY": "'On introspection, an experience shows only the qualities its objects "
                    "appear to have' is the opaque predicate 'transparent to introspection' "
                    "(the bare 'transparent' is the truth cluster's sense). Possessives and "
                    "'only' over qualities are outside the grammar.",
    "TRANSPARENTCONTENT": "'its phenomenal character is fixed by what it represents' "
                          "becomes 'it is not the case that it is possible that some "
                          "experience both represents exactly the same things as some "
                          "experience other than that experience and differs in phenomenal "
                          "character from that experience': fixing is read as modal "
                          "supervenience. Wave 2: the pair is spelled out with 'other than' "
                          "and VP coordination (the second 'that experience' picks the other "
                          "experience). Before, it was one noun, 'inverted pair of "
                          "experiences', because two anaphors to 'experience' clashed. "
                          "'represent exactly the same things as' and 'differ in phenomenal "
                          "character from' stay two-place opaque verbs.",
    "INVERTEDSPECTRUM": "'Two experiences could represent exactly the same things and yet "
                        "differ in phenomenal character' becomes 'it is possible that some "
                        "experience both represents exactly the same things as some "
                        "experience other than that experience and differs ...' (wave 2). "
                        "'yet' becomes 'and'.",
    "INVERTEDQUALIA": "Wave 2: the consequent is now written as the literal negation, 'it is "
                      "not the case that' + the TRANSPARENTCONTENT sentence. FINDING (kept): "
                      "true by form alone. With fixing read as necessary supervenience, "
                      "'phenomenal character is not fixed by what experience represents' just "
                      "is 'it is possible that some such pair exists', the antecedent.",
    "NEW": "NEW conflict {INVERTEDSPECTRUM, TRANSPARENCY, TRANSPARENTCONTENT} in FOL: "
           "INVERTEDQUALIA is analytic (see its note), so the atom conflict does not need it. "
           "Real.",
    "INVERTEDNEEDSQ": "'If two experiences could differ in phenomenal character' is read as "
                      "the INVERTEDSPECTRUM wording, as the atom layer does (Iv); the English "
                      "antecedent is weaker (no 'represent the same things'), so the claim as "
                      "written is weaker than the English. 'phenomenal consciousness exists' "
                      "is the mind wording 'some conscious mental state exists' (atom Q).",
}
