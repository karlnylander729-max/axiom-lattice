"""Atlas English for the laws cluster."""
from cnl.lexicon import N, A, PN, V1, V2, add

add("act noun", "N", 'noun (mkN "act")')
N("law of nature")
A("available")
PN("our laws", plural=True)
V1("summarize", "what happens"); V1("govern", "what happens")
V2(("lead", "led", "led"), "to"); V2("violate")

_HL = ("every law of nature is such that both that law of nature summarizes what happens and "
       "that law of nature does not govern what happens")
_GV = "every law of nature governs what happens"
_NOTKL = "some available act leads to some world that violates our laws"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SUMMARYLAWS": _s(_HL),
    "SUMMARYCHOICE": f"If {_HL}, then {_NOTKL}.",
    "GOVERNING": _s(_GV),
    "RIVALS": "No law of nature is such that both that law of nature is such that both that "
              "law of nature summarizes what happens and that law of nature does not govern "
              "what happens and that law of nature governs what happens.",
    "GOVKEEP": f"If {_GV}, then no act leads to some world that violates our laws.",
}

HIDDEN = {
    "SOMELAW": "Some law of nature exists.",
}

NOTES = {
    "SUMMARYLAWS": "'Laws only summarize what happens' becomes: every law of nature "
                   "summarizes what happens and does not govern what happens. 'only' is "
                   "spelled out with the contrast SUMMARYCHOICE itself gives ('only summarize "
                   "what happens and do not govern it'). 'what happens' is inside the fixed "
                   "predicates (no free relatives). 'Laws' read as universal over laws of "
                   "nature.",
    "SUMMARYCHOICE": "The antecedent is the SUMMARYLAWS sentence (the original repeats 'do "
                     "not govern'). 'a world where our laws of nature fail' becomes 'some "
                     "world that violates our laws', as in freewill's KEEPLAWS.",
    "GOVERNING": "The parenthetical '(by necessitation, or as primitive laws)' names two "
                 "versions; it is dropped.",
    "RIVALS": "'merely summarize' is the SUMMARYLAWS predicate (summarizes and does not "
              "govern). Read so, RIVALS is true by form alone: it says no law both governs "
              "and does not govern. This is a finding: the atom layer treats RIVALS as a "
              "substantive claim and gives a view that drops it ('laws both summarize and "
              "govern'). That view is coherent only if it drops the 'only' of SUMMARYLAWS, "
              "not RIVALS. Without 'merely' the sentence would be a different, substantive "
              "claim (summarizing and governing exclude each other), which the original does "
              "not make.",
    "GOVKEEP": "'(contested)' is dropped. 'they' becomes 'our laws'. 'no act' (not 'no "
               "available act') is kept; it entails KEEPLAWS.",
    "SOMELAW": "Hidden: GOVERNING and SUMMARYLAWS are universal over laws of nature, so both "
               "are true when no law of nature exists. The conflict GOVERNING + RIVALS + "
               "SUMMARYLAWS needs some law of nature. This matters for the CORES view 'no "
               "laws of nature' (van Fraassen, Mumford): in FOL that view keeps both "
               "SUMMARYLAWS and GOVERNING (vacuously), while the atom layer says it rejects "
               "both.",
    "NEWCONFLICTS": "GOVERNING + SUMMARYLAWS (+ SOMELAW) conflict without RIVALS. Real: it "
                    "follows from RIVALS being true by form alone.",
}
