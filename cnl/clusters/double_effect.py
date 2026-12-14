"""Atlas English for the double_effect cluster."""
from cnl.g3_arguments import SELFCOST_CLAIM
from cnl.lexicon import N, A, PN, V1, V2, V3, Adv, Doc

N("bystander"); N("person", "people")
A("wrong"); A("permissible")
PN("the trolley"); PN("the one"); PN("the loop"); PN("the man on the footbridge")
PN("permissibility")
PN("the duty not to kill one person"); PN("the duty to save five others from death")
V3("turn", "onto")
V1("push", "the large man off the footbridge")
V1("depend", "on what the agent intends")
V2("harm"); V2("outweigh")
Adv("instrumentally"); Adv("incidentally")
Doc("the means principle"); Doc("act consequentialism")


def _s(text):
    return text[0].upper() + text[1:] + "."


_SW = "turning the trolley onto the one is permissible"
_NOTSW = "turning the trolley onto the one is not permissible"
_PUSHNOT = "pushing the large man off the footbridge is not permissible"
_SEP = ("in virtue of the fact that both pushing the large man off the footbridge "
        "instrumentally harms the man on the footbridge and turning the trolley onto the one incidentally "
        f"harms the one, both {_SW} and {_PUSHNOT}")
_DX = ("it is possible that some person is such that both instrumentally harming that person "
       "is wrong and incidentally harming that person is permissible")
_DA = "the duty not to kill one person outweighs the duty to save five others from death"
_REFUSER = ("some bystander is such that were it the case that that bystander can turn the "
            "trolley onto that bystander, it would be the case that that bystander does "
            "not turn the trolley onto that bystander")

CLAIMS = {
    "SWITCH": _s(_SW),
    "TROLLEYPROBLEM": f"If {_SW} and {_PUSHNOT}, then {_SEP}.",
    "DOUBLEEFFECT": _s(_DX),
    "LOOPCASE": "Turning the trolley onto the loop is permissible.",
    "LOOPMEANS": "If the means principle is true, then turning the trolley onto the loop is not "
                 "permissible.",
    "DDEINTENT": "If the means principle is true, then permissibility depends on what the "
                 "agent intends.",
    "NOINTENT": "Permissibility does not depend on what the agent intends.",
    "SELFCOST": _s(SELFCOST_CLAIM),
    "NOSACRIFICE": f"If {SELFCOST_CLAIM}, then {_NOTSW}.",
    "DDENOTAC": "If the means principle is true, then act consequentialism is false.",
    "DOINGALLOWING": _s(_DA),
    "DDASWITCH": f"If {_DA}, then {_NOTSW}.",
}

ARGUMENTS = {
    "NOSACRIFICE": [_s(_REFUSER), f"so, if {SELFCOST_CLAIM}, then {_NOTSW}."],
}

HIDDEN = {
    "CONTENTISMEANS": f"If {_DX}, then the means principle is true.",
    "SEPARATIONISMEANS": f"If {_SEP}, then the means principle is true.",
}

PACKS = ("ACTS",)

NOTES = {
    "PACKS": "ACTS: a permissible act type is permitted to everyone, a wrong one forbidden to "
             "everyone. It links NOPUSH ('wrong', ethics) to 'not permissible' in "
             "TROLLEYPROBLEM, and SWITCH ('permissible') to SELFCOST's 'it is forbidden that "
             "that bystander turns ...' in the NOSACRIFICE argument.",
    "CASES": "'turning in the switch case' is 'turning the trolley onto the one' (the G3 "
             "vocabulary of SELFCOST); 'turning in the loop case' is 'turning the trolley onto "
             "the loop'; 'pushing' is ethics' 'pushing the large man off the footbridge'. The "
             "cases are fixed act types, not analysed.",
    "TROLLEYPROBLEM": "'what separates the cases is that ...' becomes 'in virtue of the fact "
                      "that both ... instrumentally harms ... and ... incidentally harms ..., "
                      "both turning is permissible and pushing is not'. 'as a means' and 'as a "
                      "side effect' become the adverbs 'instrumentally' and 'incidentally'. The "
                      "label '(the means principle)' is dropped; see SEPARATIONISMEANS.",
    "MAN": "The victim of pushing is the name 'the man on the footbridge': 'the large man' "
           "parses two ways (a name, or Russellian 'the' with 'large' and 'man').",
    "SEPARATIONISMEANS": "Hidden: TROLLEYPROBLEM's consequent explains one pair of cases; the "
                         "atom layer reads it as 'the means principle is true' (atom Dx). The "
                         "explanation is about two different victims (the man on the footbridge, the one), "
                         "so it does not even entail DOUBLEEFFECT's content (one person, two "
                         "ways of harming).",
    "DOUBLEEFFECT": "'can be wrong when ...' becomes 'it is possible that some person is such "
                    "that both instrumentally harming that person is wrong and incidentally "
                    "harming that person is permissible'. 'the same harm' becomes 'harming the "
                    "same person' (harms are not objects here). The label is dropped; see "
                    "CONTENTISMEANS.",
    "CONTENTISMEANS": "Hidden: LOOPMEANS, DDEINTENT and DDENOTAC speak of 'the means "
                      "principle'; DOUBLEEFFECT states its content. The atom layer identifies "
                      "them (one atom Dx). Finding: as DOUBLEEFFECT states it ('can be wrong'), "
                      "the principle is only a possibility claim. It does not say that every "
                      "instrumental harming is wrong, so it cannot by itself forbid turning in "
                      "the loop case (LOOPMEANS).",
    "LOOPMEANS": "Claim = 'the means principle forbids turning there'. The reason 'the one's "
                 "being hit is a means of saving the five' is dropped: with DOUBLEEFFECT's "
                 "weak content (see CONTENTISMEANS) it does not yield the claim.",
    "DDEINTENT": "'permissibility can depend on what the agent intends' is one opaque "
                 "predicate of 'permissibility' (an indirect question, 'what the agent "
                 "intends'). 'can' is read as 'in some cases', inside the predicate, not as "
                 "metaphysical possibility; NOINTENT is its plain negation. The reason 'since "
                 "harming as a means is intending the harm as a means' is dropped (it needs "
                 "intention as a relation to a content plus a link to permissibility).",
    "NOINTENT": "'Whether an act is permissible' (indirect question) is kept opaque, as in "
                "DDEINTENT.",
    "SELFCOST": "The G3 sentence (cnl/g3_arguments.py), unchanged.",
    "NOSACRIFICE": "Claim = 'if SELFCOST, turning in the switch case is not permissible'. "
                   "ARGUMENTS shows the step: with a bystander who would not turn the trolley "
                   "onto himself, SELFCOST forbids him to turn it onto the one, and ACTS makes "
                   "'permissible' permit it to everyone. The text supports that premise only "
                   "with 'may refuse' (from 'no one has a duty to give their life'); 'may "
                   "refuse' does not entail 'would refuse'. That reason is dropped.",
    "DDENOTAC": "'it denies that harming as a means can differ ...' is read as "
                "incompatibility with the means principle. The reason 'ranks acts by "
                "consequences alone' is dropped (it needs a theory of ranking).",
    "DOINGALLOWING": "'even five others' becomes 'the duty to save five others from death'. "
                     "The label is dropped.",
    "DDASWITCH": "'the duty not to kill outweighs the duty to save' is read as the "
                 "DOINGALLOWING sentence (atom Da). The reasons 'a bystander who turns kills "
                 "the one; one who does nothing lets the five die' are dropped: they do not "
                 "reach 'not permissible' without a premise that links outweighing duties to "
                 "permissibility.",
}
