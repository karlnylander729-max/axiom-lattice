"""Self-ownership cluster: libertarian, left-libertarian and egalitarian
answers to who owns our talents and what they produce.

Imports LOTTERY (atom Dt) from justice and shares atom Ca with
communitarianism and atom Ow with capitalism. Run: uv run selfownership.py
"""
import justice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

LOTTERY = next(a for a in justice.AXIOMS if a.id == "LOTTERY")

ATOMS = atoms("Ow", "Rd", "Ca", "Dt")

AXIOMS = [
    Axiom("SELFOWNERSHIP", "Each person completely owns their own body, talents and labour "
          "(self-ownership).", "Ow", lambda w: w["Ow"],
          sources="Nozick 1974; Cohen 1995"),
    Axiom("TAXLABOUR", "If so, the government may not tax people to benefit the worse off: taxing "
          "earnings is on a par with forced labour.", "Ow → ¬Rd",
          lambda w: not w["Ow"] or not w["Rd"],
          sources="Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.TAXLABOUR"),
    Axiom("REDISTRIBUTE", "Justice needs the government to tax some people to benefit the worse off.",
          "Rd", lambda w: w["Rd"],
          sources="Rawls 1971; Dworkin 2000"),
    Axiom("OWNNOTCOMMON", "If people own themselves, their talents are their own: their "
          "distribution is not a common asset.", "Ow → ¬Ca", lambda w: not w["Ow"] or not w["Ca"],
          sources="Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.OWNNOTCOMMON"),
    Axiom("LOTTERYASSET", "If no one deserves their talents, their distribution is a common asset.",
          "¬Dt → Ca", lambda w: w["Dt"] or w["Ca"],
          sources="Rawls 1971, as reconstructed by Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.LOTTERYASSET"),
    LOTTERY,
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"SELFOWNERSHIP"}): "egalitarianism: no one completely owns their talents and "
                                  "labour (Rawls 1971; Cohen 1995)",
    frozenset({"REDISTRIBUTE"}): "libertarianism",
    frozenset({"REDISTRIBUTE", "LOTTERYASSET"}): "libertarianism: talents are one's own, "
                                                 "deserved or not (Nozick 1974)",
    frozenset({"TAXLABOUR"}): "left-libertarianism: self-owners may be taxed for their use of "
                              "natural resources (Steiner 1994; Otsuka 2003)",
}
MODIFIERS = {
    "OWNNOTCOMMON": "self-owned talents can still be a common asset",
    "LOTTERYASSET": "undeserved talents need not be a common asset",
    "LOTTERY": "talents are deserved",
}
NAME = namer(LABELS, MODIFIERS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"REDISTRIBUTE", "LOTTERYASSET"}, "libertarianism: talents are one's own, deserved or not "
                                       "(Nozick 1974)"),
    ({"TAXLABOUR"}, "left-libertarianism: self-owners may be taxed for their use of natural "
                    "resources (Steiner 1994; Otsuka 2003)"),
    ({"LOTTERYASSET"}, "talents are one's own, deserved or not (Nozick 1974)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
