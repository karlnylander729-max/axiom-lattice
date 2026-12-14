"""Atlas English for the population cluster."""
from cnl.lexicon import N, A, PN, V2, Doc, add

N("outcome"); N("person", "people"); N("axiology", "axiologies")
N("adequacy condition")
A("wrong"); A("false"); A("right"); N("other adequacy condition")
PN("the worse-off child"); PN("the repugnant conclusion"); PN("the ranking of outcomes")
A("impersonal")
V2(("choose", "chose", "chosen")); V2("imply"); V2("violate")
add("be worse than", "V2", 'v2be "worse than"')
add("be worse for than", "V3",
    '{s = \\\\a => be ! a ++ "worse" ++ "for" ; inf = "be" ++ "worse" ++ "for" ; '
    'ger = "being" ++ "worse" ++ "for" ; mid = "than"}')
Doc("act consequentialism")

_PV = ("every outcome that is worse than some outcome is worse for some person than that "
       "outcome")

CLAIMS = {
    "PERSONAFFECT": _PV[0].upper() + _PV[1:] + ".",
    "NONIDENTITY": f"If {_PV}, then choosing the worse-off child is not wrong.",
    "WRONGCHOICE": "Choosing the worse-off child is wrong.",
    "AXIOLOGYTRADEOFF": "Every axiology is such that either that axiology implies the "
                        "repugnant conclusion or that axiology violates some other adequacy "
                        "condition.",
    "NOOTHER": "The right axiology violates no other adequacy condition.",
    "NOREPUGNANT": "The repugnant conclusion is false.",
    "IMPERSONAL": "If act consequentialism is true, then the ranking of outcomes is impersonal.",
}

HIDDEN = {
    "PERSONALRANKING": f"If {_PV}, then the ranking of outcomes is not impersonal.",
    "RIGHTNOFALSE": "If the repugnant conclusion is false, then no right axiology implies the "
                    "repugnant conclusion.",
}

NOTES = {
    "PERSONAFFECT": "'Worse outcomes must be worse for someone' becomes: every outcome worse "
                    "than some outcome is worse for some person than that outcome. 'must' is "
                    "the force of the principle, not a separate necessity.",
    "NONIDENTITY": "The reason ('the worse-off child is not worse off than if not conceived') "
                   "is dropped. It compares a person's actual state with a counterfactual "
                   "in which that person does not exist; Atlas English has no comparative "
                   "across worlds. 'on person-affecting views' becomes 'if PERSONAFFECT'. The "
                   "choice is the act type 'choosing the worse-off child'.",
    "WRONGCHOICE": "'Choosing the worse-off child' is an act type; 'the worse-off child' is "
                   "a name (the child who will be worse off).",
    "AXIOLOGYTRADEOFF": "'another adequacy condition' becomes 'some other adequacy condition' "
                        "('other' than avoiding the repugnant conclusion). 'implies the "
                        "repugnant conclusion' keeps the claim's words; the atom Rp reads it "
                        "as 'the repugnant conclusion is true'.",
    "NOOTHER": "'The right axiology' is a definite description: exactly one right axiology "
               "exists.",
    "RIGHTNOFALSE": "Hidden: the atom layer writes 'every axiology implies the repugnant "
                    "conclusion' and 'the repugnant conclusion is true' as one atom Rp. The "
                    "conflict AXIOLOGYTRADEOFF + NOOTHER + NOREPUGNANT needs a bridge: the "
                    "right axiology does not imply a false repugnant conclusion.",
    "IMPERSONAL": "'Act consequentialism ranks outcomes impersonally' becomes 'if act "
                  "consequentialism is true, then the ranking of outcomes is impersonal' "
                  "('impersonal' is an opaque predicate). The atom layer reads it as Ac → ¬Pv; "
                  "see PERSONALRANKING.",
    "PERSONALRANKING": "Hidden: the atom layer writes 'the ranking is impersonal' as ¬Pv. The "
                       "conflict ACTCONS + IMPERSONAL + PERSONAFFECT needs this bridge: if "
                       "every worse outcome is worse for some person, the ranking is not "
                       "impersonal. It is stated as a contrapositive because the direct form "
                       "cannot be compiled: 'not every outcome that is worse than some "
                       "outcome ... than that outcome' resolves 'that outcome' wrongly ('not "
                       "every' and 'no' do not make the indefinite in their relative clause "
                       "visible; only 'every' does).",
}
