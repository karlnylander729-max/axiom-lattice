"""Atlas English for the truth cluster."""
from cnl.lexicon import N, A, PN, VS

N("sentence")
A("meaningful"); A("true"); A("false"); A("transparent"); A("gappy")
PN("the liar sentence"); PN("the truth predicate"); PN("our language")
VS("say")

_GB = ("every meaningful statement is such that either that statement is true or that "
       "statement is false")
_GAP = ("some meaningful statement is such that both that statement is not true and that "
        "statement is not false")
_LM = "the liar sentence is meaningful"
_TS = "the truth predicate is transparent"
_RV = "every gappy sentence is such that our language can say that that sentence is not true"

CLAIMS = {
    "LIARMEANS": "The liar sentence is meaningful.",
    "TSCHEMA": "The truth predicate is transparent.",
    "LIAR": f"If {_GB} and {_LM}, then the truth predicate is not transparent.",
    "EXPRESSIVE": _RV[0].upper() + _RV[1:] + ".",
    "REVENGE": f"If {_GAP} and {_LM} and {_TS}, then not {_RV}.",
}

NOTES = {
    "LIARMEANS": "The quoted gloss 'this sentence is false' is dropped: Atlas English has no "
                 "quotation and no self-reference. 'the liar sentence' is a name; its content "
                 "is not compiled, so the liar reasoning itself (lean/Logic.lean) is not "
                 "reproduced here. LIAR states its result.",
    "TSCHEMA": "Opaque predicate 'the truth predicate is transparent'. The schema ''S is true' "
               "and S are intersubstitutable' quantifies over sentences and their quotations; "
               "Atlas English cannot state it as one claim. The TRUTH logic pack is that "
               "schema as a switchable premise for content terms.",
    "LIAR": "'Bivalence, a meaningful liar and the T-schema are not all true' becomes the "
            "equivalent conditional: if the first two hold, the third fails. There is no "
            "sentence negation of a conjunction in the grammar.",
    "EXPRESSIVE": "'say of a gappy sentence that it is not true' becomes 'every gappy sentence "
                  "is such that our language can say that that sentence is not true' (the de "
                  "re 'say of' is the 'is such that' scope; the indefinite 'a gappy sentence' "
                  "is read as any gappy sentence).",
    "REVENGE": "'These do not all hold together' becomes the equivalent conditional with the "
               "last conjunct denied. 'neither true nor false' becomes 'both not true and not "
               "false'; the gloss 'this sentence is false' is dropped as in LIARMEANS.",
}
