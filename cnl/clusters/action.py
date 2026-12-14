"""Atlas English for the action cluster."""
from cnl.lexicon import N, A, V1, V2, V3, add

add("act noun", "N", 'noun (mkN "act")')
N("reason"); A("mental"); N("state"); N("behaviour"); N("agent"); N("alternative")
N("deviant causal chain"); A("moral"); N("judgment")
V1("happen"); V1("motivate")
V2("cause"); V2("perform")
V2("exhibit"); V2("freely perform"); V3("perform", "for")
V3("judge", "better than"); V3("desire", "more than")

_WN = ("every agent is such that every act that that agent freely performs is such that that "
       "agent desires no alternative more than that act")
_JW = ("every agent is such that every act is such that if that agent judges some alternative "
       "better than that act, then that agent desires that alternative more than that act")
_AK = ("some agent is such that some act that that agent freely performs is such that that "
       "agent judges some alternative better than that act")
_DV = "some deviant causal chain happens"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "FORREASONS": "We perform some act for some reason.",
    "REASONCAUSES": "It is necessary that every agent that performs some act for some reason is "
                    "such that that reason causes that act.",
    "REASONSMENTAL": "Every reason that causes some act is such that both that reason is a "
                     "mental state and that act is a behaviour.",
    "CAUSALANALYSIS": "It is necessary that every agent that performs some behaviour for some "
                      "reason is such that that reason causes that behaviour and it is necessary "
                      "that every agent is such that every behaviour that that agent exhibits is "
                      "such that every reason that causes that behaviour is such that that agent "
                      "performs that behaviour for that reason.",
    "DEVIANT": _s(_DV),
    "DEVIANTNOSUFF": f"If {_DV}, then it is possible that some agent is such that some "
                     "behaviour that that agent exhibits is such that some reason that causes "
                     "that behaviour is such that that agent does not perform that behaviour "
                     "for that reason.",
    "AKRASIA": _s(_AK),
    "WANTMOST": _s(_WN),
    "JUDGEWANT": _s(_JW),
    "NOAKRASIAPRINC": f"If {_WN} and {_JW}, then no agent is such that some act that that agent "
                      "freely performs is such that that agent judges some alternative better "
                      "than that act.",
    "JUDGEMOTIV": f"If {_JW}, then it is necessary that every moral judgment "
                  "motivates.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): REASONCAUSES and CAUSALANALYSIS say 'needs' and "
             "'just is', read as necessity.",
    "FORREASONS": "'We sometimes act for reasons' becomes 'we perform some act for some "
                  "reason'. 'sometimes' (times) is dropped: only existence matters.",
    "REASONCAUSES": "'act for a reason' is the three-place 'perform X for R'.",
    "REASONSMENTAL": "'Reasons that cause acts are mental states causing behaviour' becomes: "
                     "every reason that causes some act is a mental state, and that act is a "
                     "behaviour. With FORREASONS and REASONCAUSES this gives the mind "
                     "cluster's MENTCAUSE wording 'some mental state causes some behaviour'.",
    "CAUSALANALYSIS": "'just is' becomes necessity in both directions. The kind is "
                      "'behaviour' (the deviant climber does not act), so the first conjunct "
                      "is REASONCAUSES for behaviour.",
    "DEVIANT": "'Deviant causal chains happen' becomes 'some deviant causal chain happens' "
               "(opaque noun). The example (the climber) is dropped.",
    "DEVIANTNOSUFF": "'So being caused by a reason does not suffice' (the 'So' is DEVIANT) "
                     "becomes: if some deviant chain happens, it is possible that a reason "
                     "causes an agent's behaviour that the agent does not perform for that "
                     "reason. This negates only the sufficiency half of CAUSALANALYSIS, "
                     "which is what the claim says.",
    "WANTMOST": "'When free, we always do what we most desire' becomes: every agent desires no "
                "alternative more than any act that the agent freely performs. 'always' "
                "(times) is dropped; 'freely perform' is one verb (an adverb cannot go into "
                "a relative clause). 'we' becomes 'every agent', so AKRASIA can be about "
                "some agent.",
    "JUDGEWANT": "'Judging an act better means desiring it more' becomes the one-way "
                 "conditional (Davidson's P2). 'alternative' and 'act' are two nouns so "
                 "that 'that act' and 'that alternative' do not bind to the same phrase. "
                 "'judge X better than Y' and 'desire X more than Y' are three-place verbs.",
    "AKRASIA": "'Weakness of will happens' becomes: some agent freely performs some act while "
               "judging some alternative better (Davidson's description of incontinence).",
    "NOAKRASIAPRINC": "Finding: with AKRASIA written out, NOAKRASIAPRINC is true by form "
                      "alone. The antecedent restates WANTMOST and JUDGEWANT; the "
                      "consequent is the negation of AKRASIA. The atom layer treats a valid "
                      "inference as a premise.",
    "NEWCONFLICTS": "AKRASIA, JUDGEWANT, WANTMOST conflict without NOAKRASIAPRINC. Real: "
                    "this is Davidson's inconsistent triad (P1, P2, akrasia), and "
                    "NOAKRASIAPRINC is a theorem.",
    "JUDGEMOTIV": "The consequent is the metaethics cluster's INTERNAL sentence word for word "
                  "(the atom M).",
}
