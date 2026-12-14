"""Atlas English for the time_fatalism cluster."""
from cnl.lexicon import N, A, AP, PN, V2, V1have, Adv, add

# "act" is already a verb (V1 "act"); the noun gets its own slug, same surface.
add("act noun", "N", 'noun (mkN "act")')
N("future contingent"); N("statement"); N("truth"); N("belief"); N("agent")
A("future"); A("true"); A("false"); A("fixed")
AP("wholly about the past"); AP("as real as the present")
PN("the future")
V1have("a choice about the future")
V2(("know", "knew", "known")); V2("perform")
add("be about", "V2", 'v2be "about"')
Adv("infallibly")

_BI = ("every future contingent is such that either that future contingent is true or that "
       "future contingent is false")
_HT = ("it has always been the case that every truth that is about some future act is "
       "wholly about the past")
_KP = "no available act leads to some world that has a different past"
_FX = "every future act is fixed"
_FK = "God infallibly knows every future act"
_OT = ("every act that we perform is such that it was the case that God has some belief "
       "that is about that act")
_HB = "it has always been the case that every belief that God has is wholly about the past"
_ET = "the future is as real as the present"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "BIVALENCE": _s(_BI),
    "TRUTHFIX": f"If {_BI} and {_HT} and {_KP}, then {_FX}.",
    "PASTTRUTH": _s(_HT),
    "ETERNAL": _s(_ET),
    "ETERNALBIV": f"If {_ET}, then every statement that is about the future is such that "
                  "either that statement is true or that statement is false.",
    "OMNISCIENT": f"If God exists and {_BI}, then {_FK}.",
    "FOREFIX": f"If {_FK} and {_HB} and {_KP}, then {_FX}.",
    "INTIME": f"If God exists, then {_OT}.",
    "PASTBELIEF": f"If {_OT}, then {_HB}.",
    "FIXNOLEEWAY": "If no agent has a choice about the future, then no agent could have done "
                   "otherwise.",
}

HIDDEN = {
    "WEAREAGENTS": "We are agents.",
    "FIXEDNOCHOICE": f"If {_FX}, then no agent has a choice about the future.",
    "CONTINGENTSABOUTFUTURE": "Every future contingent is such that both that future "
                              "contingent is a statement and that future contingent is about "
                              "the future.",
}

NOTES = {
    "BIVALENCE": "'already true or false' becomes 'either true or false' evaluated now; "
                 "'already' adds nothing beyond present evaluation. No TRUTH or FALSITY pack, "
                 "so this is not true by form.",
    "TRUTHFIX": "The schematic 'it was already true that I will do A ... A is fixed' becomes "
                "the general form: its three conditions are the sentences of BIVALENCE, "
                "PASTTRUTH and KEEPPAST (as the atom formula Bi ∧ Ht ∧ Kp has it), and 'A is "
                "fixed' becomes 'every future act is fixed'. The per-act link (the truth that "
                "I will do A fixes A) is lost: it needs a that-clause about a future act "
                "inside a past tense ('it was true that I will do A'). The label '(sea "
                "battle)' is dropped.",
    "PASTTRUTH": "'Past truths' becomes 'it has always been the case that every truth ...': "
                 "at each past time, the truths then about future acts are wholly about the "
                 "past. 'wholly about the past' is one opaque predicate.",
    "ETERNAL": "'as real as' (equative comparison) is an opaque predicate, shared with the "
               "persistence and mctaggart clusters. The label '(block universe)' is dropped.",
    "ETERNALBIV": "'In a block universe' becomes the ETERNAL sentence as antecedent. The text "
                  "says 'statements about the future', not 'future contingents': see "
                  "CONTINGENTSABOUTFUTURE.",
    "CONTINGENTSABOUTFUTURE": "Hidden: ETERNALBIV speaks of statements about the future, "
                              "TRUTHFIX and OMNISCIENT of future contingents. The atom layer "
                              "uses one atom Bi for both. The bridge is true by the meaning of "
                              "'future contingent', but it is a premise, not a theorem.",
    "OMNISCIENT": "'knows every future act infallibly' becomes 'infallibly knows every future "
                  "act' (adverbs come before the verb). The manner disjunction 'from outside "
                  "time or before the act' is dropped: the grammar has no disjunction of "
                  "adverbials, and the atom Fk ignores it.",
    "FOREFIX": "The claim is general ('infallible foreknowledge that is wholly about the "
               "past'); written for God, the only foreknower in the cluster. 'wholly about "
               "the past' attaches to God's past beliefs, as the atom Hb (PASTBELIEF) has it. "
               "'fixes the future' becomes 'every future act is fixed'. Pike's source.",
    "INTIME": "The claim is the part after the colon ('God holds beliefs about our acts "
              "before we do them'); 'God's knowledge is in time' is its label. 'before we do "
              "them' becomes: for every act we perform, it was the case that God has some "
              "belief about that act. Only acts we perform now are covered (the grammar has "
              "no quantifier over times).",
    "PASTBELIEF": "'God's past beliefs' becomes 'it has always been the case that every belief "
                  "that God has ...'.",
    "FIXNOLEEWAY": "'no one' becomes 'no agent'; 'could do otherwise' is the LEEWAY predicate "
                   "'could have done otherwise' (freewill), one opaque modal phrase.",
    "WEAREAGENTS": "Hidden: FIXNOLEEWAY is about every agent, LEEWAY about us (same premise as "
                   "in freewill).",
    "FIXEDNOCHOICE": "Hidden: TRUTHFIX and FOREFIX conclude that acts are fixed; FIXNOLEEWAY "
                     "starts from 'no one has a choice about the future'. The atom layer "
                     "writes both Fx. The step from 'fixed' to 'no choice' is the definition "
                     "the Lean file uses (fixed_no_leeway, 'by definition'); here it is a "
                     "visible premise.",
}
