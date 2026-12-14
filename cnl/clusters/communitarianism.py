"""Atlas English for the communitarianism cluster."""
from cnl.lexicon import N, A, PN, V1, V2, Adv, add

N("person", "people"); N("attachment"); N("natural talent"); N("common asset")
N("member of society", "members of society")
N("justification of the principles of justice", "justifications of the principles of justice")
N("comprehensive view of the good life", "comprehensive views of the good life")
A("communal")
PN("the distribution of natural talents")
Adv("partly")
V1("share", "the benefits of natural talents")
V2("rely", "on"); V2(("make", "made", "made"), "up")
add("be able to stand back from and revise", "V2",
    'v2be "able to stand back from and revise"')

_RG = "some justification of the principles of justice relies on no comprehensive view of the good life"
_CA = "the distribution of natural talents is a common asset"
_FREE = ("every person is able to stand back from and revise every attachment that that person "
         "has")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PRIORITYRIGHT": _s(_RG),
    "UNENCUMBERED": f"{_s(_RG)[:-1]} only if {_FREE}.",
    "CONSTITUTIVE": "Every person is such that some attachment that that person has is such "
                    "that both that attachment partly makes up that person and that person is "
                    "not able to stand back from and revise that attachment.",
    "COMMONASSET": f"{_s(_CA)[:-1]} and every member of society is permitted to share the "
                   "benefits of natural talents.",
    "ASSETCOMMUNITY": f"{_s(_CA)[:-1]} only if every person that has some natural talent is "
                      "such that some communal attachment that that person has is such that "
                      "both that attachment partly makes up that person and that person is not "
                      "able to stand back from and revise that attachment.",
}

PACKS = ()

HIDDEN = {
    "TALENTEDPERSON": "Some person has some natural talent.",
}

NOTES = {
    "PACKS": "None. Wave 2: the gloss 'cannot stand back from and revise' is written 'that "
             "person is not able to stand back from and revise that attachment' (negated "
             "copular two-place verbs now work). Before, it was 'it is false that that person "
             "is able to ...' under the FALSITY pack, because the negation came out as 'does "
             "not be able to'. The pack is no longer needed.",
    "PRIORITYRIGHT": "'can be justified without relying on any comprehensive view' becomes "
                     "'some justification ... relies on no comprehensive view of the good "
                     "life' (possibility of justification read as existence of one). The "
                     "label 'the priority of the right over the good' is dropped.",
    "UNENCUMBERED": "'The right can come before the good' is read as the PRIORITYRIGHT "
                    "sentence (the atom Rg). 'the self comes before its ends' is read as its "
                    "colon gloss, which is what the atom layer negates (not Cm): every person "
                    "is able to stand back from and revise every attachment that that person "
                    "has. 'is able to stand back from and revise' is one two-place predicate: "
                    "'can' in Atlas English is possibility, not ability, and 'cannot' is not "
                    "available. The label 'the unencumbered self' is dropped.",
    "CONSTITUTIVE": "'a person' is generic, read as every person. 'Some of a person's "
                    "attachments' becomes 'some attachment that that person has'. The colon "
                    "gloss ('cannot stand back from them and revise them') is kept as a "
                    "second conjunct: it is not a reason but the content that conflicts with "
                    "UNENCUMBERED. The examples (family, community, nation) and the label are "
                    "dropped. 'who the person is' becomes 'that person'.",
    "COMMONASSET": "The non-restrictive clause 'whose benefits all members of society may "
                   "share' is kept as a second conjunct; 'the benefits of natural talents' "
                   "stays inside the predicate (no possessives). Other claims use only the "
                   "first conjunct ('is a common asset'), as the atom Ca does.",
    "ASSETCOMMUNITY": "'a community partly makes up the people who have them' becomes 'some "
                      "communal attachment ... partly makes up that person' (an attachment to "
                      "a community; 'communal' is an opaque adjective). The gloss ('they "
                      "cannot stand back from that attachment and revise it') is kept. The "
                      "atom layer writes the consequent as Cm (CONSTITUTIVE); here it is "
                      "about communal attachments of talented persons only, which still "
                      "contradicts UNENCUMBERED's consequent.",
    "TALENTEDPERSON": "Hidden: CONSTITUTIVE and ASSETCOMMUNITY are universal over persons; "
                      "they contradict UNENCUMBERED only if some (talented) person exists. "
                      "The atom layer assumes it.",
}
