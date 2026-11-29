"""Distributive justice cluster: Rawls's natural lottery vs desert, and
Nozick's Wilt Chamberlain argument against patterns.

Shares atom De (basic desert) with punishment, which links desert back to
free will, and VEIL (atom Vi) with the veil cluster. Run: uv run justice.py
"""
import veil
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

VEIL = next(a for a in veil.AXIOMS if a.id == "VEIL")

ATOMS = atoms("Dd", "Dt", "De", "Pp", "Li", "In", "Vi")

AXIOMS = [
    Axiom("MERIT", "People deserve their market income.", "Dd", lambda w: w["Dd"]),
    Axiom("BASES", "Deserving X needs deserving the bases of X.", "Dd → Dt",
          lambda w: not w["Dd"] or w["Dt"],
          sources="Rawls 1971, as reconstructed by Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.BASES"),
    Axiom("LOTTERY", "No one deserves their natural talents.", "¬Dt",
          lambda w: not w["Dt"],
          sources="Rawls 1971"),
    Axiom("BASICINCOME", 'If people deserve their market income, basic desert exists.', "Dd → De",
          lambda w: not w["Dd"] or w["De"],
          proof="lean/AuditSocial.lean: Justice.BASICINCOME"),
    Axiom("PATTERNED", "Justice needs a pattern of distribution.", "Pp", lambda w: w["Pp"]),
    Axiom("LIBERTY", "People may freely transfer what they justly hold.", "Li",
          lambda w: w["Li"]),
    Axiom("LIBERTYUPSETS", "If justice needs a pattern of distribution and people may freely transfer what they justly possess, keeping the pattern needs continual interference with what people hold and transfer.", "Pp ∧ Li → In",
          lambda w: not (w["Pp"] and w["Li"]) or w["In"],
          sources="Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.LIBERTYUPSETS"),
    Axiom("NOINTERFERE", "Either justice does not need a pattern of distribution, or keeping the pattern does not need continual interference with what people hold and transfer.", "¬(Pp ∧ In)",
          lambda w: not (w["Pp"] and w["In"])),
    Axiom("VEILPATTERN", "The principles chosen behind the veil are patterned.",
          "Vi → Pp", lambda w: not w["Vi"] or w["Pp"],
          sources="Nozick 1974, reading Rawls",
          proof="lean/AuditSocial.lean: Justice.VEILPATTERN"),
    VEIL,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MERIT": "income is not a matter of desert",
    "BASES": "desert need not go all the way down (Nozick 1974)",
    "LOTTERY": "talents are deserved",
    "BASICINCOME": "pre-institutional but non-basic desert (Miller, Sher)",
    "PATTERNED": "justice needs no pattern of distribution",
    "LIBERTY": "transfers are not simply free (Cohen 1995)",
    "LIBERTYUPSETS": "patterns kept without continual interference "
                     "(background justice: Rawls 1993)",
    "NOINTERFERE": "interference for justice is acceptable",
    "VEILPATTERN": "the principles chosen behind the veil are not patterned",
    "VEIL": "justice is not what the veil chooses",
}.items()}
# Exact names for known views (namer prefers the largest matching key).
LABELS |= {frozenset(k): v for k, v in [
    ({"MERIT", "LIBERTYUPSETS"}, "justice as fairness: undeserved income, patterns kept by "
                                 "background institutions (Rawls 1971, 1993)"),
    ({"MERIT", "PATTERNED", "VEIL"}, "entitlement theory (Nozick 1974)"),
]}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"MERIT", "LIBERTYUPSETS"}, "justice as fairness: undeserved income, patterns kept by background institutions (Rawls 1971, 1993)"),
    ({"MERIT", "PATTERNED", "VEIL"}, "entitlement theory (Nozick 1974)"),
    ({"PATTERNED", "VEIL"}, "entitlement theory (Nozick 1974)"),
    ({"BASES"}, "desert need not go all the way down (Nozick 1974)"),
    ({"MERIT"}, "legitimate expectations, not desert (Rawls 1971)"),
    ({"LIBERTY"}, "transfers are not simply free (Cohen 1995)"),
    ({"LIBERTYUPSETS"}, "patterns kept without continual interference (background justice: Rawls 1993)"),
    ({"MERIT", "NOINTERFERE"}, "the egalitarian reply: keeping a pattern needs interference, and "
                               "the interference is justified (Cohen 1977)"),
]}
# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    # Rawls's reply to Nozick: the principles govern the basic structure (pure procedural justice)
    ({"MERIT", "LIBERTYUPSETS"}, {"VEILPATTERN"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
