"""Atlas English for the race_categories cluster."""
from cnl.lexicon import N, A, V1, V2, add

N("category", "categories"); N("statement"); N("racial essence")
A("racial"); A("false")
V2("rest", "on"); V2("use"); V2("keep", "the present meaning of")
add("be freed of", "V2", 'v2be "freed of"')
V1("fight", "racial injustice")
V1("need", "categories for the groups into which people are sorted by race")

_RE = "the statement that some racial essence exists"
_TK = ("fighting racial injustice needs categories for the groups into which people are "
       "sorted by race")

CLAIMS = {
    "CARRIESESSENCE": f"Every racial category rests on {_RE}.",
    "FALSEBELIEF": "Every category that rests on some false statement is such that we ought "
                   "not to keep the present meaning of that category.",
    "CONSERVE": "Every racial category is such that both we ought to use that category and "
                "we ought to keep the present meaning of that category.",
    "NOREVISION": f"No racial category can be freed of {_RE}.",
    "DROPFALSE": "Every category that rests on some false statement is such that if that "
                 "category cannot be freed of that statement, then we ought not to use that "
                 "category.",
    "TRACKINJUSTICE": _TK[0].upper() + _TK[1:] + ".",
    "TRACKKEEP": f"If {_TK}, then every racial category is such that we ought to use that "
                 "category.",
}

HIDDEN = {
    "SOMERACIALCATEGORY": "Some racial category exists.",
}

PACKS = ("D", "FALSITY", "COMPREHENSION")

NOTES = {
    "PACKS": "D: 'we ought to use' and 'we ought not to use' must clash (CONSERVE or TRACKKEEP "
             "against DROPFALSE; CONSERVE against FALSEBELIEF). FALSITY: the statement that "
             "some racial essence exists is false when no racial essence exists (NOESSENCE). "
             "COMPREHENSION: that content term is a statement, so it is 'some false statement'.",
    "SOMERACIALCATEGORY": "Hidden: CONSERVE and TRACKKEEP speak of every racial category; "
                          "FALSEBELIEF and DROPFALSE give the opposite duty for every such "
                          "category. The clash needs at least one racial category. The atom "
                          "layer takes this for granted.",
    "CARRIESESSENCE": "'rest on the belief that' becomes 'rests on the statement that': the "
                      "category rests on the content of the belief, and its truth or falsity "
                      "is what FALSEBELIEF and DROPFALSE use. 'as now used' is dropped: "
                      "'racial category' means the present categories here.",
    "FALSEBELIEF": "'ought not to be kept with their present meaning' becomes 'we ought not to "
                   "keep the present meaning of that category' (active, agent 'we'). The "
                   "atom formula Ep ∧ ¬Re → ¬Mr is the instance of this universal for racial "
                   "categories.",
    "CONSERVE": "'keep their present meaning' and 'use racial categories' are two duties. The "
                "use duty is the same predicate as TRACKKEEP's 'use in some form': 'in some "
                "form' only says that the meaning may change, which plain 'use' allows.",
    "NOREVISION": "'Racial categories cannot be freed of' becomes 'no racial category can be "
                  "freed of'. "
                  "The reason 'that belief is part of what they mean' is dropped.",
    "DROPFALSE": "'a false belief that cannot be removed' becomes 'some false statement' plus "
                 "the condition that the category cannot be freed of that statement. Wave 2: "
                 "the conditional uses 'cannot' directly; before, 'if not A, then B' was "
                 "written 'either A or B' (no negated 'can'). Same truth conditions. "
                 "'stop using' becomes 'ought not to use'.",
    "TRACKINJUSTICE": "One opaque predicate after 'needs': the grammar has no 'into which' "
                      "relative clause.",
}
