"""Atlas English for the nationalism cluster."""
from cnl.lexicon import N, A, AP, V1, V1have, V2, Adv, add

N("country", "countries"); N("nation"); N("great danger"); N("person", "people")
N("attachment")
A("overcome")
AP("bound by laws made by a supranational body")
AP("willing to pay taxes to help those in need and to trust one another mainly when they share "
   "a national identity")
V1(("keep", "kept", "kept"), "the final say over its own laws")
add("have a right to govern", "V2", 'v2 haveV ("a" ++ "right" ++ "to" ++ "govern")')
V1have("equal moral worth")
V1(("give", "gave", "given"), "more weight to the interests of its own citizens than to the "
   "interests of foreigners")
Adv("partly")
V2(("make", "made", "made"), "up")
add("be able to stand back from and revise", "V2",
    'v2be "able to stand back from and revise"')

_ZM = ("every country is such that both that country ought to keep the final say over its own "
       "laws and that country ought not to be bound by laws made by a supranational body")
_NOTZM = ("not every country is such that both that country ought to keep the final say over "
          "its own laws and that country ought not to be bound by laws made by a supranational "
          "body")
_EAA = "every nation is such that that nation has a right to govern that nation"
_ZQ = ("most people are willing to pay taxes to help those in need and to trust one another "
       "mainly when they share a national identity")
_ZU = ("some great danger is such that it is necessary that if that great danger is overcome, "
       "then every country is bound by laws made by a supranational body")
_CM = ("every person is such that some attachment that that person has is such that both that "
       "attachment partly makes up that person and it is false that that person is able to "
       "stand back from and revise that attachment")
_JE = ("every country ought to give more weight to the interests of its own citizens than to "
       "the interests of foreigners")
_NOTJE = ("not every country ought to give more weight to the interests of its own citizens "
          "than to the interests of foreigners")
_ZY = "every person has equal moral worth"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SOVEREIGNTY": _s(_ZM),
    "SELFGOVERNMENT": _s(_EAA),
    "SELFRULE": f"If {_EAA}, then {_ZM}.",
    "SOLIDARITY": _s(_ZQ),
    "SOLIDARITYRULE": f"If {_ZQ}, then {_ZM}.",
    "GLOBALDANGERS": _s(_ZU),
    "GLOBALRULE": f"If {_ZU}, then {_NOTZM}.",
    "ATTACHMENTDUTY": f"If {_CM}, then {_JE}.",
    "EQUALWORTH": _s(_ZY),
    "EQUALWORTHBAR": f"If {_ZY}, then {_NOTJE}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: the CONSTITUTIVE antecedent (communitarianism) uses 'it is false that'.",
    "SOVEREIGNTY": "'Each country' is every country. The two obligations (keep the final say; "
                   "not be bound by supranational laws) are kept as two conjuncts. The label "
                   "'national sovereignty' is dropped. 'its own laws' and 'a supranational "
                   "body' stay inside opaque phrases.",
    "SELFGOVERNMENT": "'A people' has no noun of its own: 'people' is the plural of 'person'. "
                      "'nation' stands in for it (a loss: a people need not be a nation). "
                      "'govern itself' is written as in immigration SELFDETERMINATION, so the "
                      "two clusters share the predicate.",
    "SELFRULE": "The reason 'a people bound by laws made by a supranational body does not "
                "govern itself' is dropped (rule 2).",
    "SOLIDARITY": "Generic 'People are willing ...' read as 'most people'; a bare plural in "
                  "SOLIDARITY and SOLIDARITYRULE would give two unlinked atoms. 'mainly when "
                  "they share a national identity' and 'one another' are inside one opaque "
                  "adjective phrase, so the plural, reciprocal reading is lost.",
    "SOLIDARITYRULE": "The reason 'help for those in need rests on the nation' is dropped "
                      "(rule 2).",
    "GLOBALDANGERS": "The examples (climate change, pandemics, nuclear war) are dropped. 'can "
                     "be overcome only if' is read as a necessary condition: 'it is necessary "
                     "that if that great danger is overcome, then every country is bound ...'. "
                     "'countries' read as every country.",
    "GLOBALRULE": "'it is not the case that each country ought to ...' is the exact denial: "
                  "'not every country is such that ...'.",
    "ATTACHMENTDUTY": "Antecedent is the communitarianism CONSTITUTIVE sentence; 'e.g. to "
                      "family, community or nation' is dropped. Consequent is the "
                      "immigration CITIZENSFIRST sentence ('a country' as every country).",
    "EQUALWORTH": "'whatever country they belong to' is dropped: it only says the "
                  "quantifier ranges over all persons, which 'every person' already does. The "
                  "label 'moral cosmopolitanism' is dropped. 'equal moral worth' is opaque.",
    "EQUALWORTHBAR": "'it is not the case that a country ought to ...' is the denial of "
                     "CITIZENSFIRST: 'not every country ought to ...'.",
}
