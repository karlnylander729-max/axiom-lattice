"""Atlas English for the virtue cluster."""
from cnl.lexicon import N, A, AP, V1, V2, Doc, add

add("act noun", "N", 'noun (mkN "act")')
N("agent")
N("theory of right acts", "theories of right acts")
N("constraint against harming", "constraints against harming")
N("violation of a constraint to prevent more violations of the same constraint by others",
  "violations of a constraint to prevent more violations of the same constraint by others")
A("right"); A("virtuous"); A("true"); A("wrong"); A("agent-relative")
AP("what a virtuous agent would do in the circumstances")
add("be right for", "V2", 'v2be "right for"')
V1(("know", "knew", "known"), "what a virtuous agent would do")
V2("guide")
Doc("virtue ethics"); Doc("deontology"); Doc("act consequentialism")

_WVD = "what a virtuous agent would do in the circumstances"
_VR = (f"every right act is {_WVD} and every act that is {_WVD} is right")
_MIN = ("violation of a constraint to prevent more violations of the same constraint by "
        "others")

CLAIMS = {
    "VIRTUERIGHT": _VR[0].upper() + _VR[1:] + ".",
    "VIRTUERIVAL": "It is necessary that if virtue ethics is true, then both act "
                   "consequentialism is false and deontology is false.",
    "DEONTOLOGY": "Deontology is true.",
    "DEONCONSTR": "If deontology is true, then some agent-relative constraint against harming "
                  "exists.",
    "GUIDANCE": "Every agent that is not virtuous is such that every true theory of right acts "
                "can guide that agent.",
    "NOGUIDE": "If virtue ethics is true, then some true theory of right acts is such that no "
               "agent that does not know what a virtuous agent would do can be guided by that "
               "theory of right acts.",
    "SELFIMPROVE": f"Some act that is right for some agent that is not virtuous is not {_WVD}.",
    "VIRTUENOTSELF": f"If virtue ethics is true, then no act that is not {_WVD} is right for "
                     "some agent.",
    "CONSTRMIN": "If some agent-relative constraint against harming exists, then every "
                 f"{_MIN} is wrong.",
    "PARADOX": f"No {_MIN} is wrong.",
}

HIDDEN = {
    "RIGHTISVIRTUEETHICS": f"If {_VR}, then virtue ethics is true.",
    "NONVIRTUOUSNONKNOWER": "Some agent that is not virtuous does not know what a virtuous "
                            "agent would do.",
    "MINIMIZINGEXISTS": f"Some {_MIN} exists.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T: VIRTUERIVAL ('rivals') and ethics' CONSTRNOTAC ('incompatible') are read as "
             "necessity; T brings them to the actual world.",
    "VIRTUERIGHT": "'if and only if' has no grammar: it is two universal sentences joined by "
                   "'and'. 'a virtuous agent would do it in the circumstances' is one opaque "
                   "predicate of acts (a generic agent inside a counterfactual).",
    "RIGHTISVIRTUEETHICS": "Hidden: VIRTUERIVAL, NOGUIDE and VIRTUENOTSELF speak of 'virtue "
                           "ethics'; VIRTUERIGHT states its criterion. The atom layer "
                           "identifies them (one atom Vr). The bridge is the definition of the "
                           "label.",
    "VIRTUERIVAL": "Claim = 'virtue ethics rivals both other accounts', read as necessary "
                   "incompatibility with act consequentialism and deontology (the atoms Ac, "
                   "Dn). 'consequences' is narrowed to act consequentialism, which it entails. "
                   "The gloss 'rightness rests on the virtuous agent, not on consequences or "
                   "rules' is dropped (grounding of a property is beyond the grammar).",
    "DEONCONSTR": "'includes' read as: if deontology is true, then some such constraint exists "
                  "(ethics' CONSTRAINTS sentence).",
    "GUIDANCE": "'agents who are not yet virtuous' read as every agent that is not virtuous "
                "('yet' is dropped: no tense on adjectives). The agent quantifier comes first, "
                "so 'can' takes scope over one agent and one theory.",
    "NOGUIDE": "'Virtue ethics cannot guide ...': 'virtue ethics' is a Doc (true or false), not "
               "a term, so the sentence says that if virtue ethics is true, some true theory "
               "of right acts (virtue ethics itself) cannot guide such agents. 'already' is "
               "dropped. The label 'guidance objection' is dropped.",
    "NONVIRTUOUSNONKNOWER": "Hidden: GUIDANCE is about agents who are not virtuous; NOGUIDE "
                            "about agents who do not know what a virtuous agent would do. They "
                            "conflict only if some agent is both. The atom layer assumes it.",
    "SELFIMPROVE": "'right for one who is not virtuous' becomes the two-place 'is right for'. "
                   "'would never do' is weakened to 'is not what a virtuous agent would do in "
                   "the circumstances' (the conflict needs only this). The example 'trying to "
                   "overcome one's own vices' is dropped.",
    "VIRTUENOTSELF": "'counts such acts as not right' read as: if virtue ethics is true, no act "
                     "that a virtuous agent would not do is right for anyone. Finding: "
                     "VIRTUERIGHT uses plain 'right', SELFIMPROVE 'right for an agent'; "
                     "VIRTUERIGHT alone does not contradict SELFIMPROVE. VIRTUENOTSELF is the "
                     "link, as in the atom layer.",
    "CONSTRMIN": "'violate a constraint even to prevent more violations of it by others' is "
                 "one opaque noun: the comparative of quantity ('more violations') and the "
                 "purpose clause ('to prevent') are beyond the grammar. 'Agent-relative "
                 "constraints' read as ethics' CONSTRAINTS sentence. 'even' is dropped.",
    "PARADOX": "'It is never wrong to ...' becomes 'no violation ... is wrong' (same opaque "
               "noun as CONSTRMIN).",
    "MINIMIZINGEXISTS": "Hidden: CONSTRMIN says every such violation is wrong, PARADOX that no "
                        "such violation is wrong. These are contraries: both are true if no "
                        "such violation exists. The atom layer (Mz vs ¬Mz) assumes that one "
                        "exists (or is possible).",
}
