"""Atlas English for the drug_laws cluster."""
from cnl.lexicon import A, N, PN, V1, V2, V3, Adv, add

N("adult"); A("hard"); N("drug"); N("drug"); N("person", "people"); N("body", "bodies")
PN("the government"); PN("alcohol")
V2("use"); V2(("drink", "drank", "drunk")); V2("own")
V3("punish", "for")
V2("harm", "mainly the users of")
add("be addicted to", "V2", 'v2be "addicted to"')
add("have free choice about", "V2", 'v2 haveV "free choice about"')
V1(("do", "did", "done"), "more harm than the drug use that it prevents")
Adv("completely")
V2("limit", "the liberty of")
V1("prevent", "harm to other people")

CLAIMS = {}

_ZH = ("it is obligatory that every adult is such that either the government limits the "
       "liberty of that adult in order to prevent harm to other people or the government does "
       "not limit the liberty of that adult")
_QH = "every hard drug is such that using that drug harms mainly the users of that drug"
_QE = "every person that is addicted to some drug does not have free choice about using that drug"
_QF = "punishing some adult for using some hard drug does more harm than the drug use that it prevents"
_OWBODY = "every person completely owns every body that that person has"
_PUNISH = "punish some adult for using some hard drug"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PUNISHUSE": f"The government is permitted to {_PUNISH}.",
    "MAINLYUSER": _s(_QH),
    "DRUGLIBERTY": f"If both {_ZH} and {_QH}, then the government is forbidden to {_PUNISH}.",
    "ADDICTION": _s(_QE),
    "ADDICTIONBAN": f"If {_QE}, then the government is permitted to {_PUNISH}.",
    "PROHIBITIONCOSTS": _s(_QF),
    "COSTSLAW": f"If {_QF}, then the government is forbidden to {_PUNISH}.",
    "ALCOHOLLEGAL": "The government is forbidden to punish some adult for drinking alcohol.",
    "ALCOHOLPARITY": f"If the government is permitted to {_PUNISH}, then the government is "
                     "permitted to punish some adult for drinking alcohol.",
    "OWNBODY": f"If {_OWBODY}, then the government is forbidden to {_PUNISH}.",
}

NOTES = {
    "LAW": "'the law may (not) punish adults for X' becomes 'the government is permitted "
           "(forbidden) to punish some adult for X' (see free_speech LAW). Inside 'permitted' "
           "the existential says 'may punish some'; inside 'forbidden' it says 'may punish "
           "none', the intended contrast. 'for X' is a three-place 'punish ... for', with the "
           "act type as third argument.",
    "DRUGS": "'drugs such as cocaine or heroin' becomes the noun 'hard drug'; the examples "
             "are dropped.",
    "MAINLYUSER": "'harms mainly those who use them, not other people' becomes the opaque "
                  "'harms mainly the users of' that drug; 'not other people' is carried by "
                  "'mainly'. 'every hard drug is such that' replaces the bare plural so that "
                  "DRUGLIBERTY repeats the same atom.",
    "DRUGLIBERTY": "The harm principle is the free_speech sentence (atom Zh).",
    "ADDICTION": "'takes away the free choice' becomes 'does not have free choice about using "
                 "that drug': the causal 'takes away' (addiction as the cause) is lost. 'a "
                 "drug' is any drug, not only hard drugs.",
    "ADDICTIONBAN": "The purpose 'to keep them from losing their freedom to addiction' is "
                    "dropped (purpose clauses are outside the grammar).",
    "PROHIBITIONCOSTS": "Comparative between quantities of harm: 'does more harm than the drug "
                        "use that it prevents' is one opaque predicate of the act type "
                        "'punishing some adult for using some hard drug' ('it' is inside the "
                        "fixed phrase). The means 'through prison, criminal records, and the "
                        "fear of arrest ...' are dropped.",
    "ALCOHOLPARITY": "Claim = the conditional. The premise 'alcohol harms as much as drugs "
                     "such as cocaine or heroin' is a comparison between quantities of harm "
                     "and is dropped; the claim does not follow from it without a parity "
                     "principle about punishment.",
    "OWNBODY": "'each person completely owns their own body' becomes the first conjunct of "
               "the selfownership sentence (atom Ow), so SELFOWNERSHIP entails it. The reason "
               "'what they put into their own bodies is theirs to choose' is dropped.",
}
