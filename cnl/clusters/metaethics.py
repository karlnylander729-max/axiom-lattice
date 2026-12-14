"""Atlas English for the metaethics cluster."""
from cnl.lexicon import A, N, V1, V2, AP

A("moral"); N("judgment"); N("belief"); A("moral"); N("truth"); A("moral"); N("fact"); N("fact")
AP("independent of human attitudes")
V1("motivate")
V2(("know", "knew", "known"))

_B = "every moral judgment is a belief"
_T = "some moral fact is independent of human attitudes"
_E = "we know some moral truth"

CLAIMS = {
    "COGNIT": "Every moral judgment is a belief.",
    "INTERNAL": "It is necessary that every moral judgment motivates.",
    "BELIEFNOMOTIVE": f"If {_B}, then it is possible that some moral judgment does not "
                      "motivate.",
    "MORALKNOW": "We know some moral truth.",
    "KNOWREQ": f"It is necessary that if {_E}, then both {_B} and {_T}.",
    "MORALFACTS": "Some moral fact is independent of human attitudes.",
    "OPENQ": f"If {_T}, then some fact that is not natural exists.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): KNOWREQ says 'needs', read as necessity. Without "
             "T it says nothing about the actual world, and the conflicts through KNOWREQ "
             "do not hold.",
    "COGNIT": "'Moral judgments are beliefs' read as universal. The label '(cognitivism)' is "
              "dropped.",
    "INTERNAL": "'necessarily motivate' is de dicto necessity over every moral judgment. "
                "'motivate' is one-place (motivates its maker). The gloss 'no one can "
                "sincerely make one and feel no pull to act on it' is dropped: it restates "
                "the claim with 'sincerely make' and 'feel no pull', and the label '(strict "
                "internalism)' goes too.",
    "BELIEFNOMOTIVE": "'they do not necessarily motivate' is the modal dual of INTERNAL: "
                      "it is possible that some moral judgment does not motivate.",
    "MORALKNOW": "'some moral truths' becomes 'some moral truth': only existence matters.",
    "KNOWREQ": "'Moral knowledge needs X and Y' becomes: necessarily, if we know some moral "
               "truth, then X and Y. 'Moral knowledge' is narrowed to ours, which is what "
               "MORALKNOW asserts.",
    "MORALFACTS": "'hold independently of human attitudes' becomes the predicate 'is "
                  "independent of human attitudes'. The gloss 'some acts are wrong whatever "
                  "anyone believes or desires' is dropped: it needs free-choice 'whatever' "
                  "(a universal over attitudes inside a counterfactual), which the grammar "
                  "lacks.",
    "OPENQ": "'non-natural facts exist' becomes 'some fact that is not natural exists', so "
             "that NATONLY ('every thing that exists is natural') denies it directly.",
}
