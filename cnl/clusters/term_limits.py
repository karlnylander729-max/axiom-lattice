"""Atlas English for the term_limits cluster."""
from cnl.lexicon import N, PN, V1, V1have

N("democracy", "democracies"); N("voter"); N("person", "people")
N("person over seventy-five", "people over seventy-five")
V1("limit", "by law the number of terms of office that one person may serve as president or "
   "prime minister")
V1("bar", "by law people over a fixed age from becoming or staying president or prime minister")
PN("presidents and prime ministers who face no limit on their number of terms of office",
   plural=True)
V1("tend", "to use the power of their office to stay in office")
V1("tend", "to weaken the elections and courts and press that could remove them")
V1(("think", "thought", "thought"), "and remember less well than when younger to a degree that makes for "
   "worse leadership of a government")
V1have("a right not to have political power used over oneself by those who choose "
       "incompetently or dishonestly")
PN("term limits", plural=True)
V1(("make", "made", "made"), "government worse")
V1("judge", "whether a candidate is fit to lead the government")

_VU = ("every democracy ought to limit by law the number of terms of office that one person may "
       "serve as president or prime minister")
_NOTVU = "not " + _VU
_VY = ("every democracy ought to bar by law people over a fixed age from becoming or staying "
       "president or prime minister")
_NOTVY = "not " + _VY
_PM = "presidents and prime ministers who face no limit on their number of terms of office"
_XZ = f"{_PM} tend to use the power of their office to stay in office"
_YX = ("most people over seventy-five think and remember less well than when younger to a degree "
       "that makes for worse leadership of a government")
_KY = ("every person has a right not to have political power used over oneself by those who "
       "choose incompetently or dishonestly")
_BAA = "term limits make government worse"
_BAB = "only voters ought to judge whether a candidate is fit to lead the government"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "TERMLIMITS": _s(_VU),
    "AGELIMIT": _s(_VY),
    "ENTRENCH": f"{_s(_XZ)[:-1]} and {_PM} tend to weaken the elections and courts and press "
                "that could remove them.",
    "ENTRENCHLIMIT": f"If {_XZ}, then {_VU}.",
    "AGEDECLINE": _s(_YX),
    "DECLINELIMIT": f"If {_KY} and {_YX}, then {_VY}.",
    "LEADEREXPERIENCE": _s(_BAA),
    "EXPERIENCEBAR": f"If {_BAA}, then {_NOTVU}.",
    "VOTERSJUDGE": _s(_BAB),
    "VOTERSTERMBAR": f"If {_BAB}, then {_NOTVU}.",
    "VOTERSAGEBAR": f"If {_BAB}, then {_NOTVY}.",
}

ARGUMENTS = {
    "ENTRENCHROUTE": [CLAIMS["ENTRENCH"], CLAIMS["ENTRENCHLIMIT"], f"so, {_VU}."],
    "VOTERSROUTE": [_s(_BAB), CLAIMS["VOTERSTERMBAR"], CLAIMS["VOTERSAGEBAR"],
                    f"so, both {_NOTVU} and {_NOTVY}."],
}

NOTES = {
    "TERMLIMITS": "'The law of a democracy ought to limit' becomes 'every democracy ought to "
                  "limit by law': the duty is put on the democracy, and 'by law' sits inside "
                  "one opaque predicate. 'may serve' stays inside it too.",
    "AGELIMIT": "As TERMLIMITS. The example 'such as seventy-five' is dropped.",
    "EXPERIENCEBAR": "'need not limit' becomes 'not every democracy ought to limit': the "
                     "weakest denial of TERMLIMITS, which is what the atom layer uses (¬Vu). "
                     "The stronger reading (no democracy is obliged) is not asserted.",
    "VOTERSTERMBAR": "As EXPERIENCEBAR. The colon reason ('a term limit judges fitness in the "
                     "voters' place') is dropped.",
    "VOTERSAGEBAR": "As EXPERIENCEBAR, for AGELIMIT. The colon reason is dropped.",
    "ENTRENCH": "The 'tend to' generic is kept inside an opaque verb phrase of a plural name, "
                "so ENTRENCH and ENTRENCHLIMIT share one atom (bare-plural generics would "
                "not). The means clause 'by weakening the elections, courts and press that "
                "could remove them' becomes a second conjunct; the link 'by' (means) is lost.",
    "AGEDECLINE": "'most' is kept. 'than they did when younger' and 'enough to make them lead "
                  "a government less well' stay inside one opaque predicate, reworded as 'to a degree that makes for worse leadership of a government' (commas do not tokenize inside a phrase). The two 'most' "
                  "sentences (here and in DECLINELIMIT) share restrictor and body, so the MOST "
                  "pack links them.",
    "DECLINELIMIT": "The first antecedent is the epistocracy COMPETENCE sentence word for word "
                    "(atom Ky).",
    "LEADEREXPERIENCE": "Rule 2: the claim is 'term limits make government worse'. The two "
                        "reasons (limits force leaders out at their most experienced; "
                        "last-term leaders have less reason to serve voters) are dropped: "
                        "they are opaque and do not yield the claim.",
    "VOTERSJUDGE": "'In a democracy, only the voters ought to judge' becomes 'only voters "
                   "ought to judge ...' ('only Ns': whatever ought to judge is a voter). The "
                   "restriction to a democracy is lost.",
}
