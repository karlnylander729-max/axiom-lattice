"""Atlas English for the identity cluster."""
from cnl.lexicon import N, A, AP, V1, V2, V1have, add

N("person", "people"); N("later person", "later people"); N("fission"); N("object"); N("animal"); N("soul"); A("mental"); N("state")
A("human"); A("immaterial"); A("physical")
AP("about as good as ordinary survival")
V1("happen")
V1("persist", "by psychology"); V1("persist", "by biology")
V1("persist", "by soul identity"); V1("persist", "by brain identity")
V1(("keep", "kept", "kept"), "what matters in survival")
V1have("temporal parts")
V2("exist", "before"); V2("exist", "after")

add("be psychologically continuous with", "V2", 'v2be "psychologically continuous with"')

_P = ("it is necessary that every later person that is psychologically continuous with "
      "some person is identical to that person")
_NOTP = ("it is possible that some person is such that some later person that is "
         "psychologically continuous with that person is not identical to that person")
_FI = "it is possible that some fission happens"
_ON = ("it is necessary that every fission is such that exactly one person exists before that "
       "fission")
_IB = ("it is possible that some fission is such that the person that exists before that "
       "fission is identical to both people that exist after that fission")
_MT = "it is necessary that every fission keeps what matters in survival"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PSYCH": _s(_P),
    "FISSION": _s(_FI),
    "ONEORIGINAL": _s(_ON),
    "BRANCH": f"If {_P} and {_FI} and {_ON}, then {_IB}.",
    "ONEONE": "It is necessary that no person is identical to at least two people.",
    "FISSIONGOOD": "It is necessary that every fission is about as good as ordinary survival.",
    "IDMATTERS": f"If {_MT} and {_ON}, then {_IB}.",
    "ENDURANCE": "No object has temporal parts.",
    "SHAREDSTAGES": "If it is possible that some fission is such that at least two people "
                    "exist before that fission, then every object has temporal parts.",
    "ANIMAL": "We are human animals.",
    "ANIMALBIO": "Every animal persists by biology and no animal persists by psychology.",
    "SOUL": "We are immaterial souls.",
    "SOULNOTPSY": "If we are souls, then both we persist by soul identity and we do not "
                  "persist by psychology.",
    "SOULNONPHYS": "If we are souls, then no mental state is physical.",
    "ONEKIND": "It is not the case that both we are animals and we are immaterial souls.",
    "BRAIN": "We persist by brain identity.",
    "BRAINPSY": f"If we persist by brain identity, then {_NOTP}.",
    "ANIMALBRAIN": "If we are human animals, then we do not persist by brain identity.",
    "SOULBRAIN": "If we are immaterial souls, then we do not persist by brain identity.",
}

HIDDEN = {
    "NOTBYPSYCH": f"If we do not persist by psychology, then {_NOTP}.",
    "GOODKEEPS": "It is necessary that every fission that is about as good as ordinary "
                 "survival keeps what matters in survival.",
    "SOMEONEBEFORE": "It is necessary that every fission is such that some person exists "
                     "before that fission.",
    "SOMEOBJECT": "Some object exists.",
}

NOTES = {
    "ONEONE": "'No one can be identical to two distinct people' becomes necessity over 'at "
              "least two people' (which compiles to two distinct people). "
              "Since wave 2, 'identical to' is logical identity, not an opaque relation. "
              "So ONEONE (identity is one-one) is a theorem of FOL with identity, and the "
              "fission conflicts hold without it: FOL reports them as NEW, smaller conflicts. "
              "The atom layer treats ONEONE as a substantive premise; logic says it is not.",
    "PSYCH": "'X suffices for Y' read as necessity: necessarily, every later person "
             "psychologically continuous with some person is identical to that person. "
             "'later person' (not 'person ... earlier person') keeps 'that person' "
             "unambiguous. Since wave 2, 'identical to' is real identity between variables. "
             "'over time' is carried by 'later' (no time arguments).",
    "BRAINPSY": "'does not suffice' is the modal dual of PSYCH: 'it is possible that some "
                "person is such that some later person that is psychologically continuous "
                "with that person is not identical to that person'. Wave 2: negated identity "
                "replaces the old 'not every ... is identical to' workaround (same truth "
                "conditions, literal form).",
    "FISSION": "'Fission is possible' becomes 'it is possible that some fission happens' "
               "('occur' is banned).",
    "ONEORIGINAL": "Wave 2: 'exactly one person exists before that fission' replaces 'some "
                   "... and no ... at least two' (same truth conditions). "
                   "'In fission' is read as every possible fission (necessity). The label "
                   "'the original' is dropped here and returns in BRANCH as 'the person that "
                   "exists before that fission' (Russellian 'the').",
    "BRANCH": "'the original is identical to both later people' is placed in a possible "
              "fission: 'it is possible that some fission is such that the person that exists "
              "before that fission is identical to both people that exist after that "
              "fission'. 'both' means exactly two.",
    "FISSIONGOOD": "'about as good as' (approximate equative comparison) is an opaque "
                   "predicate. Read under necessity: fission is a possible case.",
    "IDMATTERS": "'fission keeps what matters in survival' is kept as its own predicate. "
                 "FISSIONGOOD says 'about as good as ordinary survival'. The atom layer uses "
                 "one atom Mt for both: see GOODKEEPS.",
    "GOODKEEPS": "Hidden: needed for [FISSIONGOOD, IDMATTERS, ONEONE, ONEORIGINAL] and "
                 "[ENDURANCE, FISSIONGOOD, IDMATTERS, ONEONE, SHAREDSTAGES]. Parfit argues "
                 "from 'what matters is kept' to 'as good as survival'; the atom layer runs "
                 "the step the other way without stating it.",
    "ENDURANCE": "'wholly present at each time they exist' needs quantification over times "
                 "and time-indexed parthood, which the grammar lacks. Written as its standard "
                 "contrast with perdurance: no object has temporal parts (the persistence "
                 "cluster expects this denial of 'every object has temporal parts').",
    "SHAREDSTAGES": "'If more than one person exists before a fission' is read as a possible "
                    "fission (fission is hypothetical). 'objects persist by having temporal "
                    "parts' becomes 'every object has temporal parts' (persistence wording).",
    "SOMEONEBEFORE": "Hidden: the atom layer writes SHAREDSTAGES as ¬On -> Tp. But 'not "
                     "exactly one person before a fission' (¬On) includes 'no person "
                     "before it'; 'more than one' needs this premise. It is half of "
                     "ONEORIGINAL, so it adds no new conflict.",
    "SOMEOBJECT": "Hidden: 'every object has temporal parts' and 'no object has temporal "
                  "parts' conflict only if some object exists.",
    "ANIMAL": "'human animals' entails 'animals' (adjective), which ONEKIND and ANIMALBIO use.",
    "ANIMALBIO": "'Animals persist by biology, not psychology' read as universal. 'persist "
                 "by biology' and 'persist by psychology' are opaque predicates.",
    "NOTBYPSYCH": "Hidden: ANIMALBIO and SOULNOTPSY say we do not persist by psychology; "
                  "the atom layer writes this as ¬Ps (psychological continuity does not "
                  "suffice). The bridge from 'we do not persist by psychology' to 'continuity "
                  "does not suffice' is unstated (Olson's cerebrum-transplant case supplies "
                  "it).",
    "SOULNOTPSY": "'we persist by soul identity, not psychology' is kept in full; 'souls' as "
                  "the claim says (SOUL's 'immaterial souls' entails it).",
    "SOULNONPHYS": "'the mental is non-physical' uses the mind cluster's N wording: 'no "
                   "mental state is physical'.",
    "ONEKIND": "Wave 2: 'not both A and B' is written with clause negation, 'it is not the "
               "case that both ...'. Before, it was 'either not A or not B'.",
    "BRAIN": "'We go where our brain goes' becomes its colon gloss, as one opaque predicate: "
             "'we persist by brain identity' (identity over time consists in having the same "
             "brain).",
}
