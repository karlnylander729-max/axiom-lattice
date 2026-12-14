"""Atlas English for the affirmative cluster."""
from cnl.lexicon import N, A, PN, V1, V2, Adv

N("admission or hiring policy", "admission or hiring policies"); N("applicant")
N("position"); N("natural talent"); N("qualification"); N("group")
N("student body or workforce", "student bodies or workforces"); N("person", "people")
N("category", "categories")
A("permissible"); A("reparative"); A("diversity-seeking"); A("chance-widening")
A("best-qualified"); A("racial"); A("racially diverse")
PN("equal opportunity")
V1("weigh", "the race of applicants")
V1("suffer", "from the effects of past racial injustice")
V1("need", "more than equal treatment")
V2("apply", "for"); V2("deserve"); V2("underlie"); V2("help"); V2("favour")
V2("benefit"); V2("belong", "to"); V2("use")
Adv("still")

_N = "admission or hiring policy that weighs the race of applicants is permissible"
_VA = f"some {_N}"
_VQ = "every best-qualified applicant deserves some position that that applicant applies for"
_DT = ("every best-qualified applicant deserves every natural talent that underlies some "
       "qualification that that applicant has")
_VW = "some racial group still suffers from the effects of past racial injustice"
_VK = "equal opportunity needs more than equal treatment"
_VB = ("every admission or hiring policy that weighs the race of applicants helps every "
       "applicant that that admission or hiring policy favours")
_VM = ("every racially diverse student body or workforce benefits every person that belongs "
       "to that student body or workforce")
_KR = "some racial category is such that we ought to use that category"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "COLOURBLIND": f"No {_N}.",
    "BESTQUALIFIED": _s(_VQ),
    "MERITBAR": f"If {_VQ}, then no {_N}.",
    "QUALBASES": f"If {_VQ}, then {_DT}.",
    "PASTWRONGS": _s(_VW),
    "COMPENSATE": f"If {_VW}, then some reparative {_N}.",
    "EQUALCHANCES": _s(_VK),
    "RACEHELPS": _s(_VB),
    "LEVELFIELD": f"If {_VK} and {_VW} and {_VB}, then some chance-widening {_N}.",
    "DIVERSITY": _s(_VM),
    "DIVERSEPERMIT": f"If {_VM}, then some diversity-seeking {_N}.",
    "RACECATEGORIES": f"If {_VA}, then {_KR}.",
}

ARGUMENTS = {
    "RACECATEGORIES": [_s(_VW), f"If {_VW}, then some reparative {_N}.", f"If {_VA}, then {_KR}.",
                       f"so, {_KR}."],
}

NOTES = {
    "COLOURBLIND": "'Giving any weight to an applicant's race in admissions or hiring is never "
                   "permissible' becomes 'no admission or hiring policy that weighs the race of "
                   "applicants is permissible': the act type is read as a policy (no possessive "
                   "gerunds), and 'never' as 'no ... policy'. The gloss 'fair rules are "
                   "colour-blind' is dropped: it is the reason, restated.",
    "BESTQUALIFIED": "'the places' becomes 'some position that that applicant applies for' "
                     "('place' already names a location in the properties cluster, so the "
                     "sense gets another word). 'the' (exactly one place) is weakened to "
                     "'some'.",
    "MERITBAR": "'in choosing among applicants' is the same act as COLOURBLIND's 'in "
                "admissions or hiring'; the consequent is COLOURBLIND, word for word.",
    "QUALBASES": "'the innate talents that their qualifications rest on' becomes 'every "
                 "natural talent that underlies some qualification that that applicant has' "
                 "(the justice cluster's words 'natural talent' and 'underlie'). Integration: "
                 "to meet the justice cluster's LOTTERY (atom Dt) it needs that applicants are "
                 "persons, that such a talent is one the applicant has, and that some "
                 "best-qualified applicant has such a talent. These are not stated here "
                 "because no conflict of this cluster uses them.",
    "PASTWRONGS": "'Some racial groups' becomes 'some racial group'. The examples 'such as "
                  "slavery and segregation' are dropped. 'suffer from the effects of past "
                  "racial injustice' is one opaque predicate (no tense inside a noun phrase: "
                  "'past').",
    "COMPENSATE": "'giving weight to race to repair those effects' becomes 'some reparative "
                  "admission or hiring policy that weighs ...': the purpose clause becomes "
                  "the adjective 'reparative'. Adjectives are intersective, so the permission "
                  "entails the general one and clashes with COLOURBLIND without an extra "
                  "premise.",
    "EQUALCHANCES": "The claim is 'equal opportunity needs more than equal treatment', one "
                    "opaque predicate (comparative 'more than'). The colon gloss 'people of "
                    "every group need real chances to develop their talents' is dropped: it "
                    "needs possessives and a purpose clause.",
    "RACEHELPS": "'helps the applicants it favours' becomes 'helps every applicant that that "
                 "admission or hiring policy favours' (a universal: the atom layer uses it as "
                 "a plain fact). The reason 'most do well in the places they gain' is dropped: "
                 "possessive and tense in the relative clause.",
    "LEVELFIELD": "The antecedents are EQUALCHANCES, PASTWRONGS and RACEHELPS, word for word "
                  "(the original paraphrases them). 'to widen their chances' becomes the "
                  "adjective 'chance-widening', as in COMPENSATE.",
    "DIVERSITY": "'everyone in it' becomes 'every person that belongs to that student body or "
                 "workforce'.",
    "DIVERSEPERMIT": "'racial diversity benefits everyone' is read as the DIVERSITY sentence. "
                     "'to achieve it' becomes the adjective 'diversity-seeking'.",
    "RACECATEGORIES": "The antecedent 'giving weight to race is sometimes permissible' is 'some "
                      "admission or hiring policy that weighs the race of applicants is "
                      "permissible'. 'we ought to use racial categories in some form' becomes "
                      "'some racial category is such that we ought to use that category' (the "
                      "race_categories cluster's words; 'in some form' only allows the meaning "
                      "to change). The argument shows the COMPENSATE permission reaches this "
                      "antecedent by form alone.",
}
