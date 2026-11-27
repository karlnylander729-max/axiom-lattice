"""Hedonism cluster: the experience machine and Epicurus.

Shares DEATHBAD (atom Db) with death. Run: uv run hedonism.py
"""
import death
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

DEATHBAD = next(a for a in death.AXIOMS if a.id == "DEATHBAD")

ATOMS = atoms("Hd", "Em", "Db")

AXIOMS = [
    Axiom("HEDONISM", "Only experiences are intrinsically good or bad for us.", "Hd",
          lambda w: w["Hd"]),
    Axiom("MACHINE", "We have reason not to plug into the experience machine.",
          "Em", lambda w: w["Em"],
          sources="Nozick"),
    Axiom("MACHINEHD", "If so, something besides experience matters.", "Em → ¬Hd",
          lambda w: not w["Em"] or not w["Hd"],
          proof="lean/AuditEthics.lean: EthWell.MACHINEHD"),
    Axiom("EXPNODEATHHARM", "If only experiences matter, death, which is not experienced, is not "
                       "bad.", "Hd → ¬Db", lambda w: not w["Hd"] or not w["Db"],
          sources="Epicurus",
          proof="lean/AuditEthics.lean: EthWell.EXPNODEATHHARM"),
    DEATHBAD,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "HEDONISM": "pluralism about well-being (Nozick)",
    "MACHINE": "plug in (Crisp; the intuition is status-quo bias: De Brigard)",
    "MACHINEHD": "hedonist reasons against plugging in",
    "EXPNODEATHHARM": "hedonist deprivation account (Feldman)",
    "DEATHBAD": "death is not bad (Epicurus)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
