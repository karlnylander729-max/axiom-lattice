"""Atlas English for the immigration cluster."""
from cnl.clusters.selfownership import _OW
from cnl.lexicon import N, A, PN, V1, V2, add

N("country", "countries"); N("foreigner"); N("person", "people"); N("citizen"); N("region")
N("nation"); N("advantage of being born in a rich country",
                "advantages of being born in a rich country")
A("peaceful")
PN("immigration in large numbers")
V1("flee", "persecution")
V1(("give", "gave", "given"),
   "more weight to the interests of its own citizens than to the interests of foreigners")
V1(("make", "made", "made"), "the lowest-paid citizens worse off")
V2("refuse", "to let in"); V2("belong", "to"); V2("deserve")
add("have a human right to move to and live in", "V2",
    'v2 haveV ("a" ++ "human" ++ "right" ++ "to" ++ "move" ++ "to" ++ "and" ++ "live" ++ "in")')
add("have a right to govern", "V2", 'v2 haveV ("a" ++ "right" ++ "to" ++ "govern")')
add("have a right to choose who joins", "V2",
    'v2 haveV ("a" ++ "right" ++ "to" ++ "choose" ++ "who" ++ "joins")')
add("have a right to keep the shared culture of", "V2",
    'v2 haveV ("a" ++ "right" ++ "to" ++ "keep" ++ "the" ++ "shared" ++ "culture" ++ "of")')


def _s(text):
    return text[0].upper() + text[1:] + "."


_PF = "peaceful foreigner that does not flee persecution"
_EXCL = (f"every country is such that every {_PF} is such that that country is {{}} to refuse "
         "to let in that foreigner")
_JA, _NOTJA = _EXCL.format("permitted"), _EXCL.format("forbidden")
_JB = ("every country is such that every citizen that belongs to that country has a human "
       "right to move to and live in every region that belongs to that country")
_JG = "no person deserves some advantage of being born in a rich country"
_CHOOSE = "every nation is such that that nation has a right to choose who joins that nation"
_JE = ("every country ought to give more weight to the interests of its own citizens than to "
       "the interests of foreigners")
_JF = "immigration in large numbers makes the lowest-paid citizens worse off"

CLAIMS = {
    "RIGHTTOEXCLUDE": _s(_JA),
    "MOVEWITHIN": _s(_JB),
    "CANTILEVER": f"If {_JB}, then {_NOTJA}.",
    "BIRTHLUCK": _s(_JG),
    "BIRTHRIGHT": f"If {_JG}, then {_NOTJA}.",
    "SELFDETERMINATION": "Every nation is such that that nation has a right to govern that "
                         f"nation and {_CHOOSE} and every nation is such that that nation has "
                         "a right to keep the shared culture of that nation.",
    "SELFDETEXCLUDE": f"If {_CHOOSE}, then {_JA}.",
    "CITIZENSFIRST": _s(_JE),
    "WAGES": _s(_JF),
    "WAGEBRIDGE": f"If {_JE} and {_JF}, then {_JA}.",
    "OWNLABOUR": f"If {_OW}, then {_NOTJA}.",
}

HIDDEN = {
    "COUNTRYEXISTS": "Some country exists.",
    "FOREIGNEREXISTS": f"Some {_PF} exists.",
}

NOTES = {
    "RIGHTTOEXCLUDE": "'A country may refuse to let in peaceful foreigners who are not fleeing "
                      "persecution' becomes: every country is permitted, for every such "
                      "foreigner, to refuse to let in that foreigner. 'foreigner' is a "
                      "one-place noun: being foreign relative to that country is lost. 'is "
                      "not fleeing' becomes 'does not flee'. The label 'the right to exclude' "
                      "is dropped.",
    "NOTJA": "'may not refuse to let in' (CANTILEVER, BIRTHRIGHT, OWNLABOUR) becomes 'is "
             "forbidden to refuse to let in', per country and per foreigner. See "
             "COUNTRYEXISTS and FOREIGNEREXISTS.",
    "MOVEWITHIN": "'Freedom to move to and live in any part of one's own country is a human "
                  "right' becomes: every citizen of every country has a human right to move "
                  "to and live in every region of that country. 'one's own country' becomes "
                  "'citizen that belongs to that country' (no possessives). 'have a human "
                  "right to move to and live in' is one opaque relation.",
    "CANTILEVER": "The antecedent is MOVEWITHIN, word for word (the original drops 'and live "
                  "in'; the atom layer reads both as Jb). The reason 'the reasons for free "
                  "movement hold across borders too' is dropped: it has no logical form here.",
    "BIRTHLUCK": "'No one deserves the advantages of being born in a rich country' becomes "
                 "'no person deserves some advantage of being born in a rich country'. The "
                 "advantage is one noun; 'rich' inside it is not analysed.",
    "BIRTHRIGHT": "The reason 'refusing them keeps advantages no one deserves' is dropped.",
    "SELFDETERMINATION": "'A people' becomes 'nation': the noun 'people' is already the plural "
                         "of 'person'. 'govern itself' becomes 'has a right to govern that "
                         "nation'. 'including' becomes 'and': the three rights are stated "
                         "side by side, and the inclusion relation between rights is lost. "
                         "'choose who joins' and 'keep the shared culture of' are opaque "
                         "relations.",
    "SELFDETEXCLUDE": "The antecedent is the second conjunct of SELFDETERMINATION, word for "
                      "word (atom Jd).",
    "CITIZENSFIRST": "UNSUPPORTED in part: comparison of weights ('more weight to X than to "
                     "Y') and the possessive 'its own'. Kept as one opaque predicate of "
                     "countries, under 'ought to'.",
    "WAGES": "'immigration in large numbers' is a name; 'makes the lowest-paid citizens "
             "worse off' is one opaque predicate (the comparative 'worse off' is not "
             "analysed). The means 'through lower wages and more competition for housing "
             "and public services' is dropped.",
    "WAGEBRIDGE": "'put its own citizens' interests first' is read as CITIZENSFIRST, word for "
                  "word (atom Je).",
    "OWNLABOUR": "The antecedent is SELFOWNERSHIP of the selfownership cluster, word for word "
                 "(atom Ow): it also covers body and talents, not only labour, as the atom "
                 "layer reads it. The reason 'it may not stop them from working for, or "
                 "renting from, citizens who agree' is dropped.",
    "COUNTRYEXISTS": "Hidden: 'may' and 'may not' about every country only conflict if some "
                     "country exists.",
    "FOREIGNEREXISTS": "Hidden: they also need some peaceful foreigner that does not flee "
                       "persecution. Both existence premises are presupposed by the "
                       "original's 'a country' and 'peaceful foreigners'.",
}
