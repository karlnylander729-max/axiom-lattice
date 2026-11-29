"""Philosophy of science cluster: no-miracles vs pessimistic induction.

Mathematics imports REALISM: the indispensability argument only works if
our best science is approximately true. Run: uv run science.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Su", "Sr", "Pf", "Ie")

IBE = Axiom("IBE", "We may rely on inference to the best explanation.", "Ie",
            lambda w: w["Ie"])

REALISM = Axiom("REALISM", "Our best theories are approximately true (scientific realism).",
                "Sr", lambda w: w["Sr"])

AXIOMS = [
    Axiom("SUCCESS", "Our best science is predictively successful.", "Su",
          lambda w: w["Su"]),
    Axiom("NMA", "If we may rely on explanatory inference, success shows approximate "
                 "truth.", "Su ∧ Ie → Sr", lambda w: not (w["Su"] and w["Ie"]) or w["Sr"],
          sources="Putnam 1975",
          proof="lean/AuditScience.lean: SciMain.NMA"),
    IBE,
    Axiom("PASTFALSE", "Many successful past theories were not even approximately true.", "Pf",
          lambda w: w["Pf"],
          sources="Laudan 1981"),
    Axiom("PMI", 'If many successful past theories were not even approximately true, our best scientific theories are not approximately true either.', "Pf → ¬Sr",
          lambda w: not w["Pf"] or not w["Sr"],
          proof="lean/AuditScience.lean: SciMain.PMI"),
    REALISM,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SUCCESS": "science is not that successful",
    "NMA": "success without truth (selection: van Fraassen 1980)",
    "PASTFALSE": "selective realism: the working parts were true (Psillos 1999; Kitcher 1993; "
                 "structural realism: Worrall 1989)",
    "PMI": "the induction fails: past failures do not transfer to current theories "
           "(P. J. Lewis 2001; Magnus & Callender 2004)",
    "REALISM": "scientific anti-realism (van Fraassen 1980; Laudan 1981)",
    "IBE": "inference to the best explanation is not a rational rule (van Fraassen 1989)",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop.
CORES = {frozenset(k): v for k, v in [
    ({"IBE", "REALISM"}, "constructive empiricism (van Fraassen 1980; van Fraassen 1989)"),
    ({"REALISM"}, "scientific anti-realism (van Fraassen 1980; Laudan 1981)"),
    ({"NMA"}, "success without truth (selection: van Fraassen 1980)"),
]}

# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    # van Fraassen 1980 suspends judgement on the truth of current theories; PMI's
    # conclusion (they are not approximately true) is disbelief, which he does not hold.
    ({"IBE", "REALISM"}, {"PMI"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
