"""Atlas English for the propositions cluster."""
from cnl.lexicon import N, A, PN, V1, V2, V1modal, VS, add

# "act" is already a verb (V1 "act"); the noun gets its own slug, same surface.
add("act noun", "N", 'noun (mkN "act")')
N("proposition"); N("person", "people"); N("object"); N("part"); N("act type")
N("set of possible worlds", "sets of possible worlds"); N("necessary truth")
N("structure of meanings", "structures of meanings")
A("abstract"); A("structured"); A("true"); A("false"); A("valid"); A("white")
PN("the quantified belief inference"); PN("snow"); PN("the set of all possible worlds")
VS("believe")
V2("understand")
add("be built from", "V2", 'v2be "built from"')
V1("represent", "by nature alone")
V1modal("can", "cannot", "understand infinitely many propositions")

_PO = "some proposition exists"
_WZ = "every proposition is a set of possible worlds"
_SN = "every proposition is a structured abstract object"
_UQ = ("every proposition is such that both that proposition is an abstract object and "
       "that proposition has no part")
_AJ = "every proposition is an act type"
_BUILT = "every proposition is built from some part that we understand"
_BEL = "that person believes that that necessary truth is true"
_NOTBEL = "that person does not believe that that necessary truth is true"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "QUANTIFIEDBELIEF": "The quantified belief inference is valid.",
    "PROPOSITIONSEXIST": "The quantified belief inference is valid only if both the statement "
                         "that snow is white is a proposition and the statement that snow is "
                         "white exists.",
    "PROPOSITIONKINDS": f"If {_PO}, then either {_WZ} or it is true that either {_SN} or it is "
                        f"true that either {_UQ} or {_AJ}.",
    "HYPERINTENSIONAL": "It is possible that some person is such that both some necessary truth "
                        f"is such that {_BEL} and some necessary truth is such that {_NOTBEL}.",
    "COARSEWORLDS": f"If {_WZ}, then it is necessary that every person is such that if some "
                    f"necessary truth is such that {_BEL}, then every necessary truth is such "
                    f"that {_BEL}.",
    "UNITY": "No structure of meanings represents by nature alone.",
    "STRUCTUREUNITY": f"If {_SN}, then every proposition represents by nature alone.",
    "LEARNABILITY": f"Because {_BUILT}, we can understand infinitely many propositions.",
    "SIMPLEUNLEARNABLE": f"If {_UQ}, then not {_BUILT}.",
    "ACTSNOTTRUE": "No act is true and no act is false and no act type is true and no act type "
                   "is false.",
    "ACTTRUTH": f"If {_AJ}, then some act type is such that either that act type is true or "
                "that act type is false.",
}

ARGUMENTS = {
    "COARSEWORLDS": [
        f"If {_WZ}, then it is necessary that every necessary truth is the set of all "
        "possible worlds.",
        "So, " + CLAIMS["COARSEWORLDS"][0].lower() + CLAIMS["COARSEWORLDS"][1:],
    ],
}

HIDDEN = {
    "STRUCTUREDISMEANINGS": "Every proposition that is a structured abstract object is a "
                            "structure of meanings.",
}

PACKS = ("TRUTH",)

NOTES = {
    "PACKS": "TRUTH: PROPOSITIONKINDS nests its four-way 'or' as 'it is true that either ...' "
             "(binary 'either' only).",
    "QUANTIFIEDBELIEF": "The inference is a name. Stating it needs 'believes every thing that "
                        "Bob says' (believe and say with a noun-phrase object) in one "
                        "predicate with 'believes that ...'. 'believe' is only VS here; a V2 "
                        "sense would clash with the VS slug (only 'know' is SHARED).",
    "PROPOSITIONSEXIST": "'names a thing that is said and believed: a proposition' becomes: "
                         "the statement that snow is white is a proposition and exists. Lost: "
                         "'said and believed' (say/believe with a noun-phrase object).",
    "PROPOSITIONKINDS": "'abstract objects with no parts' becomes 'an abstract object and has "
                        "no part'; 'types of acts' is 'act type'.",
    "HYPERINTENSIONAL": "'One can' becomes 'it is possible that some person'. 'believe a "
                        "truth' becomes 'believes that that truth is true' (de re, semantic "
                        "ascent): 'believe' has no noun-phrase object. 'every other' needs no "
                        "'other': a truth one does not believe is not one believed.",
    "COARSEWORLDS": "The reason ('all necessary truths are one proposition, the set of all "
                    "worlds') is the premise of the COARSEWORLDS argument (proved by "
                    "substitution of identicals). Read as necessary, as HYPERINTENSIONAL is a "
                    "possibility.",
    "UNITY": "The example 'an ordered list' is dropped. 'represents anything as being some way "
             "by its nature alone' is the opaque predicate 'represents by nature alone'.",
    "STRUCTUREUNITY": "'their structure alone makes them represent' becomes 'represents by "
                      "nature alone', following the reason ('true or false by its nature'), "
                      "which is dropped. See STRUCTUREDISMEANINGS.",
    "STRUCTUREDISMEANINGS": "Hidden: UNITY speaks of structures of meanings, STRUCTUREUNITY of "
                            "structured abstract objects; the atom layer identifies them. "
                            "Without it the conflict is not proved (prover timeout).",
    "LEARNABILITY": "'only because' becomes 'because' (factive): 'only' is lost. 'infinitely "
                    "many' is inside the opaque modal predicate.",
    "SIMPLEUNLEARNABLE": "'that explanation fails' becomes the denial of its explanans (every "
                         "proposition is built from parts we understand).",
    "ACTSNOTTRUE": "'not the kind of thing that is true or false' becomes 'no act is true and "
                   "no act is false' (and the same for act types); the category reading "
                   "(necessity) is not added.",
}
