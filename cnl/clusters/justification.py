"""Atlas English for the justification cluster."""
from cnl.lexicon import N, A, PN, V1, V1have, V2, add

N("belief"); N("agent"); N("animal")
N("process", "processes"); N("young child", "young children")
N("victim of a deceiving demon", "victims of a deceiving demon")
N("clairvoyant"); N("clairvoyant belief")
N("reason to trust clairvoyance", "reasons to trust clairvoyance")
A("justified"); A("reliable")
PN("induction")
V2("produce")
V1have("experiences just like ours")
add("have a reason for", "V2", 'v2 haveV "a reason for"')
N("being"); V1("reflect")
add("know by reflection", "VS",
    '{s = \\\\a => fin (irr "know" "knew" "known") ! a ++ "by" ++ "reflection" ; '
    'inf = "know" ++ "by" ++ "reflection" ; ger = "knowing" ++ "by" ++ "reflection"}')

# Shared with skeptic_responses (ACCESSNOPROCESS): keep identical.
ACCESS = ("every belief that some agent has is such that that agent either can know by "
          "reflection that that belief is justified or can know by reflection that that belief "
          "is not justified")

_REL = ("every justified belief is such that in virtue of the fact that some reliable process "
        "produces that belief, that belief is justified")
_VICTIM = "victim of a deceiving demon that has experiences just like ours"
_CLAIR = "reliable clairvoyant that has no reason to trust clairvoyance"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "RELIABILISM": _s(_REL),
    "NEWDEMON": f"If we have some justified belief, then every {_VICTIM} has some justified "
                "belief.",
    "DEMONREL": f"If {_REL}, then every {_VICTIM} is such that no belief that that victim of a "
                "deceiving demon has is justified.",
    "CLAIRVOYANT": f"Every {_CLAIR} has no justified clairvoyant belief.",
    "CLAIRVOYREL": f"If {_REL}, then every {_CLAIR} is such that every clairvoyant belief that "
                   "that clairvoyant has is justified.",
    "KIDSJUST": "Some young child has some justified belief and some animal has some justified "
                "belief.",
    "RELNOREASON": f"If {_REL}, then it is possible that some agent has some justified belief "
                   "that is such that that agent does not have a reason for that belief.",
    "RELINDUCT": f"If {_REL}, then induction is justified.",
    "ACCESSJ": _s(ACCESS),
    "RIVALJ": f"It is not the case that both {ACCESS} and {_REL}.",
    "ACCESSKIDS": f"If {ACCESS}, then no being that cannot reflect has some justified belief.",
}

ARGUMENTS = {
    "DEMONREL": [
        f"Every {_VICTIM} is such that every belief that that victim of a deceiving demon has "
        "is such that no reliable process produces that belief.",
        f"so, if {_REL}, then every {_VICTIM} is such that no belief that that victim of a "
        "deceiving demon has is justified.",
    ],
}

HIDDEN = {
    "OURJUSTIFIED": "We have some justified belief.",
    "VICTIMEXISTS": f"Some {_VICTIM} exists.",
    "CLAIRVOYANTBELIEF": f"Some {_CLAIR} has some clairvoyant belief.",
    "CHILDNOREFLECT": "Every young child both is a being and cannot reflect.",
}

PACKS = ()

NOTES = {
    "RELIABILISM": "'what mainly makes it justified' becomes a full ground ('in virtue of the "
                   "fact that'). The grammar has no partial or main ground, so the sentence is "
                   "stronger than 'mainly'. 'produced' becomes present 'produces'. The other "
                   "claims say 'if reliabilism is true'; they use this sentence as the "
                   "antecedent.",
    "NEWDEMON": "Equative 'as justified as ours' has no form in the grammar (only 'more A "
                "than'). The sentence keeps one consequence of it: if our beliefs are "
                "justified, the victim's beliefs are justified. 'has experiences just like "
                "ours' is one fixed predicate. The label 'new evil "
                "demon' is dropped.",
    "DEMONREL": "The 'since' reason (unreliable processes produced the victim's beliefs) goes "
                "to ARGUMENTS as 'no reliable process produces' them; the argument is proved "
                "(the ground in RELIABILISM is factive).",
    "CLAIRVOYANT": "'beliefs from it' becomes 'clairvoyant belief' (one noun). 'that ability' "
                   "becomes 'clairvoyance'.",
    "CLAIRVOYREL": "The reason 'a reliable process is enough for justification' is dropped; "
                   "it is a sufficiency reading of RELIABILISM, which the ground sentence does "
                   "not state as a separate premise.",
    "KIDSJUST": "Generic 'young children and animals have justified beliefs' becomes two "
                "existentials. This is weaker than the generic, so it is faithful; it is "
                "enough for every conflict.",
    "RELNOREASON": "'can be justified without the subject having a reason' becomes 'it is "
                   "possible that some agent has some justified belief that that agent does "
                   "not have a reason for'.",
    "RELINDUCT": "The reason 'inductive inference is reliable' is dropped. With it the "
                 "argument still needs a bridge from reliable inference to justified "
                 "inference. 'induction is justified' is the induction cluster's INDUCTIONJ "
                 "sentence.",
    "OURJUSTIFIED": "Hidden: NEWDEMON keeps only 'if ours are justified, theirs are'. The "
                    "conflict with DEMONREL needs our beliefs to be justified.",
    "VICTIMEXISTS": "Hidden: the demon case is a thought experiment. The atom layer treats "
                    "the victim as real: NEWDEMON and DEMONREL conflict only if some victim "
                    "exists. A modal reading (a possible victim) would also need DEMONREL to "
                    "hold of necessity.",
    "CLAIRVOYANTBELIEF": "Hidden: CLAIRVOYANT ('no justified clairvoyant belief') and "
                         "CLAIRVOYREL ('every clairvoyant belief is justified') conflict only "
                         "if such a clairvoyant has some clairvoyant belief.",
    "ACCESSJ": "Wave 2. 'Whether a belief is justified depends only on what the subject can "
               "know by reflection' becomes 'the subject either can know by reflection that it "
               "is justified or can know by reflection that it is not' (VP coordination plus "
               "'can'): the embedded question 'whether' is the two-way disjunction. Lost: "
               "'depends only on' (supervenience on reflectively knowable facts) has no "
               "form; the sentence states the access condition that it gives (Chisholm's "
               "'one can know by reflection whether one is justified'), not the dependence. "
               "'know by reflection' is one attitude verb (VS). The sentence is the module "
               "constant ACCESS, shared with skeptic_responses.",
    "RIVALJ": "Wave 2: the asserted proposition is 'the two views compete', i.e. 'it is not "
              "the case that both ACCESSJ and RELIABILISM'. The reason ('reflection alone "
              "cannot tell whether a process is reliable') is dropped: with it the argument "
              "still needs a bridge from 'justified in virtue of a reliable process' to "
              "'knowable by reflection only if the reliability is'.",
    "ACCESSKIDS": "Wave 2: 'beings unable to reflect' becomes 'being that cannot reflect' "
                  "('cannot' = not possible). 'justification depends only on what reflection "
                  "can tell' is the ACCESSJ sentence.",
    "CHILDNOREFLECT": "Hidden: ACCESSKIDS speaks of beings that cannot reflect and KIDSJUST "
                      "of young children. The atom layer reads Yc as true of beings unable "
                      "to reflect; the conflict needs young children to be such beings. Only "
                      "young children are needed (KIDSJUST's animal is not).",
}
