"""Atlas English for the aesthetics cluster."""
from cnl.lexicon import N, A, add

N("judgment of taste", "judgments of taste"); N("fact"); N("disagreement")
A("aesthetic"); A("mind-independent"); A("faultless"); A("natural")
add("be better than", "V2", 'v2be "better than"')

_BT = "some judgment of taste is better than some judgment of taste"
_FD = "every aesthetic disagreement is faultless"
_AF = "some mind-independent aesthetic fact exists"

CLAIMS = {
    "BETTERTASTE": _BT[0].upper() + _BT[1:] + ".",
    "BETTERFACT": f"If {_BT}, then {_AF}.",
    "FAULTLESS": _FD[0].upper() + _FD[1:] + ".",
    "BETTERFAULT": f"If {_BT}, then not {_FD}.",
    "FAULTNOFACT": f"If {_FD}, then no mind-independent aesthetic fact exists.",
    "AESTHNONNAT": "No aesthetic fact is natural.",
}

NOTES = {
    "BETTERTASTE": "'Some judgments are better than others' becomes 'some judgment of taste "
                   "is better than some judgment of taste'. 'others' is not stated: 'better "
                   "than' is taken as irreflexive. The example (Milton over Ogilby) is "
                   "dropped.",
    "BETTERFACT": "'needs' is read as the material conditional, as the atom layer does. 'to be "
                  "better about' is dropped: the claim is that such facts exist.",
    "BETTERFAULT": "The colon gloss is the reason (where a better and a worse judgment "
                   "disagree, the worse side is at fault). It is dropped from the claim. As "
                   "an argument it needs an unstated premise: some better and some worse "
                   "judgment disagree.",
    "FAULTNOFACT": "'Faultless disagreement' is read as FAULTLESS (all aesthetic disagreement "
                   "is faultless), as the atom Fd does.",
    "AESTHNONNAT": "'would not be natural facts' becomes 'no aesthetic fact is natural': the "
                   "universal is true if no aesthetic fact exists, which keeps the "
                   "subjunctive. With NATONLY (every thing that exists is natural) it rules "
                   "out existing aesthetic facts; the atom Z ('non-natural facts exist') is "
                   "not needed.",
}
