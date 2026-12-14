"""Atlas English for the persistence cluster."""
from cnl.lexicon import N, A, AP, PN, V2, V1have, add

N("property", "properties"); N("fission"); N("later person", "later people")
A("intrinsic"); A("present")
AP("as real as the present")
PN("the future")
V1have("temporal parts"); V1have("incompatible properties at different times")
add("change verb", "V2", 'v2 (mkV "change") []'); V2(("undergo", "underwent", "undergone"))
add("be identical to both later people of", "V2",
    'v2be "identical to both later people of"')

_CH = "some object changes some intrinsic property"
_TP = "every object has temporal parts"
_PZ = "only present things exist"
_SC = ("it is necessary that every object that changes some intrinsic property has "
       "incompatible properties at different times")
_NOTSC = ("it is possible that some object that changes some intrinsic property does not "
          "have incompatible properties at different times")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "CHANGE": _s(_CH),
    "TEMPINTR": "It is necessary that every object that changes some intrinsic property is "
                f"such that either {_TP} or {_PZ}.",
    "PRESENTNOTETERNAL": f"If {_PZ}, then the future is not as real as the present.",
    "OCCUPANCY": "If every person that undergoes some fission is identical to both later "
                 f"people of that fission, then {_TP}.",
    "GENUINECHANGE": f"If {_CH}, then {_SC}.",
    "PARTSCHANGE": f"If {_TP}, then {_NOTSC}.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T: TEMPINTR says 'needs', read as necessity. Without T it says nothing about "
             "the actual world, and the conflicts through TEMPINTR do not hold.",
    "CHANGE": "'Objects change their intrinsic properties' read as existential: intrinsic "
              "change happens. The example '(bent, then straight)' is dropped.",
    "TEMPINTR": "'Intrinsic change needs X or Y' read as: necessarily, if intrinsic change "
                "happens, then X or Y. Written as 'every object that changes ... is such "
                "that either X or Y' (equivalent; the grammar has no 'if A, then either B "
                "or C' under 'it is necessary that').",
    "PRESENTNOTETERNAL": "Presentism ('only the present exists') becomes 'only present things "
                         "exist'. Eternalism is the predicate 'as real as the present' of "
                         "'the future', as in the atom gloss.",
    "OCCUPANCY": "'In fission, the original is identical to both later people' becomes a "
                 "universal over persons that undergo fission. 'Identical to both later "
                 "people of' is one opaque relation: the grammar has no plural identity.",
    "GENUINECHANGE": "Sc ('change needs one single object to have incompatible properties at "
                     "different times') becomes a necessity over objects that change. "
                     "'Incompatible properties at different times' is one opaque predicate "
                     "(no time arguments in the grammar for 'at different times').",
    "PARTSCHANGE": "'Change does not need ...' is the modal dual of Sc: possibly, some "
                   "changing object lacks incompatible properties at different times.",
    "ETERNAL/ENDURANCE": "Both atom conflicts use ETERNAL (time_fatalism) and one uses "
                         "ENDURANCE (identity); they stay SKIPPED until those files exist. "
                         "They need ETERNAL to say 'the future is as real as the present' "
                         "and ENDURANCE to deny 'every object has temporal parts'.",
}
