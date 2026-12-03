"""Capital punishment cluster: desert, deterrence and wrongful execution.

Shares atoms De (basic desert) and Cs (consequentialist grounds) with
punishment. CONSEQPUNISH asserts Cs, so denying deterrence is a real
response. Run: uv run capital.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Cq", "Mu", "De", "Er", "Dk", "Cs")

AXIOMS = [
    Axiom("CAPITAL", "Capital punishment is sometimes permissible.", "Cq", lambda w: w["Cq"]),
    Axiom("DESERVEDEATH", "People who commit murder deserve to die.", "Mu", lambda w: w["Mu"],
          sources="Kant 1797"),
    Axiom("DEATHDESERT", "If murderers deserve to die, it is permissible to execute them.",
          "Mu → Cq", lambda w: not w["Mu"] or w["Cq"],
          proof="lean/AuditEthics.lean: EthCore.DEATHDESERT"),
    Axiom("DESERTBASIC", "Deserving death is basic desert: it does not rest on consequences.",
          "Mu → De", lambda w: not w["Mu"] or w["De"],
          proof="lean/AuditEthics.lean: EthCore.DESERTBASIC"),
    Axiom("WRONGFULEXEC", "Any system of capital punishment will sometimes execute innocent "
          "people.", "Er", lambda w: w["Er"],
          sources="cf. Gross et al. 2014"),
    Axiom("IRREVERSIBLE", "A punishment that will kill some innocent people, past any later "
          "correction, is impermissible.", "Er → ¬Cq", lambda w: not w["Er"] or not w["Cq"],
          proof="lean/AuditEthics.lean: EthCore.IRREVERSIBLE"),
    Axiom("DETERRENT", "Capital punishment deters murder better than imprisonment for life.",
          "Dk", lambda w: w["Dk"],
          sources="Ehrlich 1975"),
    Axiom("CONSEQPUNISH", "Punishment is justified by its consequences.", "Cs",
          lambda w: w["Cs"],
          sources="Bentham 1789"),
    Axiom("DETERCAP", "If punishment is justified by its consequences and capital punishment "
          "deters better, it is permissible.", "Cs ∧ Dk → Cq",
          lambda w: not (w["Cs"] and w["Dk"]) or w["Cq"],
          sources="cf. van den Haag 1986",
          proof="lean/AuditEthics.lean: EthCore.DETERCAP"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "CAPITAL": "abolitionism: capital punishment is never permissible",
    "DESERVEDEATH": "murderers do not deserve death",
    "DEATHDESERT": "deserved death may not be imposed by the state",
    "DESERTBASIC": "desert of death without basic desert",
    "WRONGFULEXEC": "an error-free system is possible",
    "IRREVERSIBLE": "the risk of error is acceptable, as in all punishment (van den Haag 1986)",
    "DETERRENT": "better deterrence is not established (National Research Council 2012)",
    "CONSEQPUNISH": "punishment is not justified by its consequences",
    "DETERCAP": "deterrence does not license killing",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
# Retributivism here is the abolitionist kind (Reiman); the retentionist kind has its own core.
CORES = {frozenset(k): v for k, v in [
    ({"CONSEQPUNISH", "IRREVERSIBLE"}, "retributivist retentionism: murderers deserve death, and "
                                       "the risk of error does not forbid it (Kant 1797; "
                                       "Primoratz 1989)"),
    ({"IRREVERSIBLE"}, "deterrent retentionism: the risk of error is acceptable, as in all "
                       "punishment (van den Haag 1986)"),
    ({"CAPITAL"}, "abolitionism (Bedau 1987; Reiman 1985)"),
    ({"CONSEQPUNISH"}, "retributivism: punishment is justified by desert, not by its "
                       "consequences (Reiman 1985; see Kant 1797; see Moore 1997)"),
    # Two views share this drop: proportional retributivism and desert skepticism; the name
    # says only what both hold.
    ({"DESERVEDEATH"}, "murderers do not deserve death (proportional retributivism: Nathanson "
                       "1987; desert skepticism: Pereboom 2001)"),
    ({"DEATHDESERT"}, "the argument from civilization: murderers may deserve death, yet the state "
                      "may not execute them (Reiman 1985)"),
    ({"DETERRENT"}, "the empirical reply: better deterrence is not established (National "
                    "Research Council 2012)"),
    ({"DETERCAP"}, "a mixed theory: punishment aims at good consequences, but deterrence does not "
                   "license killing (see Hart 1968)"),
]}
# The retributivist retentionist also rejects consequentialist grounds: a variant core (its
# key holds its own extra) beside the maximal position that drops only IRREVERSIBLE.
REJECTS = {frozenset({"CONSEQPUNISH", "IRREVERSIBLE"}): frozenset({"CONSEQPUNISH"})}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
