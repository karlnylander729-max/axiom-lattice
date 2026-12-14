"""Atlas English for the other_minds cluster."""
from cnl.lexicon import N, A, V1, V1have, V2, add

A("mental"); N("state"); N("functional role"); N("system"); N("being"); N("computer")
N("program"); N("brain"); N("fish", "fish"); N("animal"); N("thing")
A("conscious"); A("digital"); A("human")
V2("run")
add("have the same fine-grained functional organization as", "V2",
    'v2 haveV ("the" ++ "same" ++ "fine-grained" ++ "functional" ++ "organization" ++ "as")')
V1have("integrated information"); V1have("almost no integrated information")
V1have("a cortex like ours")
V1("respond", "to injury as we do in pain")
V1("behave", "as we do when we are conscious")

_FN = "every mental state is a functional role"
_OG = ("every system that has the same fine-grained functional organization as some conscious "
       "being is conscious")
_BS = ("it is possible that some digital computer has the same fine-grained functional "
       "organization as some human brain")
_KD = ("it is possible that some digital computer is such that in virtue of the fact that that "
       "computer runs some program, that computer is conscious")
_NOKD = ("it is necessary that no digital computer is such that in virtue of the fact that that "
         "computer runs some program, that computer is conscious")
_IU = ("every conscious system has integrated information and every system that has integrated "
       "information is conscious")
_DI = "every digital computer that runs some program has almost no integrated information"
_CE = "only animals that have a cortex like ours are conscious"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "ORGANIZATIONALINVARIANCE": _s(_OG),
    "FUNCTIONALORGANIZATION": f"If {_FN}, then {_OG}.",
    "BRAINSIMULATION": _s(_BS),
    "ORGANIZEDCOMPUTER": f"If {_BS} and {_OG}, then {_KD}.",
    "BIOLOGICALVIEW": _s(_NOKD),
    "IIT": _s(_IU),
    "DIGITALINTEGRATION": _s(_DI),
    "IITCOMPUTER": f"If {_IU} and {_DI}, then {_NOKD}.",
    "FISHPAIN": "Every fish responds to injury as we do in pain.",
    "ANALOGY": "Every thing that behaves as we do when we are conscious is conscious.",
    "CORTEX": _s(_CE),
    "CORTEXFISH": f"If {_CE}, then no fish is conscious.",
}

ARGUMENTS = {
    "CORTEXFISH": [
        "No fish has a cortex like ours.",
        f"so, if {_CE}, then no fish is conscious.",
    ],
}

HIDDEN = {
    "FISHBEHAVE": "Every fish that responds to injury as we do in pain behaves as we do when "
                  "we are conscious.",
    "FISHEXIST": "Some fish exists.",
}

NOTES = {
    "ORGANIZATIONALINVARIANCE": "Lost: 'by the laws of nature' (nomic "
                                "necessity) has no operator; the grammar has one necessity, "
                                "and metaphysical necessity would be stronger than the claim. "
                                "The sentence keeps the universal over actual systems only. "
                                "The label '(fading qualia)' is dropped.",
    "FUNCTIONALORGANIZATION": "'a functional duplicate of a conscious being' becomes ORGANIZA"
                              "TIONALINVARIANCE's 'system that has the same fine-grained "
                              "functional organization as some conscious being' (one atom Og). "
                              "'mental states are functional roles' is machine_minds' "
                              "FUNCTIONALISM sentence.",
    "BRAINSIMULATION": "'Some possible digital computer' becomes 'it is possible that some "
                       "digital computer'.",
    "ORGANIZEDCOMPUTER": "'If so, given organizational invariance' is spelled out as "
                         "BRAINSIMULATION and ORGANIZATIONALINVARIANCE. 'conscious by running "
                         "the right program' becomes 'in virtue of the fact that that computer "
                         "runs some program, that computer is conscious' ('the right program' "
                         "is the program it runs). The claim is a bridge: without nomic "
                         "necessity, ORGANIZATIONALINVARIANCE about actual systems does not "
                         "reach a merely possible computer by logic alone.",
    "BIOLOGICALVIEW": "'Running a program alone does not make a digital computer conscious' "
                      "becomes the necessary denial of ORGANIZEDCOMPUTER's consequent: no "
                      "digital computer is conscious in virtue of running some program. "
                      "'alone' is carried by 'in virtue of' (the program as the full ground). "
                      "Read as necessary because Searle's thesis is about any possible "
                      "computer; read as actual it does not conflict with a possibility. The "
                      "reason ('consciousness needs causal powers like those of brains') is "
                      "dropped (cf. 'like' comparisons: no grammar).",
    "IIT": "'exactly when' becomes two universals joined by 'and' (the grammar has no "
           "biconditional).",
    "DIGITALINTEGRATION": "'running any program' becomes 'every digital computer that runs "
                          "some program'. 'almost no integrated information' is an opaque "
                          "predicate: 'almost no' is a vague quantity, and it does not entail "
                          "'does not have integrated information'. So IIT plus "
                          "DIGITALINTEGRATION do not give IITCOMPUTER's consequent by logic; "
                          "the bridge claim carries it.",
    "IITCOMPUTER": "'If so, given integrated information theory' spelled out. 'no possible "
                   "digital computer is conscious by running a program' uses BIOLOGICALVIEW's "
                   "sentence.",
    "FISHPAIN": "'Fish respond' is read as universal ('every fish'), not as a generic: a "
                "generic would compile to an opaque atom and give no instance. The colon "
                "gloss (trading pain against reward; painkillers change behaviour) is "
                "dropped. 'respond to injury as we do in pain' is an opaque verb phrase.",
    "ANALOGY": "'Beings' becomes 'thing' (the universal noun), so fish fall under it with no "
               "extra premise. The label '(argument from analogy)' is dropped.",
    "FISHBEHAVE": "Hidden: FISHPAIN says fish respond to injury as we do in pain; ANALOGY is "
                  "about behaving as we do when we are conscious. The atom layer writes Fr -> "
                  "Fu, treating pain behaviour as the behaviour of conscious beings. This is "
                  "the step the analogy argument stakes everything on.",
    "FISHEXIST": "Hidden: 'every fish is conscious' (FISHPAIN, FISHBEHAVE, ANALOGY) and 'no "
                 "fish is conscious' (CORTEXFISH) are consistent if no fish exists.",
    "CORTEX": "'Only animals with a cortex like ours' becomes 'only animals that have a "
              "cortex like ours' (whatever is conscious is such an animal).",
    "CORTEXFISH": "The claim is the conditional the atom layer has (Ce -> not Fu). The reason "
                  "('fish have no cortex like ours') goes to ARGUMENTS; with CORTEX it proves "
                  "the conclusion.",
}
