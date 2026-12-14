"""Atlas English for the disagreement cluster."""
from cnl.lexicon import N, PN, V1modal, V2, VS, Doc, add

N("body of evidence", "bodies of evidence"); N("attitude")
add("be toward", "V2", 'v2be "toward"')
add("be rational given", "V2", 'v2be "rational given"')
add("be an epistemic peer of", "V2", 'v2be "an epistemic peer of"')
PN("luck alone")
V1modal("can", "cannot", "fix which rational attitude we hold")
VS("learn")
V2("disagree", "with")
V2("disagree", "about how to respond to disagreement with")
V2("disagree", "about conciliationism with")
V2(("give", "gave", "given"), "equal weight to the view of")
V2("move", "toward the view of")
Doc("conciliationism")


def _s(text):
    return text[0].upper() + text[1:] + "."


_PERM = ("some body of evidence is such that some proposition is such that at least two "
         "attitudes that are toward that proposition are rational given that body of evidence")


def _case(v):
    return ("every agent is such that every person that is an epistemic peer of that agent is "
            "such that if that agent learns that that person disagrees with that agent, then "
            f"that agent ought to {v} that person")


_EQ = _case("give equal weight to the view of")
_MOVE = _case("move toward the view of")
_META = ("some agent is such that some person that is an epistemic peer of that agent "
         "disagrees about how to respond to disagreement with that agent")
_METACON = ("some agent is such that some person that is an epistemic peer of that agent "
            "disagrees about conciliationism with that agent")

CLAIMS = {
    "REASONABLEDIS": "Some body of evidence is such that some proposition is such that either "
                     "no attitude that is toward that proposition is rational given that body "
                     "of evidence or at least two attitudes that are toward that proposition "
                     "are rational given that body of evidence.",
    "PERMLUCK": f"If {_PERM}, then luck alone can fix which rational attitude we hold.",
    "NOLUCK": "Luck alone cannot fix which rational attitude we hold.",
    "EQUALWEIGHT": _s(_EQ),
    "METADISAGREE": _s(_META),
    "SELFUNDERMINE": f"If {_METACON}, then conciliationism is false.",
    "PERMSTEAD": f"If {_PERM}, then not {_MOVE}.",
}

HIDDEN = {
    "SOMERATIONAL": "Every body of evidence is such that every proposition is such that some "
                    "attitude that is toward that proposition is rational given that body of "
                    "evidence.",
    "EQUALMOVES": f"If {_EQ}, then {_MOVE}.",
    "EQUALISCONCILIATION": f"If {_EQ}, then conciliationism is true.",
    "METAISCONCILIATION": f"If {_META}, then {_METACON}.",
}

NOTES = {
    "REASONABLEDIS": "'does not make exactly one attitude rational' has no 'exactly one' "
                     "determiner; it is spelled out as 'either no attitude ... or at least two "
                     "attitudes ...' (logically the same). 'make rational' becomes the "
                     "two-place 'is rational given'; 'attitude toward' becomes 'attitude that "
                     "is toward'. 'Evidence' is counted as 'body of evidence'.",
    "SOMERATIONAL": "Hidden: PERMLUCK and PERMSTEAD start from 'more than one rational "
                    "attitude' (at least two); REASONABLEDIS only denies 'exactly one', which "
                    "allows none. The atom layer reads ¬Un as permissivism, so it assumes that "
                    "every body of evidence makes some attitude to each proposition rational.",
    "PERMLUCK": "'luck alone can fix which one we hold' contains an indirect question ('which "
                "one'). It is kept as one opaque predicate of 'luck alone' (modal 'can'); "
                "NOLUCK is its negation ('cannot'). The antecedent reads 'evidence allows' as "
                "existential: some body of evidence, some proposition.",
    "NOLUCK": "Same opaque predicate as PERMLUCK, negated.",
    "EQUALWEIGHT": "'On learning that an epistemic peer disagrees' becomes a conditional inside "
                   "'every agent ... every person that is an epistemic peer of that agent'. "
                   "'give the peer's view the same weight as one's own' is one opaque "
                   "predicate 'give equal weight to the view of'. The label "
                   "'(conciliationism)' is dropped; see EQUALISCONCILIATION.",
    "METADISAGREE": "'Epistemic peers disagree' read as existential: some agent and some peer "
                    "of that agent. 'about how to respond to disagreement' is inside the verb "
                    "(an indirect question).",
    "SELFUNDERMINE": "Claim = 'if peers disagree about conciliationism, it cannot be correct'. "
                     "The reason 'applied to itself it tells us to give it up' is dropped: "
                     "self-application of a norm is beyond the grammar (it quantifies over the "
                     "content of a theory).",
    "EQUALISCONCILIATION": "Hidden: EQUALWEIGHT states a norm; SELFUNDERMINE speaks of "
                           "'conciliationism'. The atom layer identifies the two (one atom Eq). "
                           "The bridge is the definition of the label.",
    "METAISCONCILIATION": "Hidden: METADISAGREE is about disagreement 'about how to respond to "
                          "disagreement'; SELFUNDERMINE needs disagreement 'about "
                          "conciliationism'. The atom layer uses one atom Mg for both. A "
                          "disagreement about how to respond need not be a disagreement about "
                          "conciliationism (it may be among rival steadfast views).",
    "PERMSTEAD": "Claim = 'if evidence allows more than one rational attitude, one need not "
                 "move toward the peer's view'. 'need not' becomes 'not every agent ... ought "
                 "to'. The reason 'a disagreeing peer can be as rational as oneself' is "
                 "dropped: it does not reach the conclusion without an unstated premise.",
    "EQUALMOVES": "Hidden: PERMSTEAD denies an obligation to 'move toward' the peer's view; "
                  "EQUALWEIGHT asserts an obligation to 'give equal weight'. The atom layer "
                  "writes ¬Eq for PERMSTEAD, so it assumes that the equal-weight obligation "
                  "brings an obligation to move toward the view.",
}
