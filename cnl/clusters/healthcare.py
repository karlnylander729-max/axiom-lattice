"""Atlas English for the healthcare cluster."""
from cnl.lexicon import N, PN, V1, V1have, V2, Adv, add

N("person", "people"); N("natural talent"); N("body", "bodies")
N("act of labour", "acts of labour")
PN("justice"); PN("the government")
PN("systems in which the government pays for the healthcare of everyone", plural=True)
PN("systems in which most people pay through private insurance", plural=True)
Adv("completely")
V2("own"); V2("perform")
V1("pay", "from taxes for at least a decent minimum of healthcare for everyone living in "
          "the country")
V1have("a right to at least a decent minimum of healthcare")
V1("need", "people with the same talents and effort to have the same chances in life")
add("give as good health at a lower total cost as", "V2",
    'v2 (irr "give" "gave" "given") "as good health at a lower total cost as"')
add("make patients wait longer for healthcare and give patients less access to new drugs "
    "than", "V2",
    'v2 (mkV "make") "patients wait longer for healthcare and give patients less access to '
    'new drugs than"')

_PUB = "systems in which the government pays for the healthcare of everyone"
_PRIV = "systems in which most people pay through private insurance"
_LD = ("the government ought to pay from taxes for at least a decent minimum of healthcare "
       "for everyone living in the country")
_NOTLD = f"it is false that {_LD}"
_LY = "every person has a right to at least a decent minimum of healthcare"
_OE = "justice needs people with the same talents and effort to have the same chances in life"
# Self-ownership, word for word as in the selfownership cluster (atom Ow).
_OW = ("every person completely owns every body that that person has and every person "
       "completely owns every natural talent that that person has and every person completely "
       "owns every act of labour that that person performs")
_YZ = f"{_PUB} give as good health at a lower total cost as {_PRIV}"
_WX = (f"{_PUB} make patients wait longer for healthcare and give patients less access to new "
       f"drugs than {_PRIV}")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PUBLICHEALTH": _s(_LD),
    "HEALTHRIGHT": _s(_LY),
    "RIGHTTAXES": f"If {_LY}, then {_LD}.",
    "FAIROPPORTUNITY": _s(_OE),
    "OPPORTUNITYCARE": f"If {_OE}, then {_LY}.",
    "TAXCARE": f"If {_OW}, then {_NOTLD}.",
    "PUBLICCHEAPER": _s(_YZ),
    "CHEAPERDUTY": f"If {_YZ}, then {_LD}.",
    "PUBLICWAITS": _s(_WX),
    "WAITSDUTY": f"If {_WX}, then {_NOTLD}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. TAXCARE and "
             "WAITSDUTY deny the duty with it; without the pack no conflict holds.",
    "PUBLICHEALTH": "'has a duty to pay' becomes 'ought to pay'. 'from taxes, for at least a "
                    "decent minimum of healthcare for everyone living in the country' is one "
                    "opaque verb phrase. 'the government' is the shared proper name.",
    "HEALTHRIGHT": "'Everyone' becomes 'every person'. 'whether or not they can pay' is "
                   "dropped as a separate condition: 'every person' already covers those who "
                   "can pay and those who cannot. The right is an opaque 'has a right to ...'.",
    "FAIROPPORTUNITY": "The label 'fair equality of opportunity' is dropped. 'people with the "
                       "same talents and effort to have the same chances in life' is opaque "
                       "inside 'needs' (the comparison between people is not analysed).",
    "OPPORTUNITYCARE": "The reason 'disease takes such chances away' is dropped (rule 2).",
    "TAXCARE": "The antecedent is the SELFOWNERSHIP sentence of the selfownership cluster, "
               "word for word (atom Ow). 'has no duty ... even for a decent minimum' becomes "
               "'it is false that the government ought to pay ...'. The reason (taxing "
               "earnings takes labour without consent) is dropped (rule 2). 'for everyone' "
               "in the original lacks 'living in the country'; the atom layer reads it as "
               "the same duty, and so does this sentence.",
    "PUBLICCHEAPER": "The two kinds of system are plural proper names (kinds), not bare-plural "
                     "generics: one generic in two claims compiles to two unlinked atoms. "
                     "'give health as good as ..., at a lower total cost' is one opaque "
                     "comparative verb 'give as good health at a lower total cost as'. "
                     "'everyone's healthcare' becomes 'the healthcare of everyone' inside the "
                     "name.",
    "CHEAPERDUTY": "The antecedent is the PUBLICCHEAPER sentence, as the atom layer has it.",
    "PUBLICWAITS": "Kinds as plural names, as in PUBLICCHEAPER. The two comparisons (longer "
                   "waits, less access to new drugs) are one opaque comparative verb.",
    "WAITSDUTY": "The antecedent is the PUBLICWAITS sentence. 'no duty ... even for' as in "
                 "TAXCARE.",
}
