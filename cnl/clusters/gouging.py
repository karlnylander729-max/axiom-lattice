"""Atlas English for the gouging cluster."""
from cnl.lexicon import N, A, PN, V1, V2, Adv

N("necessity", "necessities")
A("wrong")
PN("the government"); PN("prices far above ordinary prices", plural=True)
V2("ban")
V1("raise", "the prices of necessities far above their ordinary prices in an emergency")
V1(("lead", "led", "led"), "to worse shortages of necessities in an emergency than no ban")
V1(("bring", "brought", "brought"), "in few more necessities in an emergency")
V1("move", "the necessities that there are in an emergency to those who can pay most")
V1(("go", "went", "gone"), "first in an emergency to those who need it most and not to those "
   "who can pay most")
V1(("sell", "sold", "sold"), "necessities in an emergency at prices far above their ordinary "
   "prices")
V1(("sell", "sold", "sold"), "no necessities in an emergency")
V2("justly possess"); V2("transfer")
Adv("freely"); Adv("mostly")

_GOUGE = "raising the prices of necessities far above their ordinary prices in an emergency"
_XD = f"the government ought to ban {_GOUGE}"
_NOTXD = f"the government ought not to ban {_GOUGE}"
_NEEDNOTXD = f"it is false that {_XD}"
_XU = f"{_GOUGE} is wrong"
_YQ = f"banning {_GOUGE} leads to worse shortages of necessities in an emergency than no ban"
_FEW = "prices far above ordinary prices bring in few more necessities in an emergency"
_MOVE = ("prices far above ordinary prices mostly move the necessities that there are in an "
         "emergency to those who can pay most")
_LH = ("every necessity ought to go first in an emergency to those who need it most and not to "
       "those who can pay most")
_LI = ("every thing that some person justly possesses is such that that person is permitted to "
       "freely transfer that thing")
_ZI = ("it is false that selling necessities in an emergency at prices far above their "
       "ordinary prices is more wrong than selling no necessities in an emergency")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "GOUGINGBAN": _s(_XD),
    "GOUGINGWRONG": _s(_XU),
    "WRONGBAN": f"If {_XU}, then {_XD}.",
    "SHORTAGES": _s(_YQ),
    "SHORTAGEBAR": f"If {_YQ}, then {_NEEDNOTXD}.",
    "FEWMORE": f"{_s(_FEW)[:-1]} and {_MOVE}.",
    "NEEDFIRST": _s(_LH),
    "NEEDBAN": f"If {_LH} and {_MOVE}, then {_XD}.",
    "FREEPRICE": f"If {_LI}, then {_NOTXD}.",
    "NONWORSE": _s(_ZI),
    "NONWORSEBAR": f"If {_ZI}, then {_GOUGE} is not wrong.",
}

PACKS = ("D", "FALSITY")

NOTES = {
    "PACKS": "D: GOUGINGBAN ('ought to ban') and FREEPRICE ('ought not to ban') conflict only "
             "if no two obligations clash. FALSITY: 'need not ban' (SHORTAGEBAR) is written "
             "'it is false that the government ought to ban ...', and NONWORSE uses "
             "'it is false that ... is more wrong than ...'.",
    "GOUGINGBAN": "'price gouging' is written out as its colon gloss, the act type 'raising "
                  "the prices of necessities far above their ordinary prices in an emergency' "
                  "(one opaque verb phrase; 'far above' and 'ordinary' stay vague words). "
                  "'the government' is the shared name from free_speech.",
    "GOUGINGWRONG": "'It is wrong for a seller to X' becomes 'X is wrong' (the act type is "
                    "wrong); 'for a seller' is lost because the act type has no agent slot.",
    "SHORTAGES": "Cross-world comparison: 'worse shortages than there would be without the "
                 "ban' is one opaque verb phrase ('leads to worse shortages ... than no ban') "
                 "of the act type 'banning ...'.",
    "SHORTAGEBAR": "'need not ban' is the denial of the obligation, not an obligation not to "
                   "ban. The reason 'the ban would harm many of the people it aims to protect' "
                   "is dropped (rule 2).",
    "FEWMORE": "Two asserted parts (colon gloss) joined by 'and'. NEEDBAN uses only the second "
               "part, which FEWMORE entails. 'prices far above ordinary prices' is a plural "
               "name, so both claims share one term.",
    "NEEDFIRST": "'necessities' read as every necessity. 'first to those who need it most, not "
                 "to those who can pay most' is one opaque phrase.",
    "FREEPRICE": "Antecedent is the justice LIBERTY sentence. 'ought not ban' is an "
                 "obligation not to ban. The reason 'a seller may sell what they own at any "
                 "price a buyer accepts' is dropped (rule 2).",
    "NONWORSE": "Comparative of wrongness. The grammar has no negated comparative, so 'does "
                "no greater wrong than' becomes 'it is false that ... is more wrong than ...'. "
                "The sellers become act types; 'there at all' is folded into 'selling no "
                "necessities in an emergency'.",
    "NONWORSEBAR": "The reason 'not selling there at all is not wrong' is dropped (rule 2). "
                   "It, with a bridge that gouging is selling at such prices and a degree "
                   "principle (not more wrong than a not-wrong act is not wrong), would derive "
                   "NONWORSEBAR; the grammar links 'raising' and 'selling' only as two opaque "
                   "act types, so this is not written as an argument.",
}
