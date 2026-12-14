"""Atlas English for the free_speech cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, V3

N("adult"); N("view"); N("post"); N("person", "people")
A("lawful"); A("true"); A("false"); A("merely unpopular")
AP("the main place of public debate")
PN("the government"); PN("hate speech"); PN("the major social media platforms", plural=True)
V2("ban"); V2("harm"); V2("target"); V2("express"); V2("silence")
V2("limit", "the liberty of")
V1("prevent", "harm to other people")
V2("tend", "to win out in open debate over")
V3("remove", "for")

_ZH = ("it is obligatory that every adult is such that either the government limits the "
       "liberty of that adult in order to prevent harm to other people or the government does "
       "not limit the liberty of that adult")
_NOHARM = "hate speech harms no person that hate speech targets"
_ZC = "every true view tends to win out in open debate over every false view"
_ZG = ("were it the case that the government bans hate speech, it would be the case "
       "that it will be the case that the government silences some merely unpopular view")
_ZF = "the major social media platforms are the main place of public debate"
_REMOVE = "remove some lawful post for some view that that post expresses"
_NOBAN = "the government is forbidden to ban hate speech"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "BANHATE": "The government is permitted to ban hate speech.",
    "HATEHARMS": "Hate speech harms every person that hate speech targets.",
    "OFFENCEONLY": _s(_NOHARM),
    "HARMPRINCIPLE": _s(_ZH),
    "HARMONLY": f"If both {_ZH} and {_NOHARM}, then {_NOBAN}.",
    "MARKETPLACE": _s(_ZC),
    "MOREHATE": f"If {_ZC}, then {_NOBAN}.",
    "MISUSE": _s(_ZG),
    "MISUSEBAN": f"If {_ZG}, then {_NOBAN}.",
    "PLATFORMRULES": f"The major social media platforms are permitted to {_REMOVE}.",
    "PUBLICSQUARE": _s(_ZF),
    "SQUARERULE": f"If {_ZF}, then the major social media platforms are forbidden to {_REMOVE}.",
}

HIDDEN = {
    "SOMETARGET": "Hate speech targets some person.",
}

NOTES = {
    "LAW": "'the law may (not) ban X' becomes 'the government is permitted (forbidden) to ban "
           "X'. 'the law' cannot be a name: 'law' is a noun, so 'the law' would be Russellian "
           "'exactly one law'. The legal and the moral 'may' are not told apart.",
    "HATEHARMS": "Hate speech is a name (a kind of speech). 'the people it targets' becomes "
                 "'every person that hate speech targets'. The gloss 'it does more than offend "
                 "them' is dropped: it adds a contrast, not content.",
    "OFFENCEONLY": "'at most it offends them' is dropped (a gloss). See SOMETARGET.",
    "SOMETARGET": "Hidden: HATEHARMS and OFFENCEONLY are universal over the people hate speech "
                  "targets. They contradict each other only if hate speech targets someone. "
                  "The atom layer writes them as Zb and ¬Zb, so it assumes a target exists.",
    "HARMPRINCIPLE": "Wave 2: 'may limit the liberty of adults only to prevent harm to "
                     "others' becomes 'it is obligatory that every adult is such that either "
                     "the government limits that adult's liberty in order to prevent harm to "
                     "other people or it does not limit it': in every ideal world, every "
                     "limit on an adult's liberty has the purpose of preventing harm. Before, "
                     "the purpose was replaced by a condition on the adult ('that adult "
                     "threatens harm to other people'). The 'in order to' disjunct comes "
                     "first; in the other order 'in order to' could attach to the whole "
                     "'is such that' phrase (2 parses). No 'if' is used, so the sentence can "
                     "sit inside the 'if' of HARMONLY. Still lost: 'others' is not linked to "
                     "the adult ('harm to other people' is one opaque phrase). The label is "
                     "dropped. The sentence is shared, word for word, with assisted_dying, "
                     "compulsory_voting and drug_laws.",
    "MARKETPLACE": "'tend in time to win out over false ones' keeps 'tend' in the verb; 'in "
                   "time' is dropped. 'every true view ... every false view' replaces the bare "
                   "plurals, because a bare-plural generic in two claims gives two unlinked "
                   "atoms (MOREHATE repeats it). The label is dropped.",
    "MOREHATE": "The reason 'the answer to it is more speech' is dropped.",
    "MISUSE": "'A law against hate speech would in time be used to silence ...' becomes a "
              "counterfactual on the government banning hate speech, with a future in the "
              "consequent. The silencing agent is the government. 'views that are only "
              "unpopular' becomes the opaque adjective 'merely unpopular'.",
    "PLATFORMRULES": "'a few large social media platforms' / 'large social media platforms' "
                     "become one plural name, 'the major social media platforms' (a name with "
                     "'the large' would parse two ways). 'remove lawful posts for the views they "
                     "express' becomes 'remove some lawful post for some view that that post "
                     "expresses' (three-place 'remove ... for'). Inside 'permitted' the "
                     "existential gives 'may remove some'; inside 'forbidden' it gives 'may "
                     "remove none', which is the intended contrast.",
    "PUBLICSQUARE": "'now' is dropped (present tense).",
}
