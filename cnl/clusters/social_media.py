"""Atlas English for the social_media cluster."""
from cnl.lexicon import N, AP, PN, V1, V1have

N("parent")
N("age limit for social media accounts", "age limits for social media accounts")
N("child of thirteen to fifteen", "children of thirteen to fifteen")
PN("the government")
PN("heavy use of social media")
AP("one of the main causes of the rise in anxiety and depression among teenagers since "
   "about 2012")
AP("enforceable only by making every user including adults prove their age")
V1(("forbid", "forbade", "forbidden"), "social media platforms to let children under sixteen "
   "have accounts")
V1("protect", "children from serious harm to their health including their mental health even "
   "when their parents allow what harms them")
V1("keep", "their own children off social media or limit their use of it by settings on "
   "their phones and by family rules without leaving those children cut off from their "
   "friends")
V1have("a right to take part in life online")

# The parents' right, word for word as in the school_choice cluster (atom Vj).
_VJ = ("every parent has a right to choose how their own children are brought up and taught "
       "including in their own beliefs and values within limits that protect those children "
       "from serious harm")
_YK = ("the government ought to forbid social media platforms to let children under sixteen "
       "have accounts")
_NOTYK = f"it is false that {_YK}"
_ZD = ("heavy use of social media is one of the main causes of the rise in anxiety and "
       "depression among teenagers since about 2012")
_CAA = ("the government ought to protect children from serious harm to their health including "
        "their mental health even when their parents allow what harms them")
_CAB = ("every parent can keep their own children off social media or limit their use of it "
        "by settings on their phones and by family rules without leaving those children cut "
        "off from their friends")
_CAC = ("every age limit for social media accounts is enforceable only by making every user "
        "including adults prove their age")
_CAD = "every child of thirteen to fifteen has a right to take part in life online"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "ACCOUNTAGE": _s(_YK),
    "MEDIAHARM": _s(_ZD),
    "CHILDPROTECT": _s(_CAA),
    "PROTECTLIMIT": f"If {_ZD} and {_CAA}, then {_YK}.",
    "PARENTSCAN": _s(_CAB),
    "PARENTSBAR": f"If {_VJ} and {_CAB}, then {_NOTYK}.",
    "AGECHECKS": _s(_CAC),
    "AGECHECKBAR": f"If {_CAC}, then {_NOTYK}.",
    "CHILDVOICE": _s(_CAD),
    "VOICEBAR": f"If {_CAD}, then {_NOTYK}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. Every 'need not "
             "forbid' is written 'it is false that the government ought to forbid'.",
    "ACCOUNTAGE": "'forbid social media platforms to let children under sixteen have "
                  "accounts' is one opaque predicate: a nested permission ('let') of a third "
                  "party is beyond the deontic operators.",
    "MEDIAHARM": "'one of the main causes of the rise ...' is one opaque predicate "
                 "(partitive of a superlative; a date). PROTECTLIMIT repeats the whole "
                 "sentence; its original drops 'since about 2012', and the atom layer reads "
                 "both as atom Zd.",
    "CHILDPROTECT": "'has a duty to protect' becomes 'ought to protect', as in healthcare. "
                    "The rest ('their health', 'even when their parents allow what harms "
                    "them') stays inside one opaque predicate (possessives, free relative). "
                    "PROTECTLIMIT repeats the whole sentence.",
    "PARENTSCAN": "'Parents who choose to can keep ...' becomes 'every parent can keep ...'. "
                  "'who choose to' is read as the success condition that 'can' (ability) "
                  "already carries; if that reading is too weak, the claim needs a "
                  "conditional ability the grammar lacks. 'keep ... or limit ...' is one "
                  "opaque predicate (no verb phrase coordination).",
    "PARENTSBAR": "The antecedent is PARENTSRIGHT of school_choice, word for word (atom Vj), "
                  "and the PARENTSCAN sentence. The reason 'the choice is the parents'' is "
                  "dropped (rule 2).",
    "AGECHECKS": "'An age limit ... can be enforced only by ...' becomes 'every age limit "
                 "for social media accounts is enforceable only by ...' (opaque 'only by' "
                 "means). The examples 'e.g. by an identity document or a scan of their "
                 "face' are dropped (rule 2).",
    "CHILDVOICE": "'Children of thirteen to fifteen' becomes 'every child of thirteen to "
                  "fifteen' (one noun; ages are not analysed). The gloss 'to speak, to learn "
                  "and to meet others there' is dropped (rule 2).",
    "VOICEBAR": "The reason 'such a ban would take away a right they have' is dropped "
                "(rule 2).",
}
