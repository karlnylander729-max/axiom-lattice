"""Atlas English for the normative cluster."""
from cnl.lexicon import N, A, PN, Doc, add

N("concept"); N("demon")
A("normative"); A("most basic"); A("admirable")
PN("the concept of value"); PN("the concept of ought"); PN("the concept of a reason")
PN("the concept of fittingness")
add("have a reason to admire", "V2", 'v2 haveV ("a" ++ "reason" ++ "to" ++ "admire")')
Doc("act consequentialism")

_DEMON = ("every demon that is such that if we do not admire that demon, then it will be the "
          "case that we are punished by that demon is such that both we have a reason to admire "
          "that demon and that demon is not admirable")
_NOREASON = "the concept of a reason is not most basic"

CLAIMS = {
    "SOMEBASIC": "Some normative concept is most basic.",
    "BUCKPASSING": "The concept of value is not most basic.",
    "OUGHTREASON": "The concept of ought is not most basic.",
    "REASONEXPLAIN": _NOREASON[0].upper() + _NOREASON[1:] + ".",
    "WRONGKIND": _DEMON[0].upper() + _DEMON[1:] + ".",
    "WKRFIT": f"If {_DEMON}, then {_NOREASON}.",
    "FITACTS": "The concept of fittingness is not most basic.",
    "CONSPRIORITY": "If act consequentialism is true, then the concept of ought is not most "
                    "basic.",
}

HIDDEN = {
    "FOURCANDIDATES": "Every most basic normative concept is such that either that concept is "
                      "the concept of value or that concept is such that either that concept is "
                      "the concept of ought or that concept is such that either that concept is "
                      "the concept of a reason or that concept is the concept of fittingness.",
}

NOTES = {
    "SOMEBASIC": "'more basic than all the others' becomes the lexical adjective 'most basic' "
                 "(Atlas English has no 'other', and 'more basic than every normative concept' "
                 "would include the concept itself). Uniqueness of the most basic concept is "
                 "dropped; no conflict needs it.",
    "FOURCANDIDATES": "Hidden: the atom layer writes SOMEBASIC as Rf ∨ Vf ∨ Of ∨ Tf, so it "
                      "assumes that the most basic concept is one of the four. No claim says "
                      "so; it is a premise of the form 'X is one of A, B, C, D' (LANGUAGE.md "
                      "rule 6). It closes the conflict SOMEBASIC + the four denials. The "
                      "four-way 'either' is nested through 'is such that' (no n-ary 'either').",
    "BUCKPASSING": "'is not the most basic normative concept' becomes 'is not most basic'; the "
                   "four concepts are proper names, with no claim that each is a normative "
                   "concept (no conflict needs it). Same for OUGHTREASON, REASONEXPLAIN and "
                   "FITACTS.",
    "WRONGKIND": "'A demon who ...' read as a universal over demons (the case is hypothetical). "
                 "'unless we admire him' becomes 'if we do not admire that demon'; 'will "
                 "punish us' becomes 'it will be the case that we are punished by that demon' "
                 "(passive, because 'we' has no object form). 'gives us reason to admire him' "
                 "becomes 'we have a reason to admire that demon' (the giving is dropped). "
                 "'though' becomes 'and'.",
    "WKRFIT": "The claim is the 'so' conclusion, as the atom layer reads it (Wk -> ¬Rf). The "
              "reasons ('only reasons of the right kind ground value, and only fit marks out "
              "the right kind') are dropped: 'the right kind' of reason and 'ground' have no "
              "Atlas English form that would make the step provable.",
    "CONSPRIORITY": "The reason 'that theory defines the right from the good' is dropped "
                    "(definition between concepts is not expressible). The conflict through "
                    "act consequentialism is SKIPPED here: no claim in this cluster asserts "
                    "it.",
}
