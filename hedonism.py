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
          sources="Nozick 1974"),
    Axiom("MACHINEHD", "If so, something besides experience matters for how well our lives go, so "
          "hedonism is false.", "Em → ¬Hd",
          lambda w: not w["Em"] or not w["Hd"],
          proof="lean/AuditEthics.lean: EthWell.MACHINEHD"),
    Axiom("EXPNODEATHHARM", "If only experiences matter, death, which is not experienced, is not "
                       "bad.", "Hd → ¬Db", lambda w: not w["Hd"] or not w["Db"],
          sources="Epicurus c. 300 BC",
          proof="lean/AuditEthics.lean: EthWell.EXPNODEATHHARM"),
    DEATHBAD,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "HEDONISM": "something besides experience is good for us in itself (Nozick 1974)",
    "MACHINE": "plug in (Crisp; the intuition is status-quo bias: De Brigard)",
    "MACHINEHD": "hedonist reasons against plugging in",
    "EXPNODEATHHARM": "hedonist deprivation account (Feldman 1992)",
    "DEATHBAD": "death is not bad (Epicurus c. 300 BC)",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"MACHINE"}, "hedonism (Bentham 1789; Crisp 2006)"),
    ({"DEATHBAD"}, "death is not bad (Epicurus c. 300 BC)"),
    ({"EXPNODEATHHARM"}, "hedonist deprivation account (Feldman 1992)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
