"""Atlas English for the libet cluster."""
from cnl.lexicon import N, A, PN, V1, V2, add

add("act noun", "N", 'noun (mkN "act")')
N("choice"); A("mental"); N("state"); N("behaviour"); N("brain activity", "brain activities")
A("conscious"); A("unconscious")
PN("the readiness potential")
V1("start", "before the reported time of conscious choice")
V2("start"); V2("veto"); V2("perform")

_LB = "the readiness potential starts before the reported time of conscious choice"
_CW = "every act that we perform is started by some conscious choice"
_NOTCW = "no act that we perform is started by some conscious choice"
_VT = "some conscious choice can veto some act that some brain activity starts"
_NOTVT = "no conscious choice can veto some act that some brain activity starts"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "RPPRECEDES": _s(_LB),
    "RPINITIATES": f"If {_LB}, then {_NOTCW}.",
    "CONSCIOUSWILL": _s(_CW),
    "SOURCEWILL": f"It is necessary that if both not {_CW} and {_NOTVT}, then we do not have "
                  "source freedom.",
    "VETONEURO": _s(_NOTVT),
    "WILLCAUSE": f"If {_CW}, then some mental state causes some behaviour.",
}

HIDDEN = {
    "WEACT": "We perform some act.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T: SOURCEWILL says 'needs', read as necessity. Without T it says nothing about "
             "the actual world, and the conflict through SOURCEWILL does not hold.",
    "RPPRECEDES": "'Starts before the reported time of conscious choice' is one opaque "
                  "predicate: the grammar has no time comparison ('before' an event). The "
                  "hyphen in 'readiness-potential' is dropped to match RPINITIATES.",
    "RPINITIATES": "'Conscious choices do not start our acts' read as 'no act that we perform "
                   "is started by some conscious choice'.",
    "CONSCIOUSWILL": "'Conscious choices start our acts' read as: every act that we perform is "
                     "started by some conscious choice.",
    "SOURCEWILL": "'Source freedom needs conscious will to start or veto our acts' is written "
                  "as its contrapositive: necessarily, if conscious choice neither starts all "
                  "our acts nor can veto an act that brain activity starts, we lack source "
                  "freedom. The grammar has no 'if A, then either B or C' under 'it is "
                  "necessary that'. The comment '(contested)' is dropped.",
    "VETONEURO": "The claim is 'the veto is not conscious will': no conscious choice can veto "
                 "an act that brain activity starts. The reason ('unconscious brain activity "
                 "comes before the veto too') is dropped: it needs a time comparison that the "
                 "grammar lacks, and it does not entail the claim without a further premise "
                 "(that an act preceded by unconscious activity is not consciously willed).",
    "WILLCAUSE": "'Mental states cause behaviour' read as existential: some mental state "
                 "causes some behaviour. 'Acts' in the antecedent read as 'our acts', as in the "
                 "atom Cw.",
    "WEACT": "Hidden: CONSCIOUSWILL ('every act that we perform ...') and RPINITIATES ('no act "
             "that we perform ...') are both true if we perform no act. The atom layer "
             "treats them as contradictory, which assumes that we perform some act.",
}
