"""Metaphilosophy cluster: methodological naturalism or non-naturalism.
Encodes the dispute over intuitions about cases: if they are evidence,
and that evidence is a priori, philosophy is not just natural science;
experimental results on how intuitions differ press the other way.

Links: a priori philosophical knowledge is a priori knowledge (atom Ap,
shared with apriori), and metaphysical naturalism supports
methodological naturalism (atom Z, the naturalism hub; that bridge is
contested).
Run: uv run metaphilosophy.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Mq", "Py", "Ia", "Vv", "Ap", "Z")

AXIOMS = [
    Axiom("METHODNATURALISM", "Philosophy uses only the methods of the natural sciences, and is "
          "continuous with them (methodological naturalism).", "Mq", lambda w: w["Mq"],
          sources="Quine 1969; Kornblith 2002"),
    Axiom("NATURALEMPIRICAL", "If so, no philosophical knowledge is a priori.", "Mq → ¬Py",
          lambda w: not w["Mq"] or not w["Py"],
          sources="Quine 1969",
          proof="lean/AuditScience.lean: SciMain.NATURALEMPIRICAL"),
    Axiom("INTUITIONEVIDENCE", "Intuitions about cases are evidence in philosophy.", "Ia",
          lambda w: w["Ia"],
          sources="Bealer 1998; Sosa 2007"),
    Axiom("INTUITIONAPRIORI", "If so, some philosophical knowledge is a priori: intuitions are "
          "intellectual seemings, not perceptual experiences.", "Ia → Py",
          lambda w: not w["Ia"] or w["Py"],
          sources="Bealer 1998; BonJour 1998; denied by Williamson 2007",
          proof="lean/AuditScience.lean: SciMain.INTUITIONAPRIORI"),
    Axiom("VARIATION", "Intuitions about cases differ between cultures and with the order in which "
          "the cases are given, though neither makes a difference to which answer is true.", "Vv",
          lambda w: w["Vv"],
          sources="Weinberg, Nichols & Stich 2001; Swain, Alexander & Weinberg 2008; "
                  "contested: Machery et al. 2017"),
    Axiom("VARIATIONDEFEATS", "Judgments that differ with factors irrelevant to their truth are "
          "not evidence.", "Vv → ¬Ia", lambda w: not w["Vv"] or not w["Ia"],
          sources="Weinberg 2007",
          proof="lean/AuditScience.lean: SciMain.VARIATIONDEFEATS"),
    Axiom("PHILAPRIORI", "If some philosophical knowledge is a priori, we have some a priori "
          "knowledge.", "Py → Ap", lambda w: not w["Py"] or w["Ap"],
          proof="lean/Reasons.lean: APriori.PHILAPRIORI"),
    Axiom("NATMETHOD", "If only natural facts exist, philosophy uses only the methods of the "
          "natural sciences: there is nothing else for a priori methods to discover.", "¬Z → Mq",
          lambda w: w["Z"] or w["Mq"],
          sources="Quine 1969; contested",
          proof="lean/AuditScience.lean: SciMain.NATMETHOD"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "METHODNATURALISM": "methodological non-naturalism: philosophy has its own a priori method "
                        "(Bealer 1998; BonJour 1998)",
    "NATURALEMPIRICAL": "naturalism with a priori knowledge",
    "INTUITIONEVIDENCE": "intuitions are not evidence (restrictionism: Alexander & Weinberg "
                         "2007; Machery 2017)",
    "INTUITIONAPRIORI": "intuitions are evidence but not a priori: philosophy uses ordinary "
                        "judgment (Williamson 2007)",
    "VARIATION": "intuitions about cases are stable across cultures (Nagel 2012; Nagel, "
                 "San Juan & Mar 2013; cf. Machery et al. 2017)",
    "VARIATIONDEFEATS": "variation does not defeat intuitions: reflection or expertise corrects "
                        "them (Williamson 2011)",
    "PHILAPRIORI": "a priori philosophy without a priori knowledge",
    "NATMETHOD": "metaphysical naturalism with its own a priori method in philosophy",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop: philosophy's method, then intuition variation.
CORES = {frozenset(k): v for k, v in [
    ({"INTUITIONAPRIORI"}, "anti-exceptionalism about philosophy (Williamson 2007)"),
    ({"METHODNATURALISM"}, LABELS[frozenset({"METHODNATURALISM"})]),
    ({"NATURALEMPIRICAL"}, "naturalism with a priori knowledge (Goldman 1999; Rey 1998)"),
    ({"VARIATION"}, "intuitions about cases are stable across cultures (Nagel 2012; "
                   "cf. Machery et al. 2017)"),
    ({"VARIATIONDEFEATS"}, "the expertise defence (Williamson 2011; Ludwig 2007)"),
]}
# Williamson 2007 defends armchair method, so anti-exceptionalism also rejects methodological
# naturalism (consistent to keep, but not his view).
REJECTS = {frozenset({"INTUITIONAPRIORI"}): frozenset({"METHODNATURALISM"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
