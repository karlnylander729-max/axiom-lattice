"""Atlas English for the survival cluster."""
from cnl.lexicon import N, A, AP, PN, add

N("person", "people"); N("later person", "later people"); N("animal"); N("thing")
N("computer emulation of a human brain", "computer emulations of a human brain")
A("digital"); N("computer")
A("human"); A("conscious")
AP("conscious by running the right program")
PN("we", plural=True)

add("be psychologically continuous with", "V2", 'v2be "psychologically continuous with"')
add("be a teletransporter replica of", "V2", 'v2be ("a" ++ "teletransporter" ++ "replica" ++ "of")')
add("be a destructive upload of", "V2", 'v2be ("a" ++ "destructive" ++ "upload" ++ "of")')
add("be a gradual upload of", "V2", 'v2be ("a" ++ "gradual" ++ "upload" ++ "of")')

_PS = ("it is necessary that every later person that is psychologically continuous with "
       "some person is identical to that person")
_TU = ("it is necessary that every person is such that every later person that is a "
       "teletransporter replica of that person is psychologically continuous with that person")
_TV = ("it is necessary that every person is such that every later person that is a "
       "teletransporter replica of that person is identical to that person")
_NOTV = ("it is necessary that every person is such that no later person that is a "
         "teletransporter replica of that person is identical to that person")
_ANTV = ("it is necessary that every person that is a human animal is such that no later "
         "person that is a teletransporter replica of that person is identical to that person")
_UK = "it is necessary that every computer emulation of a human brain is conscious"
_UE = ("it is necessary that every person is such that every thing that is a destructive "
       "upload of that person is identical to that person")
_UG = ("it is necessary that every person is such that every thing that is a gradual upload "
       "of that person is identical to that person")
_ANUG = ("it is necessary that every person that is a human animal is such that no thing that "
         "is a gradual upload of that person is identical to that person")
_KD = "it is possible that some digital computer is conscious by running the right program"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "REPLICACONTINUOUS": _s(_TU),
    "TELEPSYCH": f"If {_PS} and {_TU}, then {_TV}.",
    "DUPLICATION": _s(_NOTV),
    "ANIMALTELE": f"If we are human animals, then {_ANTV}.",
    "UPLOADCONSCIOUS": _s(_UK),
    "UPLOADPSYCH": f"If {_PS} and {_UK}, then {_UE}.",
    "UPLOADTELE": f"If {_UE}, then {_TV}.",
    "GRADUAL": f"If {_UK}, then {_UG}.",
    "SAMEEND": f"If {_UG}, then {_UE}.",
    "ANIMALUPLOAD": f"If we are human animals, then {_ANUG}.",
    "EMULATIONDIGITAL": f"If {_UK}, then {_KD}.",
}

HIDDEN = {
    "REPLICAPOSSIBLE": "It is possible that some later person is a teletransporter replica of "
                       "some person that is a human animal.",
    "UPLOADPOSSIBLE": "It is possible that some thing is a gradual upload of some person that "
                      "is a human animal.",
}

NOTES = {
    "SCENARIOS": "Teletransportation and uploading are hypothetical cases, so each is read "
                 "under necessity over every person and every replica or upload of that "
                 "person. 'teletransporter replica of', 'destructive upload of' and 'gradual "
                 "upload of' are opaque copular relations (the replica that a teletransporter "
                 "builds from new cells; the upload that scans and destroys the brain; the "
                 "upload in which computer parts replace the neurons one at a time). 'x "
                 "survives' is written as the atom gloss: the replica or upload is identical "
                 "to the person (identity cluster wording).",
    "REPLICACONTINUOUS": "'The replica ... the person scanned' becomes every replica of every "
                         "person, under necessity. The replica is a 'later person', the "
                         "identity cluster's noun, so PSYCH applies to it.",
    "TELEPSYCH": "True by form alone, correctly: with the replica as a later person, PSYCH "
                 "and REPLICACONTINUOUS entail survival. So the conflicts with TELEPSYCH "
                 "also hold without it (the two NEW conflicts below).",
    "NEWCONFLICT": "NEW [DUPLICATION, PSYCH, REPLICACONTINUOUS] and [ANIMAL, ANIMALTELE, "
                   "PSYCH, REPLICACONTINUOUS] (+ REPLICAPOSSIBLE) are the atom conflicts "
                   "without TELEPSYCH, which is a theorem here. Real.",
    "DUPLICATION": "The claim is the conclusion 'the replica is never the original'. The "
                   "duplication reasoning (only x and y; a rival cannot matter) is dropped: "
                   "'whether ... cannot depend on whether' has no form in the grammar. "
                   "'never' becomes necessity with 'no'.",
    "ANIMALTELE": "'teletransportation ends us' is generalized from 'us' to every person that "
                  "is a human animal: the grammar has no anaphor to 'we' inside a quantifier. "
                  "The reason 'the animal is destroyed' is dropped.",
    "UPLOADCONSCIOUS": "'would be conscious' becomes necessity over every computer emulation "
                       "of a human brain (one opaque noun).",
    "UPLOADPSYCH": "'survives uploading that destroys the brain' becomes: every destructive "
                   "upload of that person is identical to that person.",
    "UPLOADTELE": "The claim is the conditional 'whoever survives destructive uploading "
                  "survives teletransportation'. The kind identity 'uploading is "
                  "teletransportation into a computer' (the reason) is dropped.",
    "GRADUAL": "The reason 'no single step ends the person' is dropped: it is a sorites over "
               "steps and needs sequences.",
    "SAMEEND": "The reason 'both end with the same kind of computer state' is dropped.",
    "ANIMALUPLOAD": "As ANIMALTELE. The reason 'a computer is no animal' is dropped.",
    "EMULATIONDIGITAL": "The claim is the conditional; 'an emulation runs on a possible "
                        "digital computer' is its reason and is dropped. 'some possible "
                        "digital computer is conscious by running the right program' uses the "
                        "conscious_beings wording (atom Kd).",
    "REPLICAPOSSIBLE": "Hidden: survival under necessity ('every replica is identical') and "
                       "non-survival under necessity ('no replica is identical') conflict "
                       "only if some replica is possible. The atom layer takes the case as "
                       "given. Stated for a human animal, so it also serves ANIMALTELE.",
    "UPLOADPOSSIBLE": "Hidden: the same for gradual uploading of a human animal (needed for "
                      "the ANIMALUPLOAD conflicts).",
}
