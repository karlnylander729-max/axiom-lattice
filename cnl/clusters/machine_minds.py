"""Atlas English for the machine_minds cluster."""
from cnl.lexicon import N, A, V1, V2, V1have, add

A("mental"); N("state"); N("functional role"); N("program"); N("computer")
A("suitable")
V1have("genuine understanding")
V1("supervene", "on the physical")
V2("run")
add("be a physical duplicate of", "V2", 'v2be "a physical duplicate of"')

_FN = "every mental state is a functional role"
_AQ = ("some world that is a physical duplicate of the actual world contains no conscious "
       "mental state")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "FUNCTIONALISM": _s(_FN),
    "FUNCAI": f"If {_FN}, then some suitable program is such that it is necessary that every "
              "computer that runs that program has genuine understanding.",
    "CHINESEROOM": "Every program is such that it is possible that some computer that runs "
                   "that program does not have genuine understanding.",
    "ZOMBIEPOSS": _s(_AQ),
    "AQNOTFN": f"If {_AQ}, then not every mental state is a functional role.",
    "ZOMBIE": f"If some conscious mental state exists and {_AQ}, then no conscious mental "
              "state supervenes on the physical.",
    "PHYSICALISM": "Every mental state is physical.",
}

ARGUMENTS = {
    "AQNOTFN": [
        f"If {_AQ}, then no conscious mental state is a functional role.",
        "Some conscious mental state exists.",
        f"so, if {_AQ}, then not every mental state is a functional role.",
    ],
}

HIDDEN = {
    "PHYSICALSUPERVENES": "Every mental state that is physical supervenes on the physical.",
}

NOTES = {
    "FUNCAI": "'The right program has genuine understanding' becomes: some suitable program "
              "is such that, necessarily, every computer that runs it has genuine "
              "understanding (the atom gloss: a computer running a suitable program). "
              "'If so' is spelled out as FUNCTIONALISM. The parenthetical '(contested: "
              "psychofunctionalists need not accept)' is a comment, not content; dropped.",
    "CHINESEROOM": "'Running a program is not enough for understanding' is a denial of "
                   "sufficiency for every program: for each program, possibly something "
                   "runs it without understanding. This is the exact negation of the "
                   "sufficiency in FUNCAI, so the conflict holds in FOL without hidden "
                   "premises. Searle's room has a person, not a computer, running the "
                   "program; the atom gloss says computer, and that is kept.",
    "ZOMBIEPOSS": "'A zombie world is possible' quantifies over worlds as objects (as in "
                  "theology: 'every world is feasible'). The gloss in parentheses is the "
                  "content: a physical duplicate of the actual world that contains no "
                  "conscious mental state.",
    "AQNOTFN": "The claim is the conditional Aq -> not Fn. The reason ('consciousness is not "
               "a functional role') goes to ARGUMENTS. The step to 'functionalism about all "
               "mental states fails' needs 'some conscious mental state exists' (QUALIA): "
               "the argument states it as a premise.",
    "ZOMBIE": "'Consciousness exists' becomes 'some conscious mental state exists'; "
              "'consciousness does not supervene on the physical' becomes 'no conscious "
              "mental state supervenes on the physical'.",
    "PHYSICALISM": "The label '(physicalism)' is dropped.",
    "PHYSICALSUPERVENES": "Hidden: the atom N glosses 'non-physical' as 'does not supervene "
                          "on physical states', so PHYSICALISM ('physical') and ZOMBIE "
                          "('does not supervene') share one atom. The bridge is that physical "
                          "mental states supervene on the physical. The conflict "
                          "[PHYSICALISM, QUALIA, ZOMBIE, ZOMBIEPOSS] is SKIPPED until the mind "
                          "cluster writes QUALIA; it then needs QUALIA to say 'some conscious "
                          "mental state exists'.",
}
