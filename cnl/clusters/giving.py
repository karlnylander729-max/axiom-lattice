"""Atlas English for the giving cluster."""
from cnl.lexicon import N, A, PN, V1, V2, V3, Adv, add

N("person", "people"); N("child", "children"); N("pond"); N("money"); N("donation")
N("aid charity", "aid charities"); N("life", "lives"); N("donor")
add("cause noun", "N", 'noun (mkN "cause")')
A("shallow"); A("well-off"); A("distant"); A("most effective"); A("morally good")
PN("distance"); PN("global poverty")
V1(("make", "made", "made"), "a moral difference")
V1(("do", "did", "done"), "the most good")
V2("save"); V2("drown", "in"); V2("go", "to"); V2("share", "in causing"); V2("donate", "to")
V2("care", "about"); V2(("give", "gave", "given"), "away")
V3(("give", "gave", "given"), "to save")
Adv("cheaply")
add("be in front of", "V2", 'v2be ("in" ++ "front" ++ "of")')


def _s(text):
    return text[0].upper() + text[1:] + "."


_QK = ("every person ought to save every child that drowns in some shallow pond that is in "
       "front of that person")
_YW = "every donation that goes to some most effective aid charity cheaply saves some life"
_YN = "distance does not make a moral difference"
_YG = "every well-off person ought to give some money to save some distant poor person"
_YH = "every well-off person shares in causing global poverty"

CLAIMS = {
    "POND": _s(_QK),
    "AIDWORKS": _s(_YW),
    "IMPARTIAL": _s(_YN),
    "NODISTANCE": f"If {_QK} and {_YW} and {_YN}, then {_YG}.",
    "CHARITY": "Giving some money to save some distant poor person is morally good and no "
               "well-off person ought to give some money to save some distant poor person.",
    "ITERATE": f"If {_YG}, then every well-off person ought to give away most things.",
    "HARMPOOR": _s(_YH),
    "RECTIFY": f"If {_YH}, then {_YG}.",
    "EFFECTIVE": f"If {_YG}, then every well-off person ought to donate to no cause that does "
                 "not do the most good.",
    "PERSONALCAUSE": "Every donor is permitted to donate to some cause that is such that both "
                     "that donor cares about that cause and that cause does not do the most "
                     "good.",
}

HIDDEN = {
    "WELLOFFEXISTS": "Some well-off person exists.",
    "WEAREWELLOFF": "Every well-off person is such that if that person ought to give away "
                    "most things, then it is obligatory that we give away most things.",
    "WELLOFFDONOR": "Some well-off person is a donor.",
}

NOTES = {
    "POND": "'One ought to save a child drowning in a shallow pond in front of one' becomes: "
            "every person ought to save every child that drowns in some shallow pond that is "
            "in front of that person. The concession 'even if it ruins one's expensive "
            "clothes' is lost: the ought is unconditional, so it holds at that cost too, but "
            "Atlas English has no 'even if' and no possessives, and the cost is what makes "
            "the case matter.",
    "AIDWORKS": "'Donations ... save lives at a low cost' is read as universal (every "
                "donation), not as a bare-plural generic: a generic used in both AIDWORKS and "
                "NODISTANCE would compile to two unlinked atoms. 'at a low cost' becomes the "
                "adverb 'cheaply'. 'the most effective' is the adjective 'most effective'.",
    "IMPARTIAL": "Claim = 'distance does not make a moral difference' (one opaque predicate "
                 "of the name 'distance'). The gloss 'the life of a stranger far away counts "
                 "as much as the life of a stranger nearby' is dropped: Atlas English has no "
                 "comparison of degrees between two things ('as much as').",
    "NODISTANCE": "The three antecedents are POND, AIDWORKS and IMPARTIAL, word for word. 'a "
                  "duty to give some of their money to save distant poor people' becomes "
                  "'ought to give some money to save some distant poor person': 'their' is "
                  "dropped (no possessives); 'give X to save Y' is one three-place predicate "
                  "(no purpose clauses). 'well-off people have a duty' is read as universal.",
    "CHARITY": "'it is charity, not a duty' becomes 'no well-off person ought to give ...' "
               "(the subject of the duty is NODISTANCE's). 'good' becomes 'morally good': "
               "the noun 'good' already owns the slug 'good'. 'to help' is read as "
               "NODISTANCE's 'to save', since the atom layer reads both as one atom Yg.",
    "ITERATE": "'keep giving until giving more would cost them as much as it helps others' "
               "is dropped (a degree comparison and 'until'); the claim keeps its gloss 'most "
               "of what they have' as 'give away most things', the phrase of ethics' DEMAND "
               "and NODEMAND (atom Dm). See WEAREWELLOFF.",
    "WEAREWELLOFF": "Hidden: ITERATE speaks of every well-off person; NODEMAND (ethics) says "
                    "'it is permitted that we do not give away most things'. The atom layer "
                    "reads both as one atom Dm. The bridge is stated per person, so that with "
                    "NODEMAND it does not by itself entail that some well-off person exists "
                    "(a plain 'if every well-off person ought ...' bridge gave two spurious "
                    "NEW conflicts).",
    "HARMPOOR": "'Well-off people share in causing global poverty' is read as universal "
                "(every well-off person): the collective reading is lost. The means 'through "
                "trade rules and other institutions that harm the poor' is dropped.",
    "RECTIFY": "The consequent is NODISTANCE's, word for word (atom Yg), though the original "
               "says 'give to the poor'. The gloss 'as a matter of justice, not charity' is "
               "dropped: Atlas English has no kinds of duty.",
    "EFFECTIVE": "'give where their money does the most good' becomes 'donate to no cause "
                 "that does not do the most good'. 'do the most good' is one opaque predicate "
                 "of a cause (the superlative is not analysed).",
    "PERSONALCAUSE": "'People who give' becomes 'every donor'. The examples 'a local hospital "
                     "or the arts' are dropped. 'even when their money would do more good "
                     "elsewhere' becomes 'that cause does not do the most good' (the "
                     "counterfactual comparison is lost). See WELLOFFDONOR.",
    "WELLOFFEXISTS": "Hidden: CHARITY ('no well-off person ought ...') conflicts with the "
                     "duty claim only if some well-off person exists.",
    "WELLOFFDONOR": "Hidden: EFFECTIVE is about well-off people, PERSONALCAUSE about donors. "
                    "They conflict only if some well-off person is a donor.",
}
