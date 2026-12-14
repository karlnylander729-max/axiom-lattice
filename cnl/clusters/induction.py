"""Atlas English for the induction cluster."""
from cnl.lexicon import N, A, PN, V2, V3

PN("induction"); PN("inference to the best explanation")
N("justification"); N("test"); N("reason")
A("justified"); A("non-circular"); A("hard")
V2("justify"); V2("pass"); V2("rely", "on")
V3(("give", "gave", "given"), "to prefer")

_IJ = "induction is justified"
_NOTIJ = "induction is not justified"
_NJ = "some non-circular justification justifies induction"
_TESTED = "every theory that passes some hard test is such that passing that test gives"

CLAIMS = {
    "INDUCTIONJ": "Induction is justified.",
    "NEEDSNONCIRC": f"{_IJ[0].upper()}{_IJ[1:]} only if {_NJ}.",
    "NOINDJUST": "No non-circular justification justifies induction.",
    "IBEIND": f"If {_NOTIJ}, then we are forbidden to rely on inference to the best "
              "explanation.",
    "CORROBORATION": f"{_TESTED[0].upper()}{_TESTED[1:]} some reason to prefer that theory.",
    "PREFERNEEDSIND": f"If {_NOTIJ}, then {_TESTED} no reason to prefer that theory.",
}

HIDDEN = {
    "SOMETESTPASSED": "Some theory passes some hard test.",
}

NOTES = {
    "INDUCTIONJ": "'Inductive inference' and 'induction' are one name, 'induction' (the "
                  "atom layer uses one atom Ij for both).",
    "NEEDSNONCIRC": "'a non-circular justification exists' becomes 'some non-circular "
                    "justification justifies induction' (of induction, as NOINDJUST says).",
    "IBEIND": "Now worded as the epistemic permission of the science cluster's IBE ('we "
              "are permitted to rely on ...'), so the two link directly. Earlier draft: "
              "'reliance on explanatory inference' becomes the act type 'relying on "
              "inference to the best explanation'; 'so is' becomes 'is not justified'. The "
              "science cluster's IBE says 'we may rely on inference to the best "
              "explanation'; linking the two needs a bridge (an act that is not justified "
              "is one we may not do). That cluster has no Atlas English file yet, so the "
              "conflict with IBE is not checked here.",
    "CORROBORATION": "Generic 'passing hard tests gives a reason to prefer a theory' becomes "
                     "a universal over theories that pass some hard test. Lost: 'to other "
                     "theories' (the comparison class); 'prefer' stays two-place. The "
                     "grammar has no slot for a phrase after the object of a three-place "
                     "verb.",
    "PREFERNEEDSIND": "Same shape as CORROBORATION with 'no reason'.",
    "SOMETESTPASSED": "Hidden: CORROBORATION and PREFERNEEDSIND speak of every theory that "
                      "passes some hard test. With induction unjustified they conflict only "
                      "if some theory passes some hard test. The atom layer (Qc vs ¬Qc) "
                      "assumes it.",
}
