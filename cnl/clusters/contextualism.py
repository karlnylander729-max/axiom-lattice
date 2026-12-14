"""Atlas English for the contextualism cluster."""
from cnl.lexicon import N, A, AP, PN, V2, V3

N("sentence"); N("speaker"); N("context")
N("brain in a vat", "brains in vats")
N("ordinary fact about the external world", "ordinary facts about the external world")
A("ordinary")
AP("sensitive to what is at stake for the subject")
AP("sensitive to the context of the speaker"); AP("sensitive to the context of the assessor")
PN("knowledge"); PN("the word know"); PN("the bank sentence"); PN("the anti-skeptical sentence")
PN("the low-stakes context"); PN("the high-stakes context")
V2("disagree", "with")
V3("assert", "in"); V3("deny", "in")
V2(("hold", "held", "held"), "in")

_NS = "knowledge is not sensitive to what is at stake for the subject"
_CX = "the word know is sensitive to the context of the speaker"
_NOTCX = "the word know is not sensitive to the context of the speaker"
_NOTRX = "the word know is not sensitive to the context of the assessor"
_PAIR = ("speaker that asserts the bank sentence in the low-stakes context disagrees with "
         "{} speaker that denies the bank sentence in the high-stakes context")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LOWBANK": "The bank sentence holds in the low-stakes context.",
    "HIGHBANK": "The bank sentence does not hold in the high-stakes context.",
    "BANKSHIFT": f"If {_NS} and {_NOTCX} and {_NOTRX}, then either the bank sentence does not "
                 "hold in the low-stakes context or the bank sentence holds in the "
                 "high-stakes context.",
    "PURISM": _s(_NS),
    "DISAGREE": "Every " + _PAIR.format("every") + ".",
    "CXNODISAGREE": f"If {_CX}, then no " + _PAIR.format("some") + ".",
    "NOASSESSREL": "No sentence is sensitive to the context of the assessor.",
    "CXANSWER": f"If {_CX}, then the anti-skeptical sentence holds in some ordinary context.",
    "DISQUOTATION": "If the anti-skeptical sentence holds in some ordinary context, then we "
                    "know that we are not brains in vats.",
    "INVARIANTANSWER": "If the bank sentence holds in the low-stakes context and the bank "
                       "sentence is not sensitive to the context of the speaker and the bank "
                       "sentence is not sensitive to the context of the assessor, then we know "
                       "some ordinary fact about the external world.",
}

HIDDEN = {
    "KNOWISSENTENCE": "If the word know is sensitive to the context of the assessor, then some "
                      "sentence is sensitive to the context of the assessor.",
    "BANKFROMKNOW": "If the word know is not sensitive to the context of the speaker, then the "
                    "bank sentence is not sensitive to the context of the speaker.",
    "BANKISSENTENCE": "The bank sentence is a sentence.",
    "SPEAKERSEXIST": "Some speaker asserts the bank sentence in the low-stakes context and some "
                     "speaker denies the bank sentence in the high-stakes context.",
}

NOTES = {
    "NAMES": "'the bank sentence' is 'I know the bank will be open', said by the subject of "
             "DeRose's bank case. 'the anti-skeptical sentence' is 'we know we are not brains "
             "in vats'. 'the low-stakes context' and 'the high-stakes context' are the two "
             "cases ('when little / much is at stake'). The grammar has no quotation, so the "
             "sentences are names; their words do not compile.",
    "SENSITIVE": "Dependence ('depends on', 'differs with', 'makes no difference to whether') "
                 "has no form in the grammar. Each dependence is one opaque predicate: "
                 "'sensitive to what is at stake for the subject' (of knowledge), 'sensitive to "
                 "the context of the speaker' and 'sensitive to the context of the assessor' "
                 "(of the word know or of a sentence).",
    "HIGHBANK": "'I do not know the bank will be open' is true becomes 'the bank sentence is "
                "not true': the negated sentence is true exactly when the sentence is not "
                "(classical negation).",
    "BANKSHIFT": "Written as the contrapositive of the atom form: if purism holds and 'knows' "
                 "shifts with neither context, then not both verdicts. 'With the same "
                 "evidence' is a stipulation of the case and is dropped.",
    "PURISM": "'What is at stake for someone makes no difference to whether they know' "
              "becomes 'knowledge is not sensitive to what is at stake for the subject'.",
    "DISAGREE": "'S knows p' and 'S does not know p' in different contexts become asserting "
                "and denying the bank sentence in the two bank contexts. This is one instance "
                "of the general claim, so it is weaker; the general form needs quantifying "
                "over sentences and their negations.",
    "CXNODISAGREE": "'contextualism is true' becomes the CXANSWER antecedent ('the content of "
                    "knows differs with the context of the speaker'). The reason 'their "
                    "sentences say different things' is dropped. Same instance as DISAGREE.",
    "CXANSWER": "'a speaker says something true with S in an ordinary context' becomes "
                "'S holds in some ordinary context'.",
    "INVARIANTANSWER": "'its truth' is the bank sentence, so the antecedent is about the bank "
                       "sentence, not about the word know (the atom layer uses Cx and Rx for "
                       "both). 'ordinary facts' becomes 'some ordinary fact', as "
                       "in KCLOSURE.",
    "KNOWISSENTENCE": "Hidden: NOASSESSREL is about sentences; BANKSHIFT about the word know. "
                      "The atom Rx is both. The bridge: if 'knows' is assessment-sensitive, "
                      "some sentence is.",
    "BANKFROMKNOW": "Hidden: INVARIANTANSWER is about the bank sentence; DISAGREE with "
                    "CXNODISAGREE, or CXANSWER with DISQUOTATION and NOBIV, deny that the word "
                    "know shifts with the speaker's context. The atom Cx is both. The bridge: "
                    "if 'knows' does not shift, the bank sentence does not.",
    "BANKISSENTENCE": "Hidden: NOASSESSREL is about every sentence; INVARIANTANSWER needs it "
                      "for the bank sentence, which is only a name.",
    "SPEAKERSEXIST": "Hidden: DISAGREE ('every such pair disagrees') and CXNODISAGREE ('no such "
                     "pair disagrees') conflict only if such a pair of speakers exists.",
}
