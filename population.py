"""Population ethics cluster: non-identity and the repugnant conclusion.

Shares ACTCONS (atom Ac) with normative ethics. Run: uv run population.py
"""
import ethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ACTCONS = next(a for a in ethics.AXIOMS if a.id == "ACTCONS")

ATOMS = atoms("Pv", "Wc", "Rp", "Ac", "Ov")

AXIOMS = [
    Axiom("PERSONAFFECT", "Worse outcomes must be worse for someone.", "Pv",
          lambda w: w["Pv"]),
    Axiom("NONIDENTITY", "The worse-off child is not worse off than if not conceived, so on "
                         "person-affecting views the choice is not wrong.", "Pv → ¬Wc",
          lambda w: not w["Pv"] or not w["Wc"],
          sources="Parfit 1984",
          proof="lean/AuditEthics.lean: EthCore.NONIDENTITY"),
    Axiom("WRONGCHOICE", "Choosing the worse-off child is wrong.", "Wc", lambda w: w["Wc"]),
    Axiom("AXIOLOGYTRADEOFF", "Every axiology implies the repugnant conclusion or violates another "
                       "adequacy condition.", "Rp ∨ Ov",
          lambda w: w["Rp"] or w["Ov"],
          sources="Arrhenius",
          proof="lean/AuditEthics.lean: EthPop.AXIOLOGYTRADEOFF"),
    Axiom("NOOTHER", "The right axiology violates no other adequacy condition.", "¬Ov",
          lambda w: not w["Ov"]),
    Axiom("NOREPUGNANT", "The repugnant conclusion is false.", "¬Rp", lambda w: not w["Rp"]),
    Axiom("IMPERSONAL", "Act consequentialism ranks outcomes impersonally.", "Ac → ¬Pv",
          lambda w: not w["Ac"] or not w["Pv"],
          proof="lean/AuditEthics.lean: EthCore.IMPERSONAL"),
    ACTCONS,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PERSONAFFECT": "impersonal ethics",
    "NONIDENTITY": "the choice is wrong though worse for no one (wide person-affecting: Parfit 2017; "
                   "contractualist: Kumar 2003)",
    "WRONGCHOICE": "the choice is not wrong (Boonin)",
    "AXIOLOGYTRADEOFF": "an axiology meeting every adequacy condition",
    "NOOTHER": "accept a sadistic or other bad conclusion (average or critical-level views)",
    "NOREPUGNANT": "accept the repugnant conclusion (Tännsjö, Huemer)",
    "IMPERSONAL": "person-affecting consequentialism",
    "ACTCONS": "non-consequentialism",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
