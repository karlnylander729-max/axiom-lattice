"""Atlas English for the wellbeing cluster (MACHINE and MACHINEHD belong to hedonism)."""
from cnl.lexicon import N, AP, V1, V2, VS, Doc, add

# Same entries as hedonism (identical entries merge): its HEDONISM sentence is the atom Hd.
N("experience")
AP("intrinsically good or bad for us")

N("stranger")
V1("recover")
VS("desire")
add("have met", "V2", 'v2 haveV "met"')
V2("benefit", "from the recovery of")
V2("care", "about")
add("have a disposition to care about", "V2",
    'v2 haveV ("a" ++ "disposition" ++ "to" ++ "care" ++ "about")')
add("be good for", "V2", 'v2be "good for"')
Doc("the desire theory"); Doc("the objective list theory")

_CASE = ("some person has met some stranger and that person desires that that stranger recovers "
         "and that stranger recovers and it will always be the case that that person does not "
         "know that that stranger recovers")
_OL = "the objective list theory is true"

CLAIMS = {
    "THREEVIEWS": "If some thing that is not an experience is intrinsically good or bad for us "
                  f"and the desire theory is false, then {_OL}.",
    "STRANGER": f"If {_CASE}, then that person does not benefit from the recovery of that "
                "stranger.",
    "DESIRESTRANGER": f"If the desire theory is true and {_CASE}, then that person benefits "
                      "from the recovery of that stranger.",
    "RESONANCE": "Every thing that is good for some person is such that either that person "
                 "cares about that thing or that person has a disposition to care about that "
                 "thing.",
    "LISTALIEN": f"If {_OL}, then some thing is good for some person that is such that both "
                 "that person does not care about that thing and that person does not have a "
                 "disposition to care about that thing.",
}

HIDDEN = {
    "STRANGERCASE": "Some person is such that some stranger is such that both that person has "
                    "met that stranger and both that person desires that that stranger recovers "
                    "and both that stranger recovers and it will always be the case that that "
                    "person does not know that that stranger recovers.",
}

NOTES = {
    "THREEVIEWS": "'Well-being is A, B, or C' becomes the truth of one of three theories, as "
                  "the atom layer reads it (Hd ∨ Dw ∨ Ol). The three-way 'or' is written as "
                  "'if not A and not B, then C' (equivalent; Atlas English 'either' is binary). "
                  "'not A' is the hedonism cluster's denial of HEDONISM ('some thing that is not "
                  "an experience is intrinsically good or bad for us', the MACHINEHD "
                  "consequent). The desire and list glosses stay inside the theory names.",
    "STRANGER": "Parfit's 'I' becomes any person (the antecedent's 'some person', universal "
                "by the donkey rule). 'a stranger I met' becomes 'some stranger' that that "
                "person 'has met' (present perfect kept inside one opaque predicate). 'without "
                "my ever learning of it' becomes 'it will always be the case that that person "
                "does not know that that stranger recovers' (later times only; 'learn' read as "
                "coming to know). 'my life goes no better' becomes 'does not benefit from the "
                "recovery of that stranger' (one opaque predicate; 'the recovery of' is not "
                "linked to 'recovers').",
    "DESIRESTRANGER": "'On the desire theory' becomes the antecedent 'the desire theory is "
                      "true'. 'that satisfied desire' is the case of STRANGER, restated.",
    "STRANGERCASE": "Hidden: STRANGER and DESIRESTRANGER are universal over cases; with the "
                    "desire theory they conflict only if some such case exists. The atom layer "
                    "(Sg vs ¬Sg) assumes one. It is a thought experiment, so the honest "
                    "premise is only that the case is actual.",
    "RESONANCE": "'Nothing is good for a person unless ...' becomes 'every thing that is good "
                 "for some person is such that either ...'. 'it engages what that person cares "
                 "about' becomes 'that person cares about that thing': LISTALIEN states the "
                 "denial in these terms, and the atom conflict needs them to match. 'would care "
                 "about' (a counterfactual without its antecedent) becomes 'has a disposition to "
                 "care about'.",
    "LISTALIEN": "'On the objective list' becomes 'the objective list theory is true'. 'goods "
                 "benefit a person' becomes 'some thing is good for some person' ('benefit' = "
                 "'is good for', one predicate with RESONANCE; 'goods' = things on the list, "
                 "left implicit). 'never would' becomes 'does not have a disposition to care "
                 "about'. Read as existential and actual; a possible case would not contradict "
                 "RESONANCE.",
    "MACHINE": "MACHINE and MACHINEHD are hedonism's axioms; conflicts using them are SKIPPED "
               "until hedonism has a file.",
}
