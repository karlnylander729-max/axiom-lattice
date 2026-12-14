"""Atlas English for the newcomb cluster."""
from cnl.lexicon import N, A, AP, V1, V2, VS, add

N("option"); N("agent"); N("predictor"); N("chooser")
A("rational"); A("highly reliable"); A("highest-evidential-value")
VS(("know", "knew", "known"))
AP("predictably enriching")
V1(("take", "took", "taken"), "only the opaque box")
V1(("take", "took", "taken"), "both boxes")
V2(("choose", "chose", "chosen"))
add("do better in every causally independent state than", "V2",
    'v2 (irr "do" "did" "done") ("better" ++ "in" ++ "every" ++ "causally" ++ "independent" '
    '++ "state" ++ "than")')
add("end up richer than", "V2", 'v2 (mkV "end") ("up" ++ "richer" ++ "than")')

_DO = ("every option that does better in every causally independent state than some option "
       "is rational")
_OJ = "taking only the opaque box is rational"
_RJ = ("the predictor is highly reliable and the chooser knows that the predictor is highly "
       "reliable")
_EW = "every option that is highest-evidential-value is rational"
_RICH = ("every agent that chooses {x} ends up richer than every agent that does not choose "
         "{x}")
_WR = "every option that is predictably enriching is rational"
_ONEBOX = _RICH.format(x="taking only the opaque box")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "DOMINANCE": _s(_DO),
    "DOMINANCETWOBOX": f"If {_DO}, then taking only the opaque box is not rational.",
    "EVIDENTIALTHEORY": _s(_EW),
    "RELIABLEPREDICTOR": _s(_RJ),
    "EVIDENTIALONEBOX": f"If {_RJ}, then taking only the opaque box is "
                        "highest-evidential-value.",
    "RICHERCHOICE": _s(_WR),
    "RICHERONEBOX": f"If {_RJ}, then {_ONEBOX}.",
}

ARGUMENTS = {
    "DOMINANCETWOBOX": [
        "Taking both boxes does better in every causally independent state than taking only "
        "the opaque box.",
        "Taking both boxes is an option.",
        "Taking only the opaque box is an option.",
        "If taking both boxes is rational, then taking only the opaque box is not rational.",
        f"so, if {_DO}, then taking only the opaque box is not rational.",
    ],
}

HIDDEN = {
    "ONEBOXOPTION": "Taking only the opaque box is an option.",
    "PREDICTABLE": f"If {_RJ} and {_ONEBOX}, then taking only the opaque box is predictably "
                   "enriching.",
}

PACKS = ()

NOTES = {
    "DOMINANCE": "'does better than another in every state of the world that the choice cannot "
                 "causally affect' is one fixed verb 'does better in every causally "
                 "independent state than' ('cannot causally affect' is inside it). 'the "
                 "rational choice' becomes 'rational': the uniqueness of 'the' goes to the "
                 "third premise of the DOMINANCETWOBOX argument. The label 'causal dominance' "
                 "is dropped.",
    "DOMINANCETWOBOX": "The reason ('the boxes are filled before the choice, so taking both "
                       "does better whatever they hold') goes to ARGUMENTS as the dominance "
                       "premise; the tense of 'filled before' is inside the verb. The argument "
                       "is proved with two more premises the text leaves implicit: two-boxing "
                       "is an option, and at most one of the two acts is rational (from 'the "
                       "rational choice').",
    "EVIDENTIALTHEORY": "'the one with the most expected value, with the probabilities of "
                        "states taken given each option' is one opaque adjective "
                        "'highest-evidential-value' (no superlatives or probability in the "
                        "grammar). Only the sufficiency direction is kept ('every option that "
                        "... is rational'); 'the rational choice is the one' also says no other "
                        "option is rational, which no conflict uses. The label 'evidential "
                        "theory' is dropped.",
    "RELIABLEPREDICTOR": "'the one who chooses knows it' becomes 'the chooser knows that the "
                         "predictor is highly reliable' (no pronouns). Both are Russell "
                         "descriptions of the Newcomb case.",
    "EVIDENTIALONEBOX": "'Given a reliable predictor' is the RELIABLEPREDICTOR sentence. 'has "
                        "the most expected value on the evidential theory' is the adjective of "
                        "EVIDENTIALTHEORY.",
    "ONEBOXOPTION": "Hidden: EVIDENTIALTHEORY and RICHERCHOICE are about options; the atom layer "
                    "applies them to one-boxing without saying that it is an option.",
    "RICHERCHOICE": "'those who make it can be predicted to end up richer than those who do "
                    "not' is one opaque adjective of options, 'predictably enriching'. A "
                    "compositional version ('we can predict that every agent that chooses that "
                    "option ends up richer than ...') parses, but the compiler does not take "
                    "the act type 'taking only the opaque box' out of a that-clause, so the "
                    "instance never matches the general principle.",
    "RICHERONEBOX": "'those who take one box' becomes 'every agent that chooses taking only the "
                    "opaque box', the act type of the other claims. The text says 'end up "
                    "richer', not 'predictably'.",
    "PREDICTABLE": "Hidden: RICHERONEBOX says only that one-boxers end up richer than "
                   "two-boxers, given a reliable predictor; RICHERCHOICE needs the option to be "
                   "predictably enriching. The atom layer writes Wr ∧ Rj → Oj and so assumes "
                   "the step from 'given a reliable predictor, choosers of X end up richer' to "
                   "'X is predictably enriching'.",
}
