"""Atlas English for the wealth_tax cluster."""
from cnl.lexicon import N, AP, PN, V1, Adv

N("wealth tax"); N("sum of money", "sums of money")
AP("already taxed as income"); AP("taxed again for being kept")
PN("the government"); PN("great wealth"); PN("the wealth of the very rich")
PN("the share of all wealth that the very rich own")
V1("tax", "the wealth of the very rich every year")
V1(("give", "gave", "given"), "the very rich far more power over politics than other "
   "citizens have")
V1(("keep", "kept", "kept"), "growing")
V1("raise", "little money")
V1(("come", "came", "come"), "from income that is already taxed")
Adv("mostly")

_WU = "the government ought to tax the wealth of the very rich every year"
_NOTWU = "the government ought not to tax the wealth of the very rich every year"
_XV = ("great wealth gives the very rich far more power over politics than other citizens "
       "have")
_ZV = ("were it the case that no wealth tax exists, it would be the case that the "
       "share of all wealth that the very rich own keeps growing")
_ZR = ("were it the case that some wealth tax exists, it would be the case that "
       "every wealth tax raises little money")
_ZN = ("every sum of money that is already taxed as income ought not to be taxed again for "
       "being kept")
_XF = "the wealth of the very rich mostly comes from income that is already taxed"
_OW = ("every person completely owns every body that that person has and every person "
       "completely owns every natural talent that that person has and every person completely "
       "owns every act of labour that that person performs")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "WEALTHTAX": _s(_WU),
    "WEALTHPOWER": _s(_XV),
    "POWERTAX": f"If {_XV}, then {_WU}.",
    "GROWINGSHARE": _s(_ZV),
    "GROWINGTAX": f"If {_ZV}, then {_WU}.",
    "FLIGHT": _s(_ZR),
    "FLIGHTBAR": f"If {_ZR}, then {_NOTWU}.",
    "NODOUBLETAX": _s(_ZN),
    "TAXEDBEFORE": _s(_XF),
    "DOUBLETAXBAR": f"If {_ZN} and {_XF}, then {_NOTWU}.",
    "OWNWEALTH": f"If {_OW}, then {_NOTWU}.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D (no conflicting obligations): WEALTHTAX, POWERTAX and GROWINGTAX give 'ought "
             "to tax'; FLIGHTBAR, DOUBLETAXBAR and OWNWEALTH give 'ought not to tax'. Every "
             "conflict of the cluster needs the two duties to clash.",
    "WEALTHTAX": "'tax the wealth of the very rich every year' is one opaque predicate of 'the "
                 "government' (no possessives, no frequency adverbials). The contrast 'not only "
                 "their income' and the label 'a wealth tax' are dropped.",
    "WEALTHPOWER": "One opaque predicate of the name 'great wealth': Atlas English has no "
                   "comparative between quantities ('far more power than other citizens have') "
                   "and no ditransitive 'give X Y'.",
    "POWERTAX": "The reason 'power among citizens ought to be more equal' is dropped: it needs "
                "a comparative of degree ('more equal') among a plural.",
    "GROWINGSHARE": "'Without a wealth tax' becomes a counterfactual antecedent 'if it were the "
                    "case that no wealth tax exists'. 'the part of all wealth that the very "
                    "rich own' is one name (no partitives); 'keeps growing' is an opaque "
                    "predicate (no aspect).",
    "GROWINGTAX": "The antecedent is the GROWINGSHARE sentence, word for word.",
    "FLIGHT": "'A wealth tax would raise little money' becomes 'were it the case that some "
              "wealth tax exists, it would be the case that every wealth tax raises "
              "little money'. 'little money' stays inside the predicate (vague, no threshold). "
              "The reason 'because the very rich would move their wealth or themselves abroad, "
              "or hide what they own' is dropped: it needs possessives, reflexives and a free "
              "relative ('what they own').",
    "FLIGHTBAR": "The antecedent is the FLIGHT sentence; the original repeats its reason, "
                 "dropped as there.",
    "NODOUBLETAX": "'Money that has already been taxed as income' becomes 'every sum of money "
                   "that is already taxed as income' (mass noun as a count noun; perfect tense "
                   "as 'already'). 'ought not be taxed again just because its owner keeps it' "
                   "becomes 'ought not to be taxed again for being kept': passive with no "
                   "agent, and the reason clause is one opaque phrase (no possessives, no "
                   "'just because').",
    "TAXEDBEFORE": "'Most of the wealth' is a proportion of a mass, not of a count: Atlas "
                   "English 'most' needs a plural count noun. It becomes the adverb 'mostly' "
                   "on an opaque predicate. The proportion is lost to logic.",
    "DOUBLETAXBAR": "Both antecedents are the NODOUBLETAX and TAXEDBEFORE sentences, word for "
                    "word.",
    "OWNWEALTH": "The antecedent is the selfownership cluster's SELFOWNERSHIP sentence, word "
                 "for word (atom Ow). The reason 'what people gain by their labour and by free "
                 "exchange is theirs' is dropped: it needs a free relative and possessives.",
}
