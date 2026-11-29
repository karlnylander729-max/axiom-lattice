"""Moral luck cluster: Nagel's control principle and the two drivers.

Shares RESP (atom R) and atom S (source freedom) with free will.
Run: uv run moral_luck.py
"""
import freewill
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

RESP = next(a for a in freewill.AXIOMS if a.id == "RESP")

ATOMS = atoms("Cp", "Bd", "Cd", "R", "S")

AXIOMS = [
    Axiom("CONTROLP", "We are responsible only for what we control.", "Cp",
          lambda w: w["Cp"],
          sources="Nagel 1979"),
    Axiom("CPBLAME", "Under the control principle, more blame needs more control.",
          "Cp ∧ Bd → Cd", lambda w: not (w["Cp"] and w["Bd"]) or w["Cd"],
          proof="lean/AuditEthics.lean: EthCore.CPBLAME"),
    Axiom("BLAMEDIFF", "The driver who kills is more blameworthy.", "Bd", lambda w: w["Bd"]),
    Axiom("SAMECONTROL", "The two drivers controlled the same things.", "¬Cd",
          lambda w: not w["Cd"]),
    Axiom("CPSOURCE", "Under the control principle, no source freedom means no "
          "responsibility (constitutive luck).", "Cp ∧ ¬S → ¬R",
          lambda w: not w["Cp"] or w["S"] or not w["R"],
          proof="lean/AuditEthics.lean: EthCore.CPSOURCE"),
    RESP,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "CONTROLP": "reject the control principle (Williams 1976; M. Moore 1994)",
    "CPBLAME": "more blame without more control",
    "BLAMEDIFF": "equal blame for both drivers (Zimmerman 2002)",
    "SAMECONTROL": "the drivers' control differs after all",
    "CPSOURCE": "control without source freedom suffices (compatibilist control: Fischer)",
    "RESP": "no moral responsibility",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
