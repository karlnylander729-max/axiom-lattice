"""Atlas English for the climate cluster."""
from cnl.lexicon import N, AP, PN, V1, V1have, V2, add

N("problem"); N("emitter"); add("harm noun", "N", 'noun (mkN "harm")')  # slug harm is V2 elsewhere
AP("cut to near zero by about 2050")
AP("much richer than people alive now even with climate change")
PN("the world's governments", plural=True)
PN("the well-being of people who will live later")
PN("the well-being of people alive now")
PN("greenhouse gas emissions", plural=True)
PN("climate change")
PN("people who will live in 2100", plural=True)
PN("those most able to pay", plural=True)
PN("the countries that are now rich", plural=True)
V1("cut", "greenhouse gas emissions to near zero by about 2050 even at a large cost to "
          "people alive now")
V1("harm", "people who live later far more than cutting greenhouse gas emissions would cost "
           "people alive now")
V1have("caused most of the carbon dioxide emissions from burning coal and oil and gas since "
       "1850")
V2("share")
add("count as much as", "V2", 'v2 (mkV "count") "as much as"')
add("pay most of the cost of", "V2", 'v2 (irr "pay" "paid" "paid") "most of the cost of"')
add("pay in proportion to its emissions for", "V2",
    'v2 (irr "pay" "paid" "paid") "in proportion to its emissions for"')
V1(("pay", "paid", "paid"), "most of the cost of fighting climate change")

_ZK = ("the world's governments ought to cut greenhouse gas emissions to near zero by about "
       "2050 even at a large cost to people alive now")
_YL = ("the well-being of people who will live later counts as much as the well-being of "
       "people alive now")
_ZO = ("either greenhouse gas emissions are cut to near zero by about 2050 or it will be the "
       "case that climate change harms people who live later far more than cutting greenhouse "
       "gas emissions would cost people alive now")
_YD = ("it will be the case that people who will live in 2100 are much richer than people "
       "alive now even with climate change")
_ZW = ("every problem that many people share is such that those most able to pay ought to pay "
       "most of the cost of that problem")
_YT = "the countries that are now rich ought to pay most of the cost of fighting climate change"
_ZS = ("every emitter that causes some harm ought to pay in proportion to its emissions for "
       "that harm")
_EI = ("the countries that are now rich have caused most of the carbon dioxide emissions from "
       "burning coal and oil and gas since 1850")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "CUTBY2050": _s(_ZK),
    "NODISCOUNT": _s(_YL),
    "GREATHARM": _s(_ZO),
    "FUTUREDUTY": f"If {_YL} and {_ZO}, then {_ZK}.",
    "RICHERLATER": _s(_YD),
    "ABILITYTOPAY": _s(_ZW),
    "RICHERPAY": f"If {_ZW} and {_YD}, then it is false that {_ZK}.",
    "EACHOWN": f"It is false that {_YT}.",
    "POLLUTERPAYS": _s(_ZS),
    "PASTEMISSIONS": _s(_EI),
    "POLLUTERRICH": f"If {_ZS} and {_EI}, then {_YT}.",
    "ABILITYRICH": f"If {_ZW}, then {_YT}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. RICHERPAY and EACHOWN "
             "deny a duty with it.",
    "CUTBY2050": "'have a duty to' becomes 'ought to'. 'the world's governments' is one plural "
                 "name (a collective duty, not a duty of each government). 'even at a large "
                 "cost to people alive now' stays inside the opaque verb phrase.",
    "NODISCOUNT": "The colon gloss 'a harm does not matter less because it comes later' is "
                  "dropped: it restates the claim. Both kinds of well-being are names; "
                  "'counts as much as' is an opaque comparative verb.",
    "GREATHARM": "'Unless A, B' becomes 'either A or B'. 'will harm ... far more than cutting "
                 "them would cost people alive now' is one opaque verb phrase under 'it will "
                 "be the case that'; the counterfactual 'would cost' stays inside it.",
    "FUTUREDUTY": "The antecedents are the NODISCOUNT and GREATHARM sentences, as the atom "
                  "layer has them ('as much as ours', 'slow cuts would harm them far more').",
    "RICHERLATER": "'much richer than people alive now, even with climate change' is one "
                   "opaque adjective phrase under 'it will be the case that'.",
    "ABILITYTOPAY": "'those most able to pay' is a plural name: the superlative is not "
                    "analysed. 'a problem that many people share' becomes 'every problem that "
                    "many people share'. The label 'ability to pay' is dropped.",
    "RICHERPAY": "The reason 'the richer people of the future ought to bear more of the cost' "
                 "is dropped (rule 2). 'no duty to cut ... at a large cost' becomes 'it is "
                 "false that ... ought to cut ...', the CUTBY2050 sentence.",
    "EACHOWN": "'Rich countries' becomes the plural name 'the countries that are now rich' "
               "(the same collective as PASTEMISSIONS): a bare-plural generic in two claims "
               "gives two unlinked atoms. The reason 'each country need pay only for cutting "
               "its own emissions' is dropped (rule 2).",
    "POLLUTERPAYS": "'Those whose emissions cause harm' becomes 'every emitter that causes some "
                    "harm' (no possessive relatives). 'in proportion to their emissions' "
                    "stays in the opaque verb ('its' is inside it). The label is dropped.",
    "PASTEMISSIONS": "'caused ... since 1850' becomes 'have caused ... since 1850' (an opaque "
                     "perfect). 'coal, oil and gas' becomes 'coal and oil and gas'.",
    "POLLUTERRICH": "'ought to pay in proportion to their emissions' and 'most emissions since "
                    "1850' are the POLLUTERPAYS and PASTEMISSIONS sentences. 'Rich countries' "
                    "as in EACHOWN. The atom gloss of Yt adds 'including help for poor "
                    "countries to cut their emissions and to adapt'; the claims do not say it.",
    "ABILITYRICH": "'a shared problem' is the ABILITYTOPAY sentence.",
}
