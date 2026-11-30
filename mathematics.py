"""Philosophy of mathematics cluster: Benacerraf's dilemma and indispensability.

Shares NATONLY (atom Z) with mind, metaethics, theology and epistemology.
Run: uv run mathematics.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from science import REALISM
from report import namer, report_cluster

ATOMS = atoms("Ao", "Tm", "Km", "Ix", "Sr", "Z")

AXIOMS = [
    Axiom("MATHKNOW", "We know some mathematics.", "Km", lambda w: w["Km"]),
    Axiom("FACTIVE", "Mathematical knowledge needs mathematical truth.", "Km → Tm",
          lambda w: not w["Km"] or w["Tm"],
          proof="lean/Logic.lean: Math.FACTIVE"),
    Axiom("SEMUNIF", "Mathematical truth needs abstract objects.",
          "Tm → Ao", lambda w: not w["Tm"] or w["Ao"],
          sources="Benacerraf 1973",
          proof="lean/AuditScience.lean: SciMain.SEMUNIF"),
    Axiom("CAUSALK", 'Mathematical knowledge, literal mathematical truth and abstract mathematical objects cannot all hold: we cannot know literal truths about abstract objects.', "¬(Km ∧ Tm ∧ Ao)",
          lambda w: not (w["Km"] and w["Tm"] and w["Ao"]),
          sources="Benacerraf 1973",
          proof="lean/AuditScience.lean: SciMain.CAUSALK"),
    Axiom("INDISP", "Mathematics is indispensable to science.", "Ix", lambda w: w["Ix"]),
    Axiom("INDISPEXIST", "If mathematics is indispensable to our best science and that science "
          "is approximately true, abstract mathematical objects exist.",
          "Ix ∧ Sr → Ao", lambda w: not (w["Ix"] and w["Sr"]) or w["Ao"],
          sources="Quine 1948; Putnam 1971",
          proof="lean/AuditScience.lean: SciMain.INDISPEXIST"),
    REALISM,
    Axiom("ABSNAT", "If abstract objects exist, they are not natural.", "Ao → Z",
          lambda w: not w["Ao"] or w["Z"],
          proof="lean/AuditScience.lean: SciMain.ABSNAT"),
    NATONLY,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MATHKNOW": "no mathematical knowledge",
    "FACTIVE": "knowledge without truth",
    "SEMUNIF": "truth without objects (modal structuralism: Hellman)",
    "CAUSALK": "knowledge without causal contact (platonism: Gödel, Katz)",
    "INDISP": "mathematics is dispensable (Field 1980)",
    "INDISPEXIST": "indispensability does not show existence (Maddy 1992; Sober 1993)",
    "ABSNAT": "naturalized platonism (Quine 1960; Quine 1981; Putnam 1971; Maddy 1990)",
    "NATONLY": "non-naturalist",
    "REALISM": "scientific anti-realism blocks indispensability (van Fraassen)",
}.items()}
LABELS[frozenset({"MATHKNOW", "INDISP"})] = ("fictionalism: no mathematical knowledge, and "
                                             "mathematics is dispensable (Field 1980)")
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop: knowledge and truth, then indispensability.
CORES = {frozenset(k): v for k, v in [
    ({"CAUSALK", "NATONLY"}, "platonism (Gödel 1947; Katz 1998)"),
    ({"CAUSALK", "ABSNAT"}, "naturalized platonism (Quine 1960; Quine 1981; Putnam 1971; Maddy 1990)"),
    ({"MATHKNOW", "INDISP"}, "fictionalism: no mathematical knowledge, and mathematics is dispensable (Field 1980)"),
    ({"MATHKNOW", "INDISPEXIST"}, "easy-road fictionalism (Balaguer 1998; Yablo 2005)"),
    ({"SEMUNIF"}, "modal structuralism (Hellman 1989)"),
    ({"INDISP"}, "mathematics is dispensable (Field 1980)"),
    ({"INDISPEXIST"}, "indispensability does not show existence (Maddy 1992; Sober 1993)"),
    ({"REALISM"}, "scientific anti-realism (van Fraassen 1980)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
