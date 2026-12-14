"""Atlas English for the intentionality cluster."""
from cnl.lexicon import N, A, PN, V1, V2, add

A("mental"); N("state"); N("content"); N("thought"); N("thinker"); N("being"); N("history")
N("phenomenal character")
A("intrinsic"); A("primitive"); A("natural"); A("conscious"); A("determinate")
PN("mental content"); PN("meaning")
PN("biological function"); PN("inferential role"); PN("phenomenal consciousness")
PN("the best interpretation of behaviour")
V2("fix")
V1("start", "to exist by chance")
add("be an exact physical duplicate of", "V2", 'v2be "an exact physical duplicate of"')
V2("differ", "in belief from")
add("have a thought with the same content as", "V2",
    'v2 haveV ("a" ++ "thought" ++ "with" ++ "the" ++ "same" ++ "content" ++ "as")')

_TL = "biological function fixes mental content"
_IL = "inferential role fixes mental content"
_II = "the best interpretation of behaviour fixes mental content"
_PG = "phenomenal consciousness fixes mental content"
_PT = "mental content is primitive"
_SQ = ("some thinker that differs in belief from some thinker has a thought with the same "
       "content as that thinker")
_UC = "some mental state that has no phenomenal character has some intrinsic content"

CLAIMS = {
    "INTENTIONALITY": f"Some mental state has some content and either {_TL} or it is true that "
                      f"either {_IL} or it is true that either {_II} or it is true that either "
                      f"{_PG} or {_PT}.",
    "SWAMPMAN": "It is possible that some being that has no history is such that both that "
                "being starts to exist by chance and both that being is an exact physical "
                "duplicate of some thinker and that being has some thought that has some "
                "content.",
    "TELEOHISTORY": f"If {_TL}, then it is necessary that no being that has no history has "
                    "some thought that has some content.",
    "SHAREDCONTENT": f"It is possible that {_SQ}.",
    "ROLEHOLISM": f"If {_IL}, then it is necessary that no thinker that differs in belief "
                  "from some thinker has a thought with the same content as that thinker.",
    "CONTENTDETERMINATE": "Meaning is determinate.",
    "INTERPRETINDETERMINACY": f"If {_II}, then meaning is not determinate.",
    "UNCONSCIOUSCONTENT": _UC[0].upper() + _UC[1:] + ".",
    "PHENOMENALUNCONSCIOUS": f"If {_PG}, then no mental state that has no phenomenal "
                             "character has some intrinsic content.",
    "PRIMITIVENONNATURAL": f"If {_PT}, then mental content exists and mental content is not "
                           "natural.",
    "PHENOMENALNEEDSQ": f"If {_PG}, then some conscious mental state exists.",
}

PACKS = ("TRUTH",)

NOTES = {
    "PACKS": "TRUTH: INTENTIONALITY nests its five-way 'or' as 'it is true that either ...'.",
    "INTENTIONALITY": "'something fixes it' is 'X fixes mental content' with the theories as "
                      "names. 'causal and biological functions' becomes 'biological function' "
                      "(TELEOHISTORY's term, one atom Tl). 'nothing beyond the content itself' "
                      "becomes 'mental content is primitive'. 'Some mental states have content' "
                      "uses the noun 'content'; it is not linked to the name 'mental content'.",
    "SWAMPMAN": "'would have' is a possibility: possibly some being with no history starts to "
                "exist by chance, is an exact physical duplicate of some thinker and has some "
                "thought with some content.",
    "TELEOHISTORY": "Read as necessary (a constitutive claim), since SWAMPMAN is a possible "
                    "case. The reason ('which depend on history') is dropped.",
    "SHAREDCONTENT": "'same content' becomes the opaque relation 'has a thought with the same "
                     "content as'; 'differ in some of their beliefs' is 'differs in belief "
                     "from'.",
    "ROLEHOLISM": "Read as necessary (SHAREDCONTENT is a possibility). The reason ('any "
                  "difference in beliefs changes every role') is dropped.",
    "CONTENTDETERMINATE": "Wording shared with the rules cluster (coordinator request). "
                          "'what our thoughts are about' is folded into 'meaning'.",
    "INTERPRETINDETERMINACY": "Consequent denies CONTENTDETERMINATE. The reason "
                              "(incompatible interpretations fit all behaviour) is dropped.",
    "UNCONSCIOUSCONTENT": "The example 'beliefs one is not now thinking of' is dropped. "
                          "'content of their own' becomes 'intrinsic content'.",
    "PRIMITIVENONNATURAL": "'would be a non-natural feature of the world' becomes 'mental "
                           "content exists and is not natural', so NATONLY applies.",
    "PHENOMENALNEEDSQ": "'phenomenal consciousness exists' is the mind cluster's QUALIA "
                        "wording (some conscious mental state exists).",
}
