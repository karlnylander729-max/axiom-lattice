"""Atlas English for the rules cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, V3, Adv

N("disposition to use a word", "dispositions to use a word")
N("inner state"); N("agreement with a community", "agreements with a community")
N("basic fact about the speaker", "basic facts about the speaker")
N("state of a finite mind", "states of a finite mind")
N("person", "people"); N("rule"); N("sign"); N("thing")
A("determinate"); A("normative")
AP("isolated from birth")
PN("meaning")
V2("fix"); V2("follow"); V3(("mean", "meant", "meant"), "by")
V1("fix", "how a word applies to infinitely many new cases")
Adv("by itself")

_DY = "meaning is determinate"
_DU = "some disposition to use a word fixes meaning"
_MA = "some agreement with a community fixes meaning"
_MP = "some basic fact about the speaker fixes meaning"
_FZ = "some state of a finite mind fixes how a word applies to infinitely many new cases"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MEANINGFIXED": f"If {_DY}, then some thing that fixes meaning is such that either that "
                    "thing is a disposition to use a word or that thing is such that either "
                    "that thing is an inner state or that thing is such that either that thing "
                    "is an agreement with a community or that thing is a basic fact about the "
                    "speaker.",
    "NORMATIVITY": "Meaning is normative.",
    "NORMDISPOSITION": "If meaning is normative, then it is necessary that no disposition to "
                       "use a word fixes meaning.",
    "INTERPRETREGRESS": "No inner state by itself fixes meaning.",
    "ISOLATEDRULES": "It is possible that some person that is isolated from birth is such that "
                     "both that person follows some rule and that person means some thing by "
                     "some sign.",
    "COMMUNITYISOLATED": f"If {_MA}, then it is necessary that no person that is isolated from "
                         "birth means some thing by some sign.",
    "FINITESTATE": "It is necessary that no state of a finite mind by itself fixes how a word "
                   "applies to infinitely many new cases.",
    "PRIMITIVEFINITE": f"If {_MP}, then {_FZ}.",
}

HIDDEN = {
    "INNERALONE": "Every inner state that fixes meaning by itself fixes meaning.",
    "PRIMITIVEALONE": "Every state of a finite mind that fixes how a word applies to infinitely "
                      "many new cases by itself fixes how a word applies to infinitely many new "
                      "cases.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): NORMDISPOSITION ('cannot') and FINITESTATE "
             "('could not') are necessities; MEANINGFIXED and PRIMITIVEFINITE are about the "
             "actual world. Without T the dispositional and primitivist horns stay open.",
    "MEANINGFIXED": "'something fixes what a speaker means' becomes 'some thing that fixes "
                    "meaning'. The four-way list is nested 'is such that either ... or ...' "
                    "(the grammar has two-way 'either' only). 'dispositions to use the word' "
                    "becomes one noun 'disposition to use a word'. 'Meaning is determinate' is "
                    "an opaque predicate of the name 'meaning'; the intentionality cluster's "
                    "CONTENTDETERMINATE must use the same sentence for the atom conflict to "
                    "hold (it is SKIPPED until then).",
    "NORMATIVITY": "The colon gloss ('what a word means fixes how it ought to be applied, not "
                   "how it will be applied') is dropped: it needs 'ought to be applied' with a "
                   "passive and a future contrast on the same word.",
    "NORMDISPOSITION": "'If so' is spelled out. 'cannot fix' becomes 'it is necessary that no "
                       "... fixes'. The reason ('they say only how a speaker will apply a word, "
                       "errors included') is dropped.",
    "INTERPRETREGRESS": "The reason (any image can be interpreted to fit any use; the "
                        "interpretation needs fixing in turn) is dropped: it is a regress "
                        "argument over interpretations, not one proposition. 'by itself' is "
                        "kept as an adverb.",
    "INNERALONE": "Hidden: MEANINGFIXED says an inner state fixes meaning; INTERPRETREGRESS "
                  "denies only that an inner state fixes it by itself. The atom Is conflates "
                  "the two. The dilemma needs each candidate in MEANINGFIXED to be a sole "
                  "fixer: an inner state plus an interpretation escapes INTERPRETREGRESS.",
    "PRIMITIVEALONE": "Hidden, same gap as INNERALONE: FINITESTATE denies only that a finite "
                      "state fixes infinitely many applications by itself. PRIMITIVEFINITE "
                      "says it fixes them. The primitivist (sui generis state) reading is "
                      "exactly that it does so by itself, but the claim does not say so.",
    "ISOLATEDRULES": "'a person who lived alone from birth' and COMMUNITYISOLATED's 'someone "
                     "who never had a community' become one predicate 'isolated from birth' "
                     "(the atom layer uses one atom Iz). 'follow rules and mean things by "
                     "signs' becomes 'some rule' and 'some thing by some sign'.",
    "COMMUNITYISOLATED": "'agreement with a community fixes meaning' becomes 'some agreement "
                         "with a community fixes meaning' (MEANINGFIXED's disjunct). 'means "
                         "nothing' becomes 'no ... means some thing by some sign'. The "
                         "consequent is read as necessary: the claim is about any possible "
                         "isolated person (ISOLATEDRULES says 'could'). Read as actual only, "
                         "it does not conflict with ISOLATEDRULES.",
    "PRIMITIVEFINITE": "'meaning is a basic state of the speaker' becomes MEANINGFIXED's "
                       "disjunct 'some basic fact about the speaker fixes meaning'. 'a finite "
                       "mind's state fixes infinitely many applications' uses FINITESTATE's "
                       "wording without 'by itself': see PRIMITIVEALONE.",
    "FINITESTATE": "'could not' becomes 'it is necessary that no'. 'how a word applies to "
                   "infinitely many new cases' is part of an opaque verb phrase.",
}
