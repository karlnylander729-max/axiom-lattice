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
          sources="Rawls"),
    Axiom("BASICINCOME", "Deserving income is a case of basic desert (contested).", "Dd → De",
          lambda w: not w["Dd"] or w["De"],
          proof="lean/AuditSocial.lean: Justice.BASICINCOME"),
    Axiom("PATTERNED", "Justice needs a pattern of distribution.", "Pp", lambda w: w["Pp"]),
    Axiom("LIBERTY", "People may freely transfer what they justly hold.", "Li",
          lambda w: w["Li"]),
    Axiom("LIBERTYUPSETS", "Free transfers upset any pattern, so keeping it needs continual "
                  "interference.", "Pp ∧ Li → In",
          lambda w: not (w["Pp"] and w["Li"]) or w["In"],
          sources="Nozick",
          proof="lean/AuditSocial.lean: Justice.LIBERTYUPSETS"),
    Axiom("NOINTERFERE", "Justice does not need a pattern whose keeping needs continual interference in people's lives: such interference is unjust.", "¬(Pp ∧ In)",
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
    "BASES": "desert need not go all the way down (Nozick)",
    "LOTTERY": "talents are deserved",
    "BASICINCOME": "pre-institutional but non-basic desert (Miller, Sher)",
    "PATTERNED": "justice needs no pattern of distribution",
    "LIBERTY": "transfers are not simply free (Cohen)",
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


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
