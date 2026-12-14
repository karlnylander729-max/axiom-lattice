"""Atlas English for the gender cluster."""
from cnl.lexicon import N, A, V1have, V2

N("person", "people"); N("woman", "women"); N("man")
N("trans woman", "trans women"); A("social"); N("position")
N("adult human female"); N("adult human male")
A("female")
V1have("the gender identity of a woman")
V1have("a place in society as a woman")
V2("occupy")
V2("consist", "in")

_GX = "being a woman consists in being an adult human female"
_GP = "being a woman consists in having the gender identity of a woman"
_GQ = "being a woman consists in having a place in society as a woman"
_WS = ("social position is such that every woman is such that in virtue of the fact that that "
       "woman occupies that position, that woman is a woman")

CLAIMS = {
    "GENDERREAL": f"Some person is a woman and some person is a man and either {_GX} or it is "
                  f"true that either {_GP} or {_GQ}.",
    "SEXGENDER": "Being a woman does not consist in being an adult human female and being a man "
                 "does not consist in being an adult human male.",
    "TRANSWOMEN": _GX[0].upper() + _GX[1:].replace(" consists", " does not consist") + ".",
    "CIRCULARITY": f"It is necessary that {_GP.replace(' consists', ' does not consist')}.",
    "SOCIALSHARED": f"If {_GQ}, then some {_WS}.",
    "COMMONALITY": f"No {_WS}.",
}

ARGUMENTS = {
    "TRANSWOMEN": ["Every trans woman is a woman.",
                   "Some trans woman is not female.",
                   f"If {_GX}, then every woman is female.",
                   "so, " + _GX.replace(" consists", " does not consist") + "."],
}

PACKS = ("T", "TRUTH")

NOTES = {
    "PACKS": "T: CIRCULARITY says 'cannot', read as necessity; GENDERREAL's disjunct is about "
             "the actual world, so the clash needs necessity to imply truth. TRUTH: "
             "GENDERREAL nests a disjunction as 'it is true that either ...', which TRUTH "
             "unpacks.",
    "VIEWS": "'Being a woman is being X' is 'being a woman consists in being X': an opaque "
             "relation between two gerund terms (the grammar has no identity between noun "
             "phrases other than names; 'is the same as' would need a negated copular verb). The three views are three such sentences, used word "
             "for word in every claim. The social view's gloss (how one is seen and treated "
             "because of observed or imagined sex) is folded into 'a place in society as a "
             "woman'.",
    "GENDERREAL": "'Some people really are women and some really are men' becomes 'some "
                  "person is a woman and some person is a man'. 'made so by their biology, "
                  "their psychology or their place in society' becomes the three-way "
                  "disjunction of the views. Lost: the parallel disjunction for men (the "
                  "views are stated for women only; every other claim of the cluster is "
                  "about women). The three-way 'or' is written 'either A or it is true that "
                  "either B or C' (the grammar has binary 'either' only).",
    "SEXGENDER": "'Being a woman or a man is not just being an adult human female or male' is "
                 "read distributively: neither is just the matching sex. Sources (Byrne, "
                 "Stock) are not part of the claim.",
    "TRANSWOMEN": "The claim is the conclusion after 'so'. The premises go to ARGUMENTS with "
                  "the unstated bridge 'if being a woman consists in being an adult human "
                  "female, then every woman is female'; without it the step is open, because "
                  "'consists in' is opaque.",
    "CIRCULARITY": "'cannot be' becomes 'it is necessary that ... does not consist in'. "
                   "The reason (that "
                   "would use 'woman' to say what a woman is) is dropped: no quotation in the "
                   "grammar. The circularity is visible: the phrase 'the gender identity of a "
                   "woman' contains 'woman'.",
    "SOCIALSHARED": "'gender is a place in society' is the social view for women (_GQ). 'all "
                    "women share a single social position that makes them women' becomes "
                    "'some social position is such that every woman ... occupies that social "
                    "position, in virtue of which that woman is a woman'. 'single' is the "
                    "one position that the existential picks out for all women.",
    "COMMONALITY": "'Not all women share a single social position ...' is the exact negation "
                   "of SOCIALSHARED's consequent: 'no social position is such that ...'.",
}
