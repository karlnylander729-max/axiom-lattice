"""Distributive justice cluster: Rawls's natural lottery vs desert, and
Nozick's Wilt Chamberlain argument against patterns.

Shares atom De (basic desert) with punishment, which links desert back to
free will, and VEIL (atom Vi) with the veil cluster. Two senses of "pattern"
are kept apart: a pattern of what people hold (Pp, Nozick's target) and
principles that govern the basic structure of society (Bj, Rawls's reply).
Run: uv run justice.py
"""
import veil
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

VEIL = next(a for a in veil.AXIOMS if a.id == "VEIL")

ATOMS = atoms("Dd", "Dt", "De", "Pp", "Li", "In", "Vi", "Bj")

AXIOMS = [
    Axiom("MERIT", "People deserve their market income.", "Dd", lambda w: w["Dd"]),
    Axiom("BASES", "Deserving X needs deserving the bases of X.", "Dd → Dt",
          lambda w: not w["Dd"] or w["Dt"],
          sources="Rawls 1971, as reconstructed by Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.BASES"),
    Axiom("LOTTERY", "No one deserves their natural talents.", "¬Dt",
          lambda w: not w["Dt"],
          sources="Rawls 1971"),
    Axiom("INCOMEDESERT", 'If people deserve their market income, basic desert exists.', "Dd → De",
          lambda w: not w["Dd"] or w["De"],
          proof="lean/AuditSocial.lean: Justice.INCOMEDESERT"),
    Axiom("PATTERNED", "Justice needs what people hold to fit a pattern of distribution.", "Pp",
          lambda w: w["Pp"]),
    Axiom("LIBERTY", "People may freely transfer what they justly hold.", "Li",
          lambda w: w["Li"]),
    Axiom("LIBERTYUPSETS", "If justice needs what people hold to fit a pattern of distribution and people may freely transfer what they justly possess, keeping the pattern needs continual interference with what people hold and transfer.", "Pp ∧ Li → In",
          lambda w: not (w["Pp"] and w["Li"]) or w["In"],
          sources="Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.LIBERTYUPSETS"),
    Axiom("NOINTERFERE", "Either justice does not need what people hold to fit a pattern of distribution, or keeping the pattern does not need continual interference with what people hold and transfer.", "¬(Pp ∧ In)",
          lambda w: not (w["Pp"] and w["In"])),
    Axiom("VEILSTRUCTURE", "If the principles of justice are those chosen behind the veil, they "
          "govern the basic structure of society.", "Vi → Bj",
          lambda w: not w["Vi"] or w["Bj"],
          sources="Rawls 1971",
          proof="lean/AuditSocial.lean: Justice.VEILSTRUCTURE"),
    Axiom("STRUCTUREPATTERN", "If the principles of justice govern the basic structure of society, "
          "justice needs what people hold to fit a pattern of distribution.", "Bj → Pp",
          lambda w: not w["Bj"] or w["Pp"],
          sources="Nozick 1974, reading Rawls",
          proof="lean/AuditSocial.lean: Justice.STRUCTUREPATTERN"),
    VEIL,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MERIT": "income is not a matter of desert",
    "BASES": "desert need not go all the way down (Nozick 1974)",
    "LOTTERY": "talents are deserved",
    "INCOMEDESERT": "pre-institutional but non-basic desert",
    "PATTERNED": "justice needs no pattern of what people hold",
    "LIBERTY": "transfers are not simply free (Cohen 1995)",
    "LIBERTYUPSETS": "patterns kept without continual interference",
    "NOINTERFERE": "interference for justice is acceptable",
    "VEILSTRUCTURE": "the principles chosen behind the veil do not govern the basic structure",
    "STRUCTUREPATTERN": "principles for the basic structure need no pattern of what people hold",
    "VEIL": "justice is not what the veil chooses",
}.items()}
# Exact names for known views (namer prefers the largest matching key).
LABELS |= {frozenset(k): v for k, v in [
    ({"MERIT", "PATTERNED", "STRUCTUREPATTERN"}, "justice as fairness: undeserved income, "
     "principles for the basic structure, not a pattern of holdings (Rawls 1971, 1993)"),
    ({"MERIT", "PATTERNED", "VEIL"}, "entitlement theory (Nozick 1974)"),
]}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"MERIT", "PATTERNED", "STRUCTUREPATTERN"}, "justice as fairness: undeserved income, "
     "principles for the basic structure, not a pattern of holdings (Rawls 1971, 1993)"),
    ({"MERIT", "PATTERNED", "VEIL"}, "entitlement theory (Nozick 1974)"),
    ({"PATTERNED", "VEIL"}, "entitlement theory (Nozick 1974)"),
    ({"BASES"}, "desert need not go all the way down (Nozick 1974)"),
    ({"BASES", "NOINTERFERE"}, "desert-based justice: income can be deserved without deserving "
     "one's talents, and keeping a desert pattern justifies interference (Sher 1987; Miller 1999)"),
    ({"MERIT"}, "legitimate expectations, not desert (Rawls 1971)"),
    ({"LIBERTY"}, "transfers are not simply free (Cohen 1995)"),
    ({"PATTERNED", "STRUCTUREPATTERN"}, "background procedural justice: principles for the basic "
     "structure need no pattern of holdings (Rawls 1993)"),
    ({"MERIT", "NOINTERFERE"}, "the egalitarian reply: keeping a pattern needs interference, and "
                               "the interference is justified (Cohen 1977)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
