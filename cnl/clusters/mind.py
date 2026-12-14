"""Atlas English for the mind cluster."""
from cnl.lexicon import N, A, add

# "cause" is already a verb (V2 "cause"); the noun gets its own slug, same surface.
add("cause noun", "N", 'noun (mkN "cause")')
A("mental"); N("state"); N("behaviour"); N("event"); A("mental"); N("property", "properties")
A("physical"); N("property", "properties")
A("conscious"); A("sufficient"); A("mental"); A("genuinely overdetermined")

_GAPN = "no mental state is physical"
_MC = "some mental state causes some behaviour"
_CLOSURE = ("every physical event that some cause causes is caused by some sufficient "
            "physical cause")
_DISTINCT = ("every mental state is such that either no mental property is a physical "
             "property or that state is not physical")
_PRODUCTION = ("it is necessary that every event that some sufficient cause causes is such "
               "that every cause that causes that event is sufficient")
_TWO = ("every behaviour that some mental state causes is such that both some sufficient "
        "mental cause causes that behaviour and some sufficient physical cause other than that "
        "cause causes that behaviour")
_OD = "every behaviour that some mental state causes is genuinely overdetermined"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "NATONLY": "Every thing that exists is natural.",
    "QUALIA": "Some conscious mental state exists.",
    "GAP": f"If some conscious mental state exists, then {_GAPN}.",
    "MENTCAUSE": _s(_MC),
    "CLOSURE": _s(_CLOSURE),
    "NOIDENTITY": "No mental property is a physical property.",
    "EXCLUSION": f"If {_CLOSURE} and {_MC} and {_DISTINCT} and {_PRODUCTION}, then {_TWO}.",
    "PRODUCTION": _s(_PRODUCTION),
    "GENUINEOVER": f"If {_TWO}, then {_OD}.",
    "NOOVER": f"If {_MC}, then not {_OD}.",
    "BRIDGE": f"If {_GAPN} and {_MC}, then some thing is irreducibly agent-caused.",
    "PHYSAGENT": "If every mind is physical, then no thing is irreducibly agent-caused.",
    "MINDNAT": "Every mental state that is not physical is not natural.",
}

NOTES = {
    "QUALIA": "'Phenomenal consciousness exists' becomes 'some conscious mental state "
              "exists'. 'conscious' is the phenomenal sense (as in machine_minds).",
    "GAP": "'mental states are non-physical' is read as universal: no mental state is "
           "physical. The labels '(zombie and knowledge arguments)' are dropped.",
    "MENTCAUSE": "'Mental states cause behaviour' is read as existential: mental causation "
                 "happens. A bare generic would not support the conflicts.",
    "CLOSURE": "'physical effect' becomes 'physical event that some cause causes'. "
               "'sufficient' is a property of the cause (causation cluster vocabulary), not "
               "a relation 'sufficient for this effect': the grammar has it as an adjective.",
    "NOIDENTITY": "'are not identical to physical ones' becomes 'no mental property is a "
                  "physical property'. The label '(multiple realizability)' is dropped.",
    "EXCLUSION": "The disjunct '(Dp or N)' sits in an 'and' list, where the grammar has no "
                 "'either'. It is written 'every mental state is such that either Dp or that "
                 "mental state is not physical', which is equivalent to 'Dp or no mental "
                 "state is physical' (Dp has no free variable). PRODUCTION enters as its own "
                 "sentence. 'two distinct sufficient causes, a mental one and a physical one' "
                 "becomes a sufficient mental cause and a sufficient physical cause other than "
                 "that cause (wave 2 'other than': plain distinctness; before, 'that is not "
                 "mental' carried it and was slightly stronger). The 'either' still sits "
                 "inside 'is such that': wave 2 does not allow 'either' as one conjunct of "
                 "an 'and' list (0 parses). "
                 "'systematically' becomes 'every behaviour that some mental state causes'.",
    "PRODUCTION": "Read as necessary, as the causation cluster expects (its NOCOMPETE is the "
                  "possible denial). 'every other cause' becomes 'every cause': a sufficient "
                  "cause is trivially sufficient, so 'other' changes nothing.",
    "GENUINEOVER": "'overdetermined in the genuine sense' is one opaque adjective. The gloss "
                   "'each cause could happen without the other and would then still bring it "
                   "about' is dropped: it needs counterfactuals with two anaphors to two "
                   "causes ('each cause', 'the other'), which the grammar lacks.",
    "NOOVER": "'not systematically' becomes 'not every behaviour that some mental state "
              "causes'. The 'if' clause removes a presupposition: plain 'not every behaviour "
              "that some mental state causes ...' entails that some mental state causes some "
              "behaviour, so NOOVER alone gave MENTCAUSE (the first check found three spurious "
              "conflicts this way). The conditional is the plain denial of 'mental causation "
              "happens and is always genuinely overdetermined'.",
    "BRIDGE": "'irreducible agent causation exists' uses the NATURAL wording (freewill): "
              "'some thing is irreducibly agent-caused'.",
    "PHYSAGENT": "Kept as 'every mind is physical', as the claim says. The atom writes it ¬N "
                 "('not every mental state is non-physical'), which is weaker; no atom "
                 "conflict uses PHYSAGENT.",
    "MINDNAT": "'Non-physical mental states are non-natural' read as universal.",
}
