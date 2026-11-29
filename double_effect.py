"""Trolley cluster: the switch case, the loop case and the doctrine of double
effect.

Shares NOPUSH (atom Fb) and atom Ac with normative ethics.
Run: uv run double_effect.py
"""
import ethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NOPUSH = next(a for a in ethics.AXIOMS if a.id == "NOPUSH")

ATOMS = atoms("Sw", "Fb", "Dx", "Lp", "It", "Sf", "Ac")

AXIOMS = [
    Axiom("SWITCH", "Turning the trolley in the switch case is permissible.", "Sw",
          lambda w: w["Sw"],
          sources="Foot 1967; Thomson 1985"),
    NOPUSH,
    Axiom("TROLLEYPROBLEM", "If turning is permissible but pushing is not, what separates the "
          "cases is that pushing harms the one as a means (doctrine of double effect).",
          "Sw ∧ ¬Fb → Dx", lambda w: not (w["Sw"] and not w["Fb"]) or w["Dx"],
          sources="cf. Foot 1967; Thomson 1985",
          proof="lean/AuditEthics.lean: EthCore.TROLLEYPROBLEM"),
    Axiom("DOUBLEEFFECT", "The doctrine of double effect is true.", "Dx", lambda w: w["Dx"],
          sources="Quinn 1989; criticized by Foot 1967"),
    Axiom("LOOPCASE", "Turning the trolley in the loop case is permissible.", "Lp",
          lambda w: w["Lp"],
          sources="Thomson 1985"),
    Axiom("LOOPMEANS", "In the loop case the one's being hit is a means of saving the five, so "
          "the doctrine of double effect forbids turning there.", "Dx → ¬Lp",
          lambda w: not w["Dx"] or not w["Lp"],
          sources="Thomson 1985",
          proof="lean/AuditEthics.lean: EthCore.LOOPMEANS"),
    Axiom("DDEINTENT", "The doctrine of double effect makes permissibility depend on what the "
          "agent intends.", "Dx → It", lambda w: not w["Dx"] or w["It"],
          proof="lean/AuditEthics.lean: EthCore.DDEINTENT"),
    Axiom("NOINTENT", "Whether an act is permissible does not depend on what the agent intends.",
          "¬It", lambda w: not w["It"],
          sources="Thomson 1991; Scanlon 2008"),
    Axiom("SELFCOST", "A bystander who would not turn the trolley onto himself, were that an "
          "option, may not turn it onto the one.", "Sf", lambda w: w["Sf"],
          sources="Thomson 2008"),
    Axiom("NOSACRIFICE", "No one has a duty to give their life to save five strangers, so a "
          "bystander may refuse to turn the trolley onto himself; then, if he may not turn it "
          "onto the one, turning in the switch case is not permissible.", "Sf → ¬Sw",
          lambda w: not w["Sf"] or not w["Sw"],
          sources="Thomson 2008",
          proof="lean/AuditEthics.lean: EthCore.NOSACRIFICE"),
    Axiom("DDENOTAC", "Act consequentialism ranks acts by consequences alone, so it denies that "
          "harming as a means can differ from the same harm as a side effect.", "Dx → ¬Ac",
          lambda w: not w["Dx"] or not w["Ac"],
          proof="lean/AuditEthics.lean: EthCore.DDENOTAC"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SWITCH": "a bystander may not turn the trolley (Thomson 2008)",
    "NOPUSH": "pushing is permissible too",
    "TROLLEYPROBLEM": "another principle separates the cases (negative duties outweigh positive "
                      "duties: Foot 1967; redirecting a threat: Thomson 1985; "
                      "permissible harm: Kamm 2007)",
    "DOUBLEEFFECT": "no doctrine of double effect",
    "LOOPCASE": "turning in the loop case is wrong",
    "LOOPMEANS": "double effect allows turning in the loop case",
    "DDEINTENT": "the doctrine tests the structure of the act, not the agent's intention",
    "NOINTENT": "intentions bear on permissibility (Quinn 1989)",
    "SELFCOST": "one may impose a cost one would not bear oneself",
    "NOSACRIFICE": "a bystander must be willing to sacrifice himself",
    "DDENOTAC": "the doctrine inside consequentialism (consequentializing)",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop, in textbook order. A view's source holds its
# key verdicts (turning, pushing, the loop, intention); no name joins a view whose holder
# rejects one of them. SIDE: the answer to the self-sacrifice argument (Thomson 2008), which
# every position that keeps SWITCH must give; it is shown as a second line, not in the name.
CORES = {frozenset(k): v for k, v in [
    ({"LOOPCASE", "NOINTENT"}, "the doctrine of double effect (Aquinas c. 1270; Quinn 1989)"),
    ({"DDEINTENT", "LOOPMEANS"}, "the doctrine of triple effect (Kamm 2007)"),
    ({"DDEINTENT", "LOOPCASE"}, "the means principle (Tadros 2016)"),
    ({"DOUBLEEFFECT", "TROLLEYPROBLEM"}, "another principle separates the cases (negative duties "
     "outweigh positive duties: Foot 1967; redirecting a threat: Thomson 1985; permissible harm: "
     "Kamm 2007)"),
    ({"DOUBLEEFFECT", "NOPUSH"}, "pushing is permissible too (the consequentialist answer: "
     "Greene 2013; Singer 2005)"),
    ({"DOUBLEEFFECT", "SWITCH"}, "a bystander may not turn the trolley (Thomson 2008)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"SELFCOST"}, "one may impose a cost one would not bear oneself"),
    ({"NOSACRIFICE"}, "a bystander must be willing to sacrifice himself"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
