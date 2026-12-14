"""Atlas English for the mctaggart cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, V1have

N("event"); N("A-property", "A-properties"); N("change"); N("moment"); N("relief"); N("pain")
A("real"); A("objective"); A("objectively present"); A("rational")
AP("as real as the present")
PN("time"); PN("the future")
V1have("incompatible A-properties")
V2("concern", "the pastness of")

_AS = "some event has some objective A-property"
_NOAS = "no event has some objective A-property"

CLAIMS = {
    "TIMEREAL": "Time is real.",
    "NEEDSA": f"If time is real, then {_AS}.",
    "ACONTRA": _NOAS[0].upper() + _NOAS[1:] + ".",
    "MCTAGGART": f"Were it the case that {_AS}, it would be the case that some event "
                 "has incompatible A-properties.",
    "NOINCOMPAT": "No event has incompatible A-properties.",
    "BETERNAL": "If no event is objectively present, then every moment is as real as the "
                "present.",
    "APRESENT": f"If {_AS}, then the future is not as real as the present.",
    "RELIEFPAST": "Every relief that concerns the pastness of some pain is rational.",
    "THANKGOODNESS": "If some relief that concerns the pastness of some pain is rational, "
                     f"then {_AS}.",
}

ARGUMENTS = {
    "NEEDSA": ["If time is real, then some change exists.",
               f"If some change exists, then {_AS}.",
               f"so, if time is real, then {_AS}."],
}

HIDDEN = {
    "SOMERELIEF": "Some relief concerns the pastness of some pain.",
}

PACKS = ("CENTERING",)

NOTES = {
    "PACKS": "CENTERING: MCTAGGART is a counterfactual ('if events had ..., some event would "
             "have ...'). Without CENTERING a true antecedent does not give the consequent at "
             "the actual world, and the conflicts with NOINCOMPAT do not hold.",
    "TIMEREAL": "'time' is a proper name of time as a whole.",
    "NEEDSA": "Two 'needs' claims (time needs change, change needs A-properties) are bundled. "
              "The claim is their chain, as the atom layer has it (Tr -> As); the two steps "
              "are the ARGUMENT. 'A-properties are real' is read as 'some event has some "
              "objective A-property', the negation of ACONTRA.",
    "ACONTRA": "The parenthetical gloss 'being past, present or future' is dropped. 'an "
               "objective feature of events' becomes 'no event has some objective "
               "A-property'.",
    "MCTAGGART": "'incompatible ones' becomes the opaque predicate 'has incompatible "
                 "A-properties' (incompatibility is a relation the grammar has no word for).",
    "BETERNAL": "'Without an objective present' becomes 'no event is objectively present'. "
                "This is weaker than ACONTRA's 'no event has some objective A-property', so "
                "ACONTRA reaches BETERNAL only with the bridge 'objective presentness is an "
                "objective A-property'. No atom conflict uses BETERNAL, so no bridge is "
                "added. 'all times are equally real' becomes 'every time is as real as the "
                "present' ('moment' for a time: the noun 'time' would clash with the name). ETERNAL (time cluster) says 'the future is as real as the "
                "present'; linking the two needs 'the future is a moment'.",
    "APRESENT": "The parenthetical '(presentism or growing block)' is dropped. The consequent "
                "is the negation of 'the future is as real as the present' (persistence and "
                "ETERNAL wording).",
    "RELIEFPAST": "'Relief that a pain is over ... concerns its being past' becomes 'reliefs "
                  "that concern the pastness of some pain'. The generic is read as a universal "
                  "(such relief is rational); a bare-plural generic would not entail that "
                  "any such relief exists. See SOMERELIEF.",
    "SOMERELIEF": "Hidden: THANKGOODNESS needs some actual rational relief about a past pain. "
                  "RELIEFPAST says such relief is rational, not that it occurs. The atom Tg "
                  "assumes both.",
    "THANKGOODNESS": "'Such relief needs A-properties' is read as the material conditional "
                     "the atom layer uses: if some such relief is rational, then some event "
                     "has some objective A-property.",
}
