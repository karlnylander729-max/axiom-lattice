"""Atlas English for the race cluster."""
from cnl.lexicon import N, A, AP, V1, V2

N("race"); N("racial essence"); A("social"); N("group"); N("practice")
N("genetic clustering method")
A("real")
AP("biologically real")
V1("sort", "people by observed or imagined ancestry")
V1("sort", "humans by continent of ancestry into a few populations that match common "
            "racial divisions")
V2(("make", "made", "made"))

_RB = "races are biologically real"
_RE = "some racial essence exists"
_GC = ("genetic clustering methods sort humans by continent of ancestry into a few populations "
       "that match common racial divisions")
_PR = "some practice that sorts people by observed or imagined ancestry"

CLAIMS = {
    "BIOESSENCE": f"Races are biologically real only if {_RE}.",
    "SOCIALESSENCE": f"If some social group is a race, then {_RE}.",
    "NOESSENCE": "No racial essence exists.",
    "CLUSTERS": _GC[0].upper() + _GC[1:] + ".",
    "CLUSTERRACE": f"If {_GC}, then {_RB}.",
    "RACIALIZED": f"{_PR[0].upper() + _PR[1:]} makes some real social group and every social "
                  f"group that {_PR} makes is a race.",
}

NOTES = {
    "BIOESSENCE": "'races are biologically real' is a bare-plural generic (a kind-level claim), "
                  "kept as one generic atom. The reason 'the ordinary concept of race needs "
                  "them' is dropped: it is the reason, not the asserted conditional.",
    "SOCIALESSENCE": "'Social groups count as races' becomes 'some social group is a race' in "
                     "the antecedent (equivalent to 'every social group that is a race is such "
                     "that ...'). The reason 'since that is what race means' is dropped: the "
                     "grammar has no quotation.",
    "CLUSTERS": "One opaque predicate for the whole sorting phrase: the grammar has no "
                "'into'-result complement and no numeral 'a few' on a relative noun. The "
                "'which match' gloss is kept inside the phrase.",
    "RACIALIZED": "The label 'social view' is dropped. 'these groups' becomes 'every social "
                  "group that some practice ... makes'. 'real social group' is compositional "
                  "(real and a social group), so it reaches SOCIALESSENCE's 'some social group'.",
}
