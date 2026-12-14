"""Atlas English for the reference cluster."""
from cnl.lexicon import N, A, AP, PN, V2, add

N("name"); N("description"); N("causal-historical chain"); N("thought content")
A("directly referential"); A("informative")
PN("Aristotle"); PN("Alexander"); PN("the environment")
PN("the name Aristotle"); PN("the description the teacher of Alexander")
V2(("mean", "meant", "meant"), "the same as"); V2(("teach", "taught", "taught"))
V2("refer", "by"); V2("depend", "on")
add("be associated with", "V2", 'v2be "associated with"')

_DS = ("every name means the same as some description that is associated with "
       "that name")
_NOTDS = ("not every name means the same as some description that is associated with "
          "that name")
_CT = "every name refers by some causal-historical chain"
_MI = "every name is directly referential"
_ARI = "the name Aristotle means the same as the description the teacher of Alexander"

CLAIMS = {
    "DESCRIPT": _DS[0].upper() + _DS[1:] + ".",
    "MODALARG": f"If {_ARI}, then it is necessary that it was the case that Aristotle "
                "teaches Alexander.",
    "MODALINTUIT": "It is possible that it has always been the case that Aristotle does not "
                   "teach Alexander.",
    "CAUSALREF": f"If {_NOTDS}, then {_CT}.",
    "CAUSALEXT": f"If {_CT}, then thought contents depend on the environment.",
    "CAUSALMEANING": f"If {_CT}, then {_MI}.",
    "INFORMATIVE": "The statement that Hesperus is Phosphorus is informative and the "
                   "statement that Hesperus is Hesperus is not informative.",
    "MEANINGNOINFO": f"If {_MI}, then either the statement that Hesperus is Phosphorus is not "
                     "informative or the statement that Hesperus is Hesperus is informative.",
}

HIDDEN = {
    "ARISTOTLEDESC": f"If {_DS}, then {_ARI}.",
}

NOTES = {
    "DESCRIPT": "'A name' is read as every name (descriptivism is a general thesis). 'a "
                "description its speakers associate with it' becomes 'some description "
                "that is associated with that name': the two-place 'is associated with' "
                "leaves the speakers implicit (no relational noun 'speaker of').",
    "ARISTOTLEDESC": "Hidden: MODALARG is about one name, DESCRIPT about every name. The atom "
                     "layer (Ds -> ¬Md) assumes the descriptivist's description for "
                     "'Aristotle' is 'the teacher of Alexander'. Kripke's argument "
                     "generalizes to any such description; the atoms state only this case.",
    "MODALARG": "Quotation is not in the grammar: 'Aristotle' (the name) and 'the teacher of "
                "Alexander' (the description) are opaque proper names. 'could not have "
                "failed to teach' becomes necessity over the past: 'it is necessary that it "
                "was the case that Aristotle teaches Alexander'. The subjunctive 'meant' is "
                "read as a plain conditional.",
    "MODALINTUIT": "'might not have taught' is possibility of 'never taught': 'it has always "
                   "been the case that ... does not teach' is the dual of 'it was the case "
                   "that ... teaches', so the conflict with MODALARG holds by modal and "
                   "tense duality.",
    "CAUSALREF": "'If not by descriptions' is the negation of DESCRIPT; 'names refer by "
                 "causal-historical chains' is read as every name.",
    "CAUSALEXT": "The consequent is EXTERNALISM's sentence (language cluster), a bare-plural "
                 "generic.",
    "CAUSALMEANING": "'a name's meaning is just its referent' becomes 'every name is directly "
                     "referential' (the name contributes only its referent).",
    "MEANINGNOINFO": "'cannot differ in informativeness' is a biconditional; only the "
                     "direction 'if the first is informative, so is the second' is written "
                     "(no biconditional or disjunction under 'both' in the grammar). The "
                     "label 'puzzle of informative identity' is dropped. With Fregean names "
                     "(default) the two statements are distinct contents, so INFORMATIVE is "
                     "consistent alone; this claim carries the Millian step.",
}
