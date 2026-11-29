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
          sources="Arrhenius 2000",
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
    "NONIDENTITY": "the choice is wrong despite the non-identity argument",
    "WRONGCHOICE": "the choice is not wrong (Boonin)",
    "AXIOLOGYTRADEOFF": "an axiology meeting every adequacy condition",
    "NOOTHER": "accept a sadistic or other bad conclusion (average or critical-level views)",
    "NOREPUGNANT": "accept the repugnant conclusion (Tännsjö, Huemer)",
    "IMPERSONAL": "person-affecting consequentialism",
    "ACTCONS": "non-consequentialism",
}.items()}
# What dropping NONIDENTITY says depends on the theory of right action that comes with it.
LABELS |= {frozenset(k): v for k, v in [
    ({"ACTCONS", "NONIDENTITY"}, "the choice is wrong though worse for no one (contractualist: Kumar 2003)"),
    ({"IMPERSONAL", "NONIDENTITY"}, "the choice is worse in a wide person-affecting sense (Parfit 2017)"),
]}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"PERSONAFFECT", "NOREPUGNANT"}, "the total view (Sidgwick 1907; Tännsjö 2002; Huemer 2008)"),
    ({"PERSONAFFECT", "NOOTHER"}, "the average or critical-level view (Blackorby, Bossert & Donaldson 2005)"),
    # Person-affecting views: the non-identity answer and the theory of right action.
    ({"IMPERSONAL", "WRONGCHOICE"}, "narrow person-affecting consequentialism (Narveson 1967; "
                                    "Roberts 1998)"),
    ({"ACTCONS", "WRONGCHOICE"}, "accepting the non-identity conclusion: the choice is not "
                                 "wrong (Boonin 2014)"),
    ({"IMPERSONAL", "NONIDENTITY"}, "the wide person-affecting view (Parfit 2017; Hare 2007)"),
    ({"ACTCONS", "NONIDENTITY"}, "the choice is wrong though worse for no one (contractualist: Kumar 2003)"),
]}
# Secondary for the person-affecting views: which adequacy condition the axiology gives up.
SIDE = {frozenset(k): v for k, v in [
    ({"NOOTHER"}, "breaks another adequacy condition"),
    ({"NOREPUGNANT"}, "accepts the repugnant conclusion"),
    ({"AXIOLOGYTRADEOFF"}, "some axiology meets every adequacy condition"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
