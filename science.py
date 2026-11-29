"""Philosophy of science cluster: no-miracles vs pessimistic induction.

Two forms of the pessimistic induction: PMI concludes disbelief (our best
theories are not approximately true), PMIREASON only that we lack good
reason to believe them (Qb). Structural realism: NMASTRUCT gives truth about
structure (Qs); STRUCTURECONTENT (Qs → Sr) is the objection that structure
cannot be split from content, which structural realists reject.

Mathematics imports REALISM: the indispensability argument only works if
our best science is approximately true. Run: uv run science.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Su", "Sr", "Pf", "Ie", "Qs", "Qb")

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
    Axiom("NMASTRUCT", "If our best science is predictively successful and we may rely on "
          "explanatory inference, our best theories are approximately true about structure: the "
          "mathematical relations they state.", "Su ∧ Ie → Qs", lambda w: not (w["Su"] and w["Ie"]) or w["Qs"],
          sources="Worrall 1989",
          proof="lean/AuditScience.lean: SciMain.NMASTRUCT"),
    Axiom("STRUCTURECONTENT", "If our best theories are approximately true about structure, they "
          "are approximately true: structure cannot be split from content.", "Qs → Sr",
          lambda w: not w["Qs"] or w["Sr"],
          sources="Psillos 1995; Psillos 1999",
          proof="lean/AuditScience.lean: SciMain.STRUCTURECONTENT"),
    Axiom("REASONTOBELIEVE", "We have good reason to believe that our best theories are "
          "approximately true.", "Qb", lambda w: w["Qb"],
          sources="Psillos 1999"),
    Axiom("PMIREASON", "If many successful past theories were not even approximately true, we "
          "have no good reason to believe that our best theories are approximately true.",
          "Pf → ¬Qb", lambda w: not w["Pf"] or not w["Qb"],
          sources="Laudan 1981",
          proof="lean/AuditScience.lean: SciMain.PMIREASON"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SUCCESS": "science is not that successful",
    "NMA": "success without truth (selection: van Fraassen 1980)",
    "PASTFALSE": "selective realism: the working parts were true (Psillos 1999; Kitcher 1993)",
    "PMI": "the induction fails",
    "REALISM": "scientific anti-realism (van Fraassen 1980; Laudan 1981)",
    "IBE": "inference to the best explanation is not a rational rule (van Fraassen 1989)",
    "NMASTRUCT": "success does not show structural truth",
    "STRUCTURECONTENT": "structure can be split from content",
    "REASONTOBELIEVE": "no good reason to believe our best theories approximately true",
    "PMIREASON": "past failures leave the reason to believe intact",
}.items()} | {
    # Both forms of the induction fail (base-rate fallacy).
    frozenset({"PMI", "PMIREASON"}): "the induction fails: past failures do not transfer to "
                                     "current theories (P. J. Lewis 2001; Magnus & Callender 2004)",
}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop.
# Structural realism keeps the no-miracles argument for structure and the step from
# past failures to current theories (as stated, about full content).
CORES = {frozenset(k): v for k, v in [
    ({"IBE", "REALISM", "REASONTOBELIEVE"}, "constructive empiricism (van Fraassen 1980; "
                                            "van Fraassen 1989)"),
    ({"NMA", "REALISM", "REASONTOBELIEVE", "STRUCTURECONTENT"},
     "structural realism: our best theories are approximately true about structure "
     "(Worrall 1989)"),
    ({"REALISM", "REASONTOBELIEVE"}, "scientific anti-realism (van Fraassen 1980; Laudan 1981)"),
    ({"NMA", "NMASTRUCT"}, "success without truth (selection: van Fraassen 1980)"),
]}

# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    # van Fraassen 1980 suspends judgement on the truth of current theories; PMI's
    # conclusion (they are not approximately true) is disbelief, which he does not hold.
    ({"IBE", "REALISM", "REASONTOBELIEVE"}, {"PMI"}),
    # Worrall 1989 takes the pessimistic induction as a reason not to believe what theories say
    # beyond structure (PMIREASON), not as showing that they are false (PMI).
    ({"NMA", "REALISM", "REASONTOBELIEVE", "STRUCTURECONTENT"}, {"PMI"}),
]}
# Claims the holders of a named view leave open (neither accept nor deny): both views suspend
# judgement on whether our best theories are approximately true as a whole.
SUSPENDS = {frozenset(k): frozenset(v) for k, v in [
    ({"IBE", "REALISM", "REASONTOBELIEVE"}, {"REALISM"}),
    ({"NMA", "REALISM", "REASONTOBELIEVE", "STRUCTURECONTENT"}, {"REALISM"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
