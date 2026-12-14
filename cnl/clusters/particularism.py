"""Atlas English for the particularism cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V1modal, V2, V3, add

N("feature"); N("case"); A("moral"); N("fact"); N("pattern"); N("principle"); A("moral"); N("concept")
A("moral"); N("property", "properties")
N("set of true moral principles", "sets of true moral principles")
add("act noun", "N", 'noun (mkN "act")')
A("learnable"); A("new"); A("right")
AP("learnable by a finite mind")
AP("what a virtuous agent would do in the circumstances")
add("be a reason in", "V2", 'v2be ("a" ++ "reason" ++ "in")')
add("be a reason the other way in", "V2", 'v2be ("a" ++ "reason" ++ "the" ++ "other" ++ "way" ++ "in")')
V2("follow", "from")
V1("supervene", "on natural properties")
V1("tie", "natural properties to moral properties")
add("apply case to", "V3", 'v3 (mkV "apply") "to"')  # slug apply_to is V2 elsewhere
PN("the perception of cases of a virtuous agent")
V1modal("can", "cannot", "be written down as principles")


def _s(text):
    return text[0].upper() + text[1:] + "."


_HZ = ("some feature that is a reason in some case is such that some case other than that case "
       "is such that that feature either is not a reason in that case or is a reason the other "
       "way in that case")
_GN = ("some set of true moral principles that is learnable by a finite mind is such that "
       "every moral fact follows from that set of true moral principles")
_NOGN = ("no set of true moral principles that is learnable by a finite mind is such that "
         "every moral fact follows from that set of true moral principles")
_SV = "every moral property supervenes on natural properties"
_LN = ("every moral concept is such that both that concept is learnable and we can apply "
       "that concept to new cases")
_PAT = "some learnable pattern that ties natural properties to moral properties is a principle"

CLAIMS = {
    "HOLISM": _s(_HZ),
    "HOLISMPART": f"If {_HZ}, then {_NOGN}.",
    "GENERALISM": _s(_GN),
    "SUPERVENIENCE": _s(_SV),
    "LEARNABLE": _s(_LN),
    "PATTERNS": f"If {_SV} and {_LN}, then {_PAT}.",
    "VIRTUEUNCODIFIABLE": "If every right act is what a virtuous agent would do in the "
                          "circumstances, then the perception of cases of a virtuous agent "
                          "cannot be written down as principles.",
}

HIDDEN = {
    "PATTERNISCODE": f"If {_PAT}, then {_GN}.",
}

NOTES = {
    "HOLISM": "'A feature that is a reason in one case can be no reason, or a reason the other "
              "way, in another' read as existential (some feature, some case); 'can' is read "
              "as 'in some case', not as metaphysical possibility. Wave 2: 'another' is "
              "'some case other than that case' (stated, though a case where the feature is "
              "no reason already differs from one where it is); 'is a reason in' is a copular "
              "two-place verb with its negation 'is not a reason in' (before: 'counts as a "
              "reason in'); the two options are VP coordination. The label is dropped.",
    "HOLISMPART": "Antecedent 'reasons are holistic' is the HOLISM sentence. Claim = 'the "
                  "moral facts do not follow from such principles'. The reason 'no principles "
                  "a finite mind can learn fix when a feature is a reason' is dropped: it "
                  "reaches the claim only with an unstated premise (principles from which the "
                  "moral facts follow fix when a feature is a reason).",
    "GENERALISM": "'The moral facts follow from true moral principles that a finite mind can "
                  "learn' read collectively: one learnable set of true moral principles from "
                  "which every moral fact follows (the codifiability thesis). 'can learn' "
                  "becomes the adjective 'learnable by a finite mind' (no modal in a relative "
                  "clause with an object gap).",
    "SUPERVENIENCE": "'natural properties' (plural object) is inside the verb phrase "
                     "'supervenes on natural properties'.",
    "LEARNABLE": "'We can learn moral concepts and apply them to new cases' read as every "
                 "moral concept; 'we can learn' becomes 'is learnable' (the verb 'learn' is a "
                 "that-clause verb elsewhere, one sense per entry). 'new cases' is a generic "
                 "bare plural.",
    "PATTERNS": "Antecedent = the SUPERVENIENCE and LEARNABLE sentences (the atom layer's Sv, "
                "Ln). Consequent as stated: a learnable pattern ties natural to moral "
                "properties and is a principle. See PATTERNISCODE.",
    "PATTERNISCODE": "Hidden: PATTERNS ends with 'that pattern is a principle'; the atom layer "
                     "writes Gn (GENERALISM: every moral fact follows from a learnable set of "
                     "true moral principles). The step from one pattern that ties natural to "
                     "moral properties to a code from which every moral fact follows is "
                     "unstated (it needs the natural facts as further input).",
    "VIRTUEUNCODIFIABLE": "'right acts are what a virtuous agent would do' read with "
                          "virtue's predicate ('in the circumstances'), one direction only, as "
                          "the text says. 'the virtuous agent's perception of cases' is one "
                          "name; 'cannot be written down as principles' one opaque predicate. "
                          "The atom layer writes ¬Gn; the sentence does not entail the "
                          "negation of GENERALISM without a premise linking codification of "
                          "perception to moral principles. No conflict in this cluster uses "
                          "it.",
}
