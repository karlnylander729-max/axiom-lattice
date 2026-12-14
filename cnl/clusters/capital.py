"""Atlas English for the capital cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2

N("murder"); N("punishment"); N("system of capital punishment", "systems of capital punishment")
A("effective at deterring murder")
AP("a matter of basic desert"); AP("justified by consequences")
PN("capital punishment"); PN("imprisonment for life")
V1("deserve", "to die")
V2("commit"); V2("execute"); V2("kill")

_MU = "every person that commits some murder deserves to die"
_CQ = "capital punishment is permissible"
_ER = ("every system of capital punishment is such that it will be the case that that system of "
       "capital punishment executes some innocent person")
_CS = "punishments are justified by consequences"
_DK = "capital punishment is more effective at deterring murder than imprisonment for life"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "CAPITAL": _s(_CQ),
    "DESERVEDEATH": _s(_MU),
    "DEATHDESERT": f"If {_MU}, then every person that commits some murder is such that "
                   "executing that person is permissible.",
    "DESERTBASIC": "Deserving to die is a matter of basic desert.",
    "WRONGFULEXEC": _s(_ER),
    "IRREVERSIBLE": "Every punishment that is such that it will be the case that that punishment "
                    "kills some innocent person is not permissible.",
    "DETERRENT": _s(_DK),
    "CONSEQPUNISH": _s(_CS),
    "DETERCAP": f"If {_CS} and {_DK}, then {_CQ}.",
}

HIDDEN = {
    "EXECUTIONISCP": "If every person that commits some murder is such that executing that "
                     "person is permissible, then capital punishment is permissible.",
    "SYSTEMISCP": f"If {_ER}, then capital punishment is a punishment and it will be the case "
                  "that capital punishment kills some innocent person.",
}

NOTES = {
    "CAPITAL": "Capital punishment is a proper name (the practice). 'sometimes' is lost: "
               "quantifying over circumstances or occasions of a practice needs grammar Atlas "
               "English lacks. 'Capital punishment is permissible' is read as 'permissible in "
               "some circumstances'; its denial is abolitionism.",
    "DESERVEDEATH": "'People who commit murder' read as a universal; 'commit murder' becomes "
                    "'commits some murder'. 'deserve to die' is one predicate.",
    "DEATHDESERT": "'murderers' is the DESERVEDEATH restrictor; 'it is permissible to execute "
                   "them' becomes 'every person that ... is such that executing that person is "
                   "permissible' (an act type, as in abortion).",
    "EXECUTIONISCP": "Hidden: DEATHDESERT is about executing murderers; CAPITAL, DETERCAP and "
                     "IRREVERSIBLE are about the practice. The atom layer uses one atom Cq for "
                     "both. The bridge also carries the existence of some murderer.",
    "DESERTBASIC": "'Deserving death' becomes the act type 'deserving to die'; 'is basic "
                   "desert' becomes 'is a matter of basic desert'. The colon gloss 'it does not "
                   "rest on consequences' explains 'basic' and is dropped. The atom form (Mu -> "
                   "De) is conditional; the sentence is the unconditional classification the "
                   "original states. No conflict in this cluster uses it.",
    "WRONGFULEXEC": "'Any system ... will sometimes execute innocent people' becomes 'every "
                    "system ... is such that it will be the case that that system executes some "
                    "innocent person' (future existential).",
    "IRREVERSIBLE": "'A punishment that ...' read as a universal over punishments. 'past any "
                    "later correction' is dropped: it explains why killing matters (killing "
                    "cannot be corrected), it adds no condition. 'impermissible' becomes 'not "
                    "permissible'.",
    "SYSTEMISCP": "Hidden: WRONGFULEXEC is about systems that execute; IRREVERSIBLE about "
                  "punishments that kill; CAPITAL about the practice. The atom layer (Er -> "
                  "¬Cq) silently identifies the practice with its systems, treats it as a "
                  "punishment, and executing as killing. One bridge conditional carries all "
                  "three steps.",
    "DETERRENT": "'deters murder better than' becomes the comparative 'is more effective at "
                 "deterring murder than' (Atlas English compares only by adjectives).",
    "CONSEQPUNISH": "'Punishment is justified by its consequences' becomes the generic "
                    "'punishments are justified by consequences' ('its' is a pronoun; "
                    "'consequences' is left inside one predicate). Generic, so it allows "
                    "exceptions.",
    "DETERCAP": "'deters better' is the DETERRENT sentence; 'it is permissible' is the CAPITAL "
                "sentence.",
}
