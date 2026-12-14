"""Atlas English for the interlevel cluster."""
from cnl.lexicon import N, A, PN, V1, V2, V1modal

PN("supervenience"); PN("identity"); PN("realization"); PN("general grounding")
V1modal("alone can", "alone cannot", "state how higher-level facts depend on lower-level facts")
V1("add", "work to the particular relations")
N("higher-level property", "higher-level properties")
N("lower-level property", "lower-level properties")
N("functional role"); A("mental"); N("property", "properties")
A("physical"); N("property", "properties")
V2("realize")

_ST = "alone can state how higher-level facts depend on lower-level facts"
_MS = ("both is realized by some lower-level property and is realized by some lower-level "
       "property other than that lower-level property")

CLAIMS = {
    "ONERELATION": f"Either supervenience {_ST} or identity is such that either identity "
                   f"{_ST} or realization is such that either realization {_ST} or general "
                   f"grounding {_ST}.",
    "SUPERVENIENCEWEAK": "Supervenience alone cannot state how higher-level facts depend on "
                         "lower-level facts.",
    "IDENTITYREDUCES": f"If identity {_ST}, then it is not the case that some higher-level "
                       f"property {_MS}.",
    "MULTIPLEREALIZATION": f"Some higher-level property {_MS}.",
    "REALIZATIONROLES": f"If realization {_ST}, then every higher-level property is a "
                        "functional role.",
    "NONFUNCTIONAL": "Some higher-level property is not a functional role.",
    "GROUNDINGIDLE": "General grounding does not add work to the particular relations.",
    "IDENTITYMIND": f"If identity {_ST}, then every mental property is a physical property.",
}

HIDDEN = {
    "GROUNDINGWORKS": f"If general grounding {_ST}, then general grounding adds work to the "
                      "particular relations.",
}

NOTES = {
    "ONERELATION": "'Some single relation, among supervenience, identity, realization and "
                   "grounding' becomes the four-way disjunction the atom layer writes. "
                   "The grammar has only two-way 'either A or B', so the second "
                   "disjunct nests through 'identity is such that either ...' (and so on); "
                   "'X is such that A' is equivalent to A when A has no free variable. "
                   "'alone can state' is one opaque modal predicate. 'grounding' is general "
                   "grounding (the atom Vn).",
    "SUPERVENIENCEWEAK": "The reasons (not asymmetric; does not explain; every necessary fact "
                         "supervenes on every other fact) are dropped: asymmetry and "
                         "explanation of a relation between facts are beyond the grammar.",
    "IDENTITYREDUCES": "Wave 2: 'realized by different lower-level properties' is spelled "
                       "out: 'both is realized by some lower-level property and is realized "
                       "by some lower-level property other than that lower-level property'. "
                       "Before, it was the opaque adjective 'multiply realized'. The "
                       "consequent is 'it is not the case that' + the MULTIPLEREALIZATION "
                       "sentence ('no higher-level property both ...' does not compile: the "
                       "first object is not visible to 'other than that ...' under 'no'). The "
                       "middle step 'higher-level properties are lower-level properties' is "
                       "dropped (ARGUMENTS would need a premise linking identity to "
                       "realization by one property only, which no claim states).",
    "MULTIPLEREALIZATION": "Wave 2: two realizers, distinct by 'other than' (see "
                           "IDENTITYREDUCES). The example 'e.g. pain' and 'in different "
                           "systems' are dropped.",
    "REALIZATIONROLES": "The reason 'since only roles are realized' is dropped: it needs 'every "
                        "higher-level property is realized', which the claim does not state.",
    "NONFUNCTIONAL": "The example 'e.g. moral properties' is dropped.",
    "GROUNDINGIDLE": "'does no work that identity, realization, part and whole and the other "
                     "particular relations do not already do' becomes 'does not add work to "
                     "the particular relations' (opaque; the list of relations is lost).",
    "GROUNDINGWORKS": "Hidden: the atom layer writes GROUNDINGIDLE as ¬Vn ('general grounding "
                      "is not needed to state the dependence'). The step from 'does no extra "
                      "work' to 'cannot alone state the dependence' is unstated: if grounding "
                      "alone states it, then it does work the particular relations do not.",
    "IDENTITYMIND": "'mental properties are physical properties' read as universal. Against "
                    "the mind cluster's NOIDENTITY ('no mental property is a physical "
                    "property') it conflicts only if some mental property exists.",
}
