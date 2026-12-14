"""Atlas English for the political_violence cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, add

N("protester in a democracy", "protesters in a democracy"); N("injustice", "injustices")
N("person", "people"); N("attacker"); N("life", "lives"); N("peaceful means", "peaceful means")
A("serious"); A("innocent")
V2("kill"); V2("threaten"); V2("end")
add("be the only way to save", "V2", 'v2be ("the" ++ "only" ++ "way" ++ "to" ++ "save")')
V1("treat", "citizens as equals")
V1("need", "an equal say for each citizen in political choices")
V1(("put", "put", "put"), "lives in danger")
V2("use", "violence against people in protest against")
add("damage or destroy things that others own in protest against", "V2",
    'v2 (mkV ("damage" ++ "or" ++ "destroy") ("damages" ++ "or" ++ "destroys") '
    '("damaged" ++ "or" ++ "destroyed") ("damaged" ++ "or" ++ "destroyed") '
    '("damaging" ++ "or" ++ "destroying")) ("things" ++ "that" ++ "others" ++ "own" ++ '
    '"in" ++ "protest" ++ "against")')
V2("endanger")
PN("protests in a democracy in which protesters hurt people or damage what others own",
   plural=True)
V1("do", "more harm than good to the cause of the protesters")
add("have sometimes won changes in policy that peaceful protest alone had not won", "V1",
    'modal "have" "have not" ("sometimes" ++ "won" ++ "changes" ++ "in" ++ "policy" ++ '
    '"that" ++ "peaceful" ++ "protest" ++ "alone" ++ "had" ++ "not" ++ "won")')

_P = "protester in a democracy"
_VIOL = "use violence against people in protest against"
_DMG = "damage or destroy things that others own in protest against"
_OR = f"some {_P} is permitted to {_VIOL} some serious injustice"
_NOTOR = f"no {_P} is permitted to {_VIOL} some thing"
_QL = (f"some {_P} is permitted to both {_DMG} some serious injustice and both hurt no person "
       "and endanger no person")
_NOTQL = f"no {_P} is permitted to {_DMG} some thing"
_KI = ("every person is such that every attacker is such that if both that attacker threatens "
       "some innocent life and killing that attacker is the only way to save that life, then that "
       "person is permitted to kill that attacker")
_OY = "treating citizens as equals needs an equal say for each citizen in political choices"
_PV = "protests in a democracy in which protesters hurt people or damage what others own"
_QZ = f"{_PV} do more harm than good to the cause of the protesters"
_UM = f"{_PV} have sometimes won changes in policy that peaceful protest alone had not won"
_DANGER = ("some serious injustice that is such that both that injustice puts lives in danger "
           "and no peaceful means can end that injustice")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PROTESTVIOLENCE": _s(_OR),
    "PROPERTYDAMAGE": _s(_QL),
    "PROPERTYVIOLENCE": f"If {_NOTOR}, then {_NOTQL}.",
    "DEFENCEPROTEST": f"If {_KI}, then some {_P} is permitted to {_VIOL} {_DANGER}.",
    "EQUALNOVIOLENCE": f"If {_OY}, then {_NOTOR}.",
    "BACKLASH": _s(_QZ),
    "BACKLASHBAR": f"If {_QZ}, then both {_NOTOR} and {_NOTQL}.",
    "CONCESSIONS": _s(_UM),
    "WINSPERMIT": f"If {_UM}, then {_QL}.",
}

ARGUMENTS = {
    "WINSROUTE": [_s(_UM), f"If {_UM}, then {_QL}.", f"so, {_QL}."],
    "BACKLASHROUTE": [_s(_QZ), f"If {_QZ}, then both {_NOTOR} and {_NOTQL}.",
                      f"so, {_NOTOR}."],
}

NOTES = {
    "PROTESTVIOLENCE": "'sometimes permissible for protesters' becomes 'some protester in a "
                       "democracy is permitted to ...'. 'use violence against people in "
                       "protest against Y' is one opaque two-place predicate (protester, "
                       "injustice): the people harmed are not quantified.",
    "PROPERTYDAMAGE": "Wave 2: 'when no person is hurt or put in danger' becomes VP "
                      "coordination inside the permission: 'is permitted to both damage or "
                      "destroy ... and both hurt no person and endanger no person'. Before, "
                      "the adverb 'harmlessly' stood in for the condition. The permitted act "
                      "still entails the plain damage act that PROPERTYVIOLENCE and "
                      "BACKLASHBAR forbid. Lost: the passive 'is hurt' leaves the agent open; "
                      "the sentence names the protester as the one who hurts no person. The "
                      "examples (shop windows, cars, machines) are dropped.",
    "PROPERTYVIOLENCE": "'never permissible ... in protest' (no object) becomes 'in protest "
                        "against some thing': 'thing' is the universal noun, so the denial "
                        "covers protest against anything, including a serious injustice. The "
                        "colon reason ('damaging what people own harms them, and is violence "
                        "too') is dropped.",
    "DEFENCEPROTEST": "The antecedent is the war SELFDEFENCE sentence word for word (atom Ki). "
                      "The colon condition is kept on the injustice: 'puts lives in danger' "
                      "and 'no peaceful means can end that injustice'. Lost: 'in time' and "
                      "the future 'will'. The specific injustice entails 'some serious "
                      "injustice', so the claim still yields the atom Or.",
    "EQUALNOVIOLENCE": "The antecedent is the epistocracy EQUALSAY sentence word for word "
                       "(atom Oy). The colon reason ('violence gives those who use it more say "
                       "than other citizens') is dropped. 'in protest' as in PROPERTYVIOLENCE.",
    "BACKLASH": "Rule 2: the asserted conclusion is 'set the cause back more than they help "
                "it', written 'do more harm than good to the cause of the protesters'. The "
                "means ('turn public opinion against the cause') is dropped. The kind "
                "'protests ... in which protesters hurt people or damage what others own' is "
                "a plural name, not a bare-plural generic, so BACKLASH and BACKLASHBAR share "
                "one atom (two bare-plural generics would not link).",
    "BACKLASHBAR": "'protesters there' is 'protester in a democracy'. 'in protest' as in "
                   "PROPERTYVIOLENCE.",
    "CONCESSIONS": "Plural name plus an opaque present-perfect phrase. The past perfect 'had "
                   "not won' stays inside the phrase.",
    "WINSPERMIT": "The consequent is the PROPERTYDAMAGE sentence word for word.",
}
