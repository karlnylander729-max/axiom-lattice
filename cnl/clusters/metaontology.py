"""Atlas English for the metaontology cluster."""
from cnl.lexicon import N, A, PN, V2, add

N("object"); N("existence question"); N("answer"); N("observation")
N("meaning of 'there exists'", "meanings of 'there exists'")
N("trivial inference from ordinary truths", "trivial inferences from ordinary truths")
A("composite"); A("true"); A("language-independent"); A("equally good"); A("privileged")
PN("the composition question")
V2(("give", "gave", "given")); V2("settle")

_HV = "every existence question has some true answer that is language-independent"
_NOHV = "no existence question has some true answer that is language-independent"
_EY = ("every existence question has some true answer that some trivial inference from "
       "ordinary truths gives")
_QV = ("many meanings of 'there exists' are equally good and no meaning of 'there exists' "
       "is privileged")
_EV = "it is necessary that no observation settles the composition question"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "JOINTS": _s(_HV),
    "VARIANCE": f"{_s(_QV)[:-1]} and {_NOHV}.",
    "EASY": f"{_s(_EY)[:-1]} and {_NOHV}.",
    "EASYCOMPOSITES": f"If {_EY}, then some composite object exists.",
    "UNOBSERVABLE": _s(_EV),
    "VERIFICATION": f"If {_EV}, then the composition question has no true answer that is "
                    "language-independent and the composition question has no true answer "
                    "that some trivial inference from ordinary truths gives.",
}

ARGUMENTS = {
    "JOINTS": ["Some meaning of 'there exists' is privileged.", f"so, {_HV}."],
}

HIDDEN = {
    "COMPQ": "The composition question is an existence question.",
}

NOTES = {
    "JOINTS": "The claim is the conclusion (atom Hv): existence questions have true answers "
              "that do not depend on which language we speak ('language-independent'). The "
              "premise 'one meaning of there exists carves reality at its joints better than "
              "every other' goes to ARGUMENTS as 'some meaning of there exists is "
              "privileged'; the argument is an enthymeme (the step from a privileged meaning "
              "to answers for every question is not stated).",
    "VARIANCE": "Both conjuncts of the atom (Qv and not Hv) are kept. 'so which things exist "
                "depends on which of these languages we speak' is read as 'no existence "
                "question has some true answer that is language-independent', the same "
                "wording as EASY. 'none is privileged' becomes 'no meaning is privileged'.",
    "EASY": "Both conjuncts of the atom (Ey and not Hv) are kept. 'can be answered by trivial "
            "inferences' becomes 'has some true answer that some trivial inference from "
            "ordinary truths gives'. The example (there is a table, so there is an object) is "
            "dropped. 'come from the rules of use of our terms' is folded into 'not "
            "language-independent'.",
    "UNOBSERVABLE": "'No possible observation could tell us whether composite objects exist' "
                    "becomes 'it is necessary that no observation settles the composition "
                    "question'. 'the composition question' names the question whether "
                    "composite objects exist ('whether' clauses are outside the grammar). The "
                    "gloss 'the world looks the same either way' is dropped.",
    "VERIFICATION": "'questions such as whether composite objects exist' is read for the "
                    "composition question itself. 'deep or easy' is spelled out as the Hv and "
                    "Ey wordings. 'none that holds whatever language we speak' is "
                    "'language-independent'.",
    "COMPQ": "Hidden: VERIFICATION is about the composition question; JOINTS and EASY are "
             "about every existence question. The atom layer uses one atom each (Hv, Ey) "
             "and so assumes that the composition question is an existence question.",
}
