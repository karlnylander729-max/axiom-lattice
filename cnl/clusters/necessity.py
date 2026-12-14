"""Atlas English for the necessity cluster."""
from cnl.lexicon import N, A, PN, V1, V1modal, V2, add

add("cause noun", "N", 'noun (mkN "cause")')
N("law of nature"); N("justification"); A("non-circular"); PN("induction")
N("idea of necessary connection", "ideas of necessary connection")
N("impression of necessary connection", "impressions of necessary connection")
V2("necessitate")
V1("summarize", "what happens"); V1("govern", "what happens")
V1modal("can", "cannot", "know of necessary connection")
V2("justify")
add("have", "V2", "v2 haveV []")

_NA = "every cause necessitates every event that that cause causes"
_KK = "we can know of necessary connection"
_ID = "we have some idea of necessary connection"
_IO = "we have some impression of necessary connection"
_HL = ("every law of nature is such that both that law of nature summarizes what happens and "
       "that law of nature does not govern what happens")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "CAUSALNECESSITY": _s(_NA),
    "KNOWABLENECESSITY": f"If {_NA}, then {_KK}.",
    "KNOWNEEDSIDEA": f"{_s(_KK)[:-1]} only if {_ID}.",
    "COPYPRINCIPLE": f"{_s(_ID)[:-1]} only if {_IO}.",
    "NOIMPRESSION": "We have no impression of necessary connection.",
    "NECESSITYGOVERNS": f"If {_NA}, then not {_HL}.",
    "NECESSITYINDUCTION": f"If {_KK}, then some non-circular justification justifies induction.",
}

NOTES = {
    "CAUSALNECESSITY": "'Causes necessitate their effects' becomes 'every cause necessitates "
                       "every event that that cause causes'. The gloss 'given the cause, the "
                       "effect must happen' is dropped: 'necessitate' is a primitive relation.",
    "KNOWABLENECESSITY": "'we can know that they do' becomes the KNOWNEEDSIDEA wording 'we "
                         "can know of necessary connection', one opaque modal predicate. The "
                         "faithful 'we can know that every cause necessitates every event that "
                         "that cause causes' parses, but the compiler does not resolve an "
                         "anaphor ('that cause') inside a that-clause. So the link between "
                         "what is known and CAUSALNECESSITY is lost in FOL.",
    "KNOWNEEDSIDEA": "'an idea of it as a feature of causes and effects themselves' becomes "
                     "the noun 'idea of necessary connection', in that sense (not an idea of "
                     "a feature of our minds).",
    "COPYPRINCIPLE": "The general reason 'every idea is copied from an impression' is dropped: "
                     "going from it to this instance needs matching the content of an idea "
                     "with the content of an impression, which the grammar lacks. 'impression "
                     "of necessary connection' is in causes and effects themselves, not the "
                     "feeling of expecting the effect.",
    "NOIMPRESSION": "The reasons ('we perceive only one event followed by another'; 'the only "
                    "impression is our feeling of expecting the effect') are dropped: 'followed "
                    "by' and 'only' over impressions are beyond the grammar, and the second is "
                    "already the sense of the noun.",
    "NECESSITYGOVERNS": "'laws do not only summarize what happens' is the negation of the laws "
                        "cluster sentence for 'laws only summarize what happens' (SUMMARYLAWS).",
    "NECESSITYINDUCTION": "'a non-circular justification of inductive inference exists' uses "
                          "the induction cluster wording.",
}
