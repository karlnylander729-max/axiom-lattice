"""Atlas English for the war cluster."""
from cnl.lexicon import N, A, V1, V2, V3, Adv, add

N("war"); N("person", "people"); N("attacker"); N("life", "lives"); N("civilian")
N("conflict"); N("peaceful means", "peaceful means"); N("mass killing in another country")
A("innocent"); A("permissible"); A("wrong")
V1("remain")
V2("kill"); V2("threaten"); V2("end"); V2("harm"); V2("aim", "to stop")
V3("kill", "to win")
Adv("deliberately"); Adv("instrumentally"); Adv("incidentally")
add("be the only way to save", "V2", 'v2be ("the" ++ "only" ++ "way" ++ "to" ++ "save")')


def _s(text):
    return text[0].upper() + text[1:] + "."


_KI = ("every person is such that every attacker is such that if both that attacker threatens "
       "some innocent life and killing that attacker is the only way to save that life, then that "
       "person is permitted to kill that attacker")
_WP = "some war is permissible"
_WV = "every war kills some civilian"
_LS = "some conflict is such that no peaceful means that can end that conflict remains"
_RESCUE = "war that aims to stop some mass killing in another country"
_XB = "deliberately killing some civilian to win some war is permissible"
_NOTXB = "deliberately killing some civilian to win some war is not permissible"
_DX = ("it is possible that some person is such that both instrumentally harming that person "
       "is wrong and incidentally harming that person is permissible")

CLAIMS = {
    "WARPERMISSIBLE": _s(_WP),
    "SELFDEFENCE": _s(_KI),
    "DOMESTICANALOGY": f"If {_KI}, then {_WP}.",
    "CIVILIANS": _s(_WV),
    "NOCOLLATERAL": f"If {_WV}, then no war is permissible.",
    "LASTRESORT": f"If {_WP}, then {_LS}.",
    "PEACEFULMEANS": "Every conflict is such that some peaceful means that can end that "
                     "conflict remains.",
    "RESCUEWAR": f"If {_WP}, then some {_RESCUE} is permissible.",
    "NONINTERVENTION": f"No {_RESCUE} is permissible.",
    "NONCOMBATANT": _s(_NOTXB),
    "LESSEREVIL": f"If {_WP}, then {_XB}.",
    "WARMEANS": f"If {_WP} and {_WV} and {_NOTXB}, then {_DX}.",
}

NOTES = {
    "WARPERMISSIBLE": "'War is sometimes permissible' becomes 'some war is permissible' "
                      "('sometimes' quantifies over wars). 'permissible' is predicated of a "
                      "war, not of an act type.",
    "SELFDEFENCE": "'A person may kill an attacker when that is the only way to save an "
                   "innocent life' becomes: every person is permitted to kill every attacker "
                   "that threatens some innocent life when killing that attacker is the only "
                   "way to save that life. 'their own or another's' is dropped: 'some innocent "
                   "life' already covers both. 'the only way to save' is one opaque two-place "
                   "predicate (act type, life): Atlas English has no 'only' over means.",
    "DOMESTICANALOGY": "The antecedent is the SELFDEFENCE sentence (atom Ki; MEANSRIGHT in "
                       "guns uses it too). The reason 'a nation may defend its people from "
                       "attack in the same way' and the label 'the domestic analogy' are "
                       "dropped: analogy has no logical form here.",
    "CIVILIANS": "'some civilians' becomes 'some civilian': only existence matters.",
    "NOCOLLATERAL": "'war is never permissible' becomes 'no war is permissible'. The reason "
                    "'killing civilians is wrong even as a foreseen side effect that no one "
                    "intends' is dropped: it has no premise that links a wrong part of a war "
                    "to the war, so it does not yield the claim.",
    "LASTRESORT": "'sometimes no peaceful means of ending a conflict remains' becomes 'some "
                  "conflict is such that no peaceful means that can end that conflict "
                  "remains'. The gloss 'war may only be a last resort' is the reason and is "
                  "dropped. 'remains' is a plain one-place predicate: its temporal sense "
                  "(still available now) is lost.",
    "PEACEFULMEANS": "'Some peaceful means ... always remains' is read as: every conflict has "
                     "some remaining peaceful means that can end it. The examples 'talks or "
                     "sanctions' are dropped.",
    "RESCUEWAR": "'war to stop a mass killing' becomes 'war that aims to stop some mass "
                 "killing in another country' (purpose read as aim). 'mass killing in "
                 "another country' is one noun: 'another' is relative to the country that "
                 "wages the war, and that relation is lost. The reason 'innocent lives count "
                 "the same wherever they are' is dropped.",
    "NONINTERVENTION": "'No country may go to war to stop ...' becomes 'no war that aims to "
                       "stop ... is permissible': the country that wages the war is left "
                       "implicit, as in RESCUEWAR (one atom Vh). The reason 'every nation has "
                       "a right not to be attacked' is dropped.",
    "NONCOMBATANT": "'Deliberately killing civilians to win a war is never permissible' "
                    "becomes the act type 'deliberately killing some civilian to win some "
                    "war' and 'is not permissible'. 'kill X to win Y' is one three-place "
                    "predicate (Atlas English has no purpose clauses).",
    "LESSEREVIL": "'when that is needed to win it' becomes the same act type as NONCOMBATANT "
                  "('to win some war'); the condition 'needed' is lost. The atom layer "
                  "already reads both claims as one atom Xb.",
    "WARMEANS": "The consequent is the DOUBLEEFFECT sentence of double_effect, word for word "
                "(atom Dx). The label 'the means principle' is dropped. 'though' and "
                "'while' become 'and'.",
}
