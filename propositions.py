"""Propositions cluster: do propositions exist, and what are they? Encodes
the survey answers (sets of worlds, structured, simple, acts, nonexistent)
as rival kinds, each facing its classic objection: hyperintensionality,
the unity of the proposition, learnability, and truth-aptness; plus the
argument from quantified belief for their existence.

No shared atoms. Run: uv run propositions.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Qi", "Po", "Wz", "Sn", "Uq", "Aj", "Hi", "Ux", "Lg", "Ta")

AXIOMS = [
    Axiom("QUANTIFIEDBELIEF", "From 'she believes everything he says' and 'he says that snow is "
          "white' it follows that she believes that snow is white.", "Qi", lambda w: w["Qi"],
          sources="Schiffer 2003"),
    Axiom("PROPOSITIONSEXIST", "That inference holds only if 'that snow is white' names a thing "
          "that is said and believed: a proposition.", "Qi → Po",
          lambda w: not w["Qi"] or w["Po"],
          sources="Schiffer 2003; denied by Prior 1971",
          proof="lean/AuditLanguage.lean: LangProp.PROPOSITIONSEXIST"),
    Axiom("PROPOSITIONKINDS", "If propositions exist, they are sets of possible worlds, "
          "structured abstract objects, abstract objects with no parts, or types of acts.",
          "Po → Wz ∨ Sn ∨ Uq ∨ Aj",
          lambda w: not w["Po"] or w["Wz"] or w["Sn"] or w["Uq"] or w["Aj"],
          proof="lean/AuditLanguage.lean: LangProp.PROPOSITIONKINDS"),
    Axiom("HYPERINTENSIONAL", "One can believe one necessary truth without believing every "
          "other.", "Hi", lambda w: w["Hi"],
          sources="Soames 1987"),
    Axiom("COARSEWORLDS", "If propositions are sets of worlds, all necessary truths are one "
          "proposition, the set of all worlds, so whoever believes one believes them all.",
          "Wz → ¬Hi", lambda w: not w["Wz"] or not w["Hi"],
          sources="Stalnaker 1984",
          proof="lean/Logic.lean: Coarse.COARSEWORLDS"),
    Axiom("UNITY", "No structure of meanings, such as an ordered list, represents anything as "
          "being some way by its nature alone.", "Ux", lambda w: w["Ux"],
          sources="King 2007; Soames 2010"),
    Axiom("STRUCTUREUNITY", "If propositions are structured abstract objects, their structure "
          "alone makes them represent, since a proposition is true or false by its nature.",
          "Sn → ¬Ux", lambda w: not w["Sn"] or not w["Ux"],
          proof="lean/AuditLanguage.lean: LangProp.STRUCTUREUNITY"),
    Axiom("LEARNABILITY", "We can understand infinitely many propositions only because they are "
          "built from parts we understand.", "Lg", lambda w: w["Lg"],
          sources="Davidson 1965"),
    Axiom("SIMPLEUNLEARNABLE", "If propositions have no parts, that explanation fails.",
          "Uq → ¬Lg", lambda w: not w["Uq"] or not w["Lg"],
          proof="lean/AuditLanguage.lean: LangProp.SIMPLEUNLEARNABLE"),
    Axiom("ACTSNOTTRUE", "Acts and types of acts are not the kind of thing that is true or "
          "false.", "Ta", lambda w: w["Ta"]),
    Axiom("ACTTRUTH", "If propositions are types of acts, some types of acts are true or false.",
          "Aj → ¬Ta", lambda w: not w["Aj"] or not w["Ta"],
          proof="lean/Logic.lean: ActTypes.ACTTRUTH"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "QUANTIFIEDBELIEF": "nonexistent: the inference is not valid as it stands",
    "PROPOSITIONSEXIST": "nonexistent: that-clauses do not name things (Prior 1971)",
    "PROPOSITIONKINDS": "propositions of some other kind",
    "HYPERINTENSIONAL": "sets of possible worlds: to believe one necessary truth is to believe "
                        "all (Lewis 1986)",
    "COARSEWORLDS": "sets of possible worlds, with finer belief carried by sentences "
                    "(Stalnaker 1984)",
    "UNITY": "structured: the structure represents by itself (Russell 1903; Salmon 1986)",
    "STRUCTUREUNITY": "structured: the structure represents through our use of it (King 2007)",
    "LEARNABILITY": "simple: understanding infinitely many does not need parts",
    "SIMPLEUNLEARNABLE": "simple: sentences, not propositions, carry the structure we learn "
                         "(Merricks 2015)",
    "ACTSNOTTRUE": "acts: types of predication are true or false (Soames 2010; Hanks 2015)",
    "ACTTRUTH": "acts, which are true or false only in a derived sense",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
