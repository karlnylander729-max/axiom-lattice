"""Atlas English for the hard_problem cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V1have, V2, add

N("truth"); A("mental"); N("state"); N("zombie"); N("world"); N("explanatory gap")
N("intrinsic nature"); N("thing")
N("account of phenomenal concepts", "accounts of phenomenal concepts")
A("physical"); A("conscious"); A("ideally conceivable")
AP("only about structure and dynamics"); AP("physically explained")
PN("physics"); PN("consciousness"); PN("the actual world")
PN("our judgments that consciousness is hard to explain", plural=True)
PN("our judgments that consciousness exists", plural=True)
V1("exist"); V1("supervene", "on the physical")
V1have("a complete physical and functional explanation in which consciousness plays no part")
V1("give", "reason to believe that consciousness exists")
V2("describe"); V2("rest", "on"); V2("explain"); V2("contain")
add("have", "V2", "v2 haveV []")
add("be a physical duplicate of", "V2", 'v2be "a physical duplicate of"')

_Q = "some conscious mental state exists"
_SZ = "every physical truth is only about structure and dynamics"
_XH = "it is ideally conceivable that some zombie exists"
_AQ = ("some world that is a physical duplicate of the actual world contains no conscious "
       "mental state")
_MM = ("some intrinsic nature that physics does not describe is such that both some physical "
       "thing has that intrinsic nature and consciousness rests on that intrinsic nature")
_QM = ("our judgments that consciousness is hard to explain have a complete physical and "
       "functional explanation in which consciousness plays no part")
_QX = ("some account of phenomenal concepts is such that both that account of phenomenal "
       "concepts explains the explanatory gap and that account of phenomenal concepts is "
       "physically explained")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "STRUCTURE": _s(_SZ),
    "GAPARGUMENT": f"If {_Q} and {_SZ}, then some explanatory gap exists and {_XH}.",
    "CONCEIVEPOSSIBLE": f"If {_XH}, then either {_AQ} or {_MM}.",
    "NOINTRINSICNATURES": "No intrinsic nature that physics does not describe is such that "
                          "both some physical thing has that intrinsic nature and "
                          "consciousness rests on that intrinsic nature.",
    "METAPROBLEM": _s(_QM),
    "DEBUNKING": f"If {_QM}, then our judgments that consciousness is hard to explain do not "
                 "give reason to believe that consciousness exists.",
    "NOREASONNOQ": "If our judgments that consciousness exists do not give reason to believe "
                   "that consciousness exists, then no conscious mental state exists.",
    "PHENOMENALCONCEPTS": f"If {_Q} and every conscious mental state is physical and {_XH}, "
                          f"then {_QX}.",
    "MASTERARGUMENT": "No account of phenomenal concepts is such that both that account of "
                      "phenomenal concepts explains the explanatory gap and that account of "
                      "phenomenal concepts is physically explained.",
}

HIDDEN = {
    "PHYSICALSUPERVENES": "Every mental state that is physical supervenes on the physical.",
    "DEBUNKINGSPREADS": "If our judgments that consciousness is hard to explain do not give "
                        "reason to believe that consciousness exists, then our judgments that "
                        "consciousness exists do not give reason to believe that "
                        "consciousness exists.",
}

NOTES = {
    "VOCABULARY": "'consciousness exists' is the mind cluster's QUALIA wording, 'some "
                  "conscious mental state exists'. 'a zombie world is possible' is the "
                  "machine_minds ZOMBIEPOSS wording (a world that is a physical duplicate of "
                  "the actual world and contains no conscious mental state). Inside opaque "
                  "phrases ('reason to believe that consciousness exists') 'consciousness' "
                  "stays a word.",
    "STRUCTURE": "'say only how things are structured and how that structure changes' is one "
                 "opaque predicate of physical truths: 'only about structure and dynamics'.",
    "GAPARGUMENT": "The claim is the conditional (atoms Q and Sz to Xh). The reason 'truths "
                   "about structure and change never a priori entail that anything is "
                   "conscious' is dropped: a priori entailment between propositions has no "
                   "form in the grammar. 'a zombie is ideally conceivable' becomes 'it is "
                   "ideally conceivable that some zombie exists' (an adjective of a "
                   "proposition).",
    "CONCEIVEPOSSIBLE": "'A unless B' becomes 'either A or B'. The two-dimensional label is "
                        "dropped. 'intrinsic natures ... on which consciousness rests' "
                        "becomes 'some intrinsic nature that physics does not describe is "
                        "such that some physical thing has it and consciousness rests on it'.",
    "NOINTRINSICNATURES": "'Either no such natures, or consciousness does not rest on them' "
                          "is equivalent to the negation of CONCEIVEPOSSIBLE's second "
                          "disjunct, and is written that way.",
    "METAPROBLEM": "The judgments are a plural name; 'a complete physical and functional "
                   "explanation in which consciousness plays no part' is one opaque "
                   "predicate. The parenthetical '(the meta-problem has a solution; "
                   "contested)' is a comment and is dropped.",
    "DEBUNKING": "'those judgments' resolved to the judgments that consciousness is hard to "
                 "explain.",
    "NOREASONNOQ": "'our judgments' read as the atom gloss of Qj: our judgments that "
                   "consciousness exists. '(contested)' is dropped.",
    "PHENOMENALCONCEPTS": "'consciousness ... is physical' becomes 'every conscious mental "
                          "state is physical' (PHYSICALISM entails it). 'phenomenal concepts "
                          "explain the gap' uses the atom gloss of Qx: some account of "
                          "phenomenal concepts explains the gap and is physically explained. "
                          "'the explanatory gap' is a Russellian description.",
    "MASTERARGUMENT": "Written as the exact negation of PHENOMENALCONCEPTS' consequent.",
    "PHYSICALSUPERVENES": "Hidden: the same bridge machine_minds states. The atom N reads "
                          "'physical' (PHYSICALISM) and 'does not supervene on the physical' "
                          "(ZOMBIE) as one atom.",
    "DEBUNKINGSPREADS": "Hidden: DEBUNKING is about judgments that consciousness is hard to "
                        "explain; NOREASONNOQ (atom Qj) about judgments that consciousness "
                        "exists. The atom layer treats them as one. The debunker must extend "
                        "the explanation of the first to the second.",
}
