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
          sources="Putnam",
          proof="lean/AuditScience.lean: SciMain.NMA"),
    IBE,
    Axiom("PASTFALSE", "Many successful past theories were not even approximately true.", "Pf",
          lambda w: w["Pf"],
          sources="Laudan"),
    Axiom("PMI", "So current successful theories are probably not even approximately true either.", "Pf → ¬Sr",
          lambda w: not w["Pf"] or not w["Sr"],
          proof="lean/AuditScience.lean: SciMain.PMI"),
    REALISM,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SUCCESS": "science is not that successful",
    "NMA": "success without truth (van Fraassen: selection)",
    "PASTFALSE": "selective realism: the working parts were true (Psillos, Kitcher)",
    "PMI": "the induction fails: past failures do not transfer to current theories",
    "REALISM": "scientific anti-realism (van Fraassen, Laudan)",
    "IBE": "inference to the best explanation is not a rational rule (van Fraassen 1989)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
