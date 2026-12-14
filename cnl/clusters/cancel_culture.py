"""Atlas English for the cancel_culture cluster."""
from cnl.lexicon import N, PN, V1

N("person", "people"); N("job")
PN("the government")
PN("the fear of losing a job or friends")
V1("press", "an employer to fire someone or a publisher to drop them because of lawful views "
   "they have expressed outside their work")
V1("refuse", "to work with or buy from or listen to someone because of the political views "
   "that person expresses")
V1(("keep", "kept", "kept"), "many people from saying what they think about political "
   "questions")
V1(("forbid", "forbade", "forbidden"), "employers to fire workers for lawful political views "
   "that the workers express outside their work")
V1("depend", "on the lawful political views that its holder expresses outside work")

_CAK = ("it is permitted that some person presses an employer to fire someone or a publisher "
        "to drop them because of lawful views they have expressed outside their work")
_NOTCAK = ("it is forbidden that some person presses an employer to fire someone or a "
           "publisher to drop them because of lawful views they have expressed outside their "
           "work")
_CAL = ("every person is permitted to refuse to work with or buy from or listen to someone "
        "because of the political views that person expresses")
_CAM = ("the fear of losing a job or friends keeps many people from saying what they think "
        "about political questions")
_CAN = ("the government ought to forbid employers to fire workers for lawful political views "
        "that the workers express outside their work")
_NOTCAN = f"it is false that {_CAN}"
_CAO = ("every job ought not to depend on the lawful political views that its holder expresses "
        "outside work")
# Word for word as in the free_speech cluster (atoms Zb and Zc).
_ZB = "hate speech harms every person that hate speech targets"
_ZC = "every true view tends to win out in open debate over every false view"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PRESSFIRING": _s(_CAK),
    "HARMPRESS": f"If {_ZB}, then {_CAK}.",
    "ASSOCIATION": _s(_CAL),
    "ASSOCIATIONPRESS": f"If {_CAL}, then {_CAK}.",
    "SELFCENSOR": _s(_CAM),
    "CHILLBAR": f"If {_ZC} and {_CAM}, then {_NOTCAK}.",
    "JOBPROTECT": _s(_CAN),
    "ASSOCIATIONBAR": f"If {_CAL}, then {_NOTCAN}.",
    "LIVELIHOOD": f"{_s(_CAO)[:-1]} and {_NOTCAK}.",
    "LIVELIHOODLAW": f"If {_CAO}, then {_CAN}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. ASSOCIATIONBAR says "
             "'need not forbid', written 'it is false that the government ought to forbid'.",
    "PRESSFIRING": "'It is sometimes permissible to press ...' becomes 'it is permitted that "
                   "some person presses ...': 'sometimes' (in some cases) is read as the "
                   "existential inside the permission. 'never permissible' (CHILLBAR, "
                   "LIVELIHOOD) becomes 'it is forbidden that some person presses ...'. The "
                   "pressing is one opaque predicate (two objects with infinitives, pronouns "
                   "'them', 'they', 'their').",
    "HARMPRESS": "The antecedent is the HATEHARMS sentence of free_speech, word for word "
                 "(atom Zb); 'beyond offending them' is a gloss there. The example 'e.g. "
                 "lawful hate speech' is dropped (rule 2).",
    "ASSOCIATION": "'anyone' becomes 'every person'. 'refuse to work with, buy from or listen "
                   "to someone because of ...' is one opaque predicate (coordinated "
                   "prepositional verbs, pronoun). The label is dropped. ASSOCIATIONBAR "
                   "names only 'work with'; the atom layer reads it as the same claim (atom "
                   "Cal), and so does this file.",
    "ASSOCIATIONPRESS": "The reason 'to press is only to ask others to use the same freedom' "
                        "is dropped (rule 2).",
    "SELFCENSOR": "'The fear of losing one's job or one's friends' becomes the name 'the fear "
                  "of losing a job or friends' (no possessives). 'now' is dropped (present "
                  "tense). 'keeps many people from saying what they think' is opaque, so "
                  "'many' is not a real quantifier here.",
    "CHILLBAR": "The antecedent MARKETPLACE is the free_speech sentence, word for word (atom "
                "Zc). The reason 'doing so silences the debate in which true views win out' "
                "is dropped (rule 2).",
    "JOBPROTECT": "'the law ought to forbid' becomes 'the government ought to forbid', as in "
                  "free_speech ('the law' would be Russell 'exactly one law'). The ban on "
                  "firing is one opaque predicate.",
    "LIVELIHOOD": "The original says 'A, and so B'. The atom layer asserts both (Cao ∧ ¬Cak), "
                  "so the claim is the conjunction; the 'so' link (a reason) is not stated. "
                  "'No one's job ought to depend on the views they express' becomes 'every "
                  "job ought not to depend on the lawful political views that its holder "
                  "expresses outside work' (no possessive 'no one's'; the holder stays inside "
                  "the opaque predicate).",
    "LIVELIHOODLAW": "The antecedent is the first conjunct of LIVELIHOOD (atom Cao). 'such "
                     "views' is spelled out as the JOBPROTECT duty.",
}
