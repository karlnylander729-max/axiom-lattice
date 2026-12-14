"""Atlas English for the attitudes cluster."""
from cnl.lexicon import N, A, PN, V1, V2, VS

N("belief"); N("theory"); N("person", "people"); A("mental"); N("state"); N("content")
N("phenomenal character"); N("chess program"); N("internal representation")
N("pattern of dispositions", "patterns of dispositions")
N("disposition to behave", "dispositions to behave")
A("false"); A("stored"); A("intrinsic"); A("completely paralysed")
PN("folk psychology")
VS("believe"); VS("represent")
V2("posit"); V2("store"); V2("assert"); V2("express")
V1("move", "the queen out early")

_QUEEN = "that chess program ought to move the queen out early"
_CHESS = (f"it is possible that some chess program is such that both that chess program "
          f"believes that {_QUEEN} and that chess program stores no internal representation "
          f"that represents that {_QUEEN}")
_PARA = ("it is possible that some completely paralysed person that has no disposition to "
         "behave has some belief")
_RK = "every belief is a stored internal representation"
_DJ = "every belief is a pattern of dispositions"
_HJ = "every belief has some phenomenal character"
_UC = ("it is possible that some mental state that has no phenomenal character has some "
       "intrinsic content")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "BELIEFSEXIST": "Some belief exists.",
    "FOLKFALSE": "Folk psychology is a false theory.",
    "ELIMINATION": "No thing that some false theory posits exists.",
    "BELIEFNATURE": f"If some belief exists, then either {_RK} or it is true that either {_DJ} "
                    f"or {_HJ}.",
    "CHESSPROGRAM": _s(_CHESS),
    "CHESSREPRESENT": f"If {_CHESS}, then not {_RK}.",
    "PARALYSIS": _s(_PARA),
    "PARALYSISDISPOSITION": f"If {_PARA}, then not {_DJ}.",
    "SLEEPBELIEF": f"If {_UC}, then not {_HJ}.",
}

ARGUMENTS = {
    "BELIEFSEXIST": [
        "Every person that asserts some theory expresses some belief that exists.",
        "Some person asserts some theory.",
        "So, some belief exists.",
    ],
}

HIDDEN = {
    "FOLKPOSITSBELIEF": "Folk psychology posits every belief.",
}

PACKS = ("T", "TRUTH")

NOTES = {
    "PACKS": "T: SLEEPBELIEF says 'can have'; UNCONSCIOUSCONTENT is actual, so the step needs "
             "truth to imply possibility. TRUTH: BELIEFNATURE nests its three-way 'or'.",
    "BELIEFSEXIST": "The claim is the conclusion. The reason is the BELIEFSEXIST argument "
                    "(proved); its premise 'some person asserts some theory' is implicit in "
                    "the original. 'eliminativism included' is dropped.",
    "FOLKFALSE": "The reasons (no growth; fails to explain sleep, learning, mental disease) "
                 "are dropped: they do not entail falsity.",
    "ELIMINATION": "'The things a false theory posits' becomes 'no thing that some false "
                   "theory posits exists'. See FOLKPOSITSBELIEF.",
    "FOLKPOSITSBELIEF": "Hidden: ELIMINATION is about what false theories posit; the atom layer "
                        "applies it to beliefs without saying folk psychology posits beliefs.",
    "BELIEFNATURE": "'to have one is to have X' becomes 'every belief is X'. 'a state with "
                    "phenomenal character' becomes 'has some phenomenal character'.",
    "CHESSPROGRAM": "'its queen' becomes 'the queen' (no pronouns). 'without storing any "
                    "representation with that content' becomes 'stores no internal "
                    "representation that represents that ...' with the same that-clause. "
                    "'ought' is the deontic word; it sits inside a belief, so nothing follows.",
    "CHESSREPRESENT": "'If so' is spelled out as CHESSPROGRAM.",
    "PARALYSIS": "'with no disposition to behave in any way' becomes 'that has no disposition "
                 "to behave'. 'can still' becomes 'it is possible that'.",
    "SLEEPBELIEF": "'a belief is not a state with phenomenal character' is read as 'not every "
                   "belief ...' (the atom ¬Hj). 'content of their own' is 'intrinsic content' "
                   "(as in intentionality). The reason (beliefs persist through dreamless "
                   "sleep) is dropped.",
}
