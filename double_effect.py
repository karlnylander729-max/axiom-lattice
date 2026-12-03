"""Trolley cluster: the switch case, the loop case, the means principle, the
doctrine of double effect (the means principle read through intention) and the
doctrine of doing and allowing.

Shares NOPUSH (atom Fb) and atom Ac with normative ethics.
Run: uv run double_effect.py
"""
import ethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NOPUSH = next(a for a in ethics.AXIOMS if a.id == "NOPUSH")

ATOMS = atoms("Sw", "Fb", "Dx", "Lp", "It", "Sf", "Ac", "Da")

AXIOMS = [
    Axiom("SWITCH", "Turning the trolley in the switch case is permissible.", "Sw",
          lambda w: w["Sw"],
          sources="Foot 1967; Thomson 1985"),
    NOPUSH,
    Axiom("TROLLEYPROBLEM", "If turning is permissible but pushing is not, what separates the "
          "cases is that pushing harms the one as a means, while turning harms him as a side "
          "effect (the means principle).",
          "Sw ∧ ¬Fb → Dx", lambda w: not (w["Sw"] and not w["Fb"]) or w["Dx"],
          sources="cf. Foot 1967; Thomson 1985",
          proof="lean/AuditEthics.lean: EthCore.TROLLEYPROBLEM"),
    Axiom("DOUBLEEFFECT", "Harming someone as a means can be wrong when causing the same harm "
          "as a side effect is permissible (the means principle, the core of the doctrine of "
          "double effect).", "Dx", lambda w: w["Dx"],
          sources="Quinn 1989; Tadros 2016; criticized by Foot 1967"),
    Axiom("LOOPCASE", "Turning the trolley in the loop case is permissible.", "Lp",
          lambda w: w["Lp"],
          sources="Thomson 1985"),
    Axiom("LOOPMEANS", "In the loop case the one's being hit is a means of saving the five, so "
          "the means principle forbids turning there.", "Dx → ¬Lp",
          lambda w: not w["Dx"] or not w["Lp"],
          sources="Thomson 1985",
          proof="lean/AuditEthics.lean: EthCore.LOOPMEANS"),
    Axiom("DDEINTENT", "If the means principle is true, permissibility can depend on what the "
          "agent intends, since harming as a means is intending the harm as a means (doctrine of "
          "double effect).", "Dx → It", lambda w: not w["Dx"] or w["It"],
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
    Axiom("DOINGALLOWING", "The duty not to kill someone outweighs the duty to save others from "
          "death, even five others (a strong form of the doctrine of doing and allowing).", "Da", lambda w: w["Da"],
          sources="Foot 1967; Woollard 2015; denied by Rachels 1975"),
    Axiom("DDASWITCH", "A bystander who turns the trolley kills the one, while one who does "
          "nothing lets the five die; so if the duty not to kill outweighs the duty to save, "
          "turning in the switch case is not permissible.", "Da → ¬Sw",
          lambda w: not w["Da"] or not w["Sw"],
          sources="Thomson 1985; Thomson 2008",
          proof="lean/AuditEthics.lean: EthCore.DDASWITCH"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SWITCH": "a bystander may not turn the trolley (Thomson 2008)",
    "NOPUSH": "pushing is permissible too",
    "TROLLEYPROBLEM": "another principle separates the cases (redirecting a threat: Thomson "
                      "1985; permissible harm: Kamm 2007)",
    "DOUBLEEFFECT": "no means principle, so no doctrine of double effect",
    "LOOPCASE": "turning in the loop case is wrong",
    "LOOPMEANS": "double effect allows turning in the loop case",
    "DDEINTENT": "the doctrine tests the structure of the act, not the agent's intention",
    "NOINTENT": "intentions bear on permissibility (Quinn 1989)",
    "SELFCOST": "one may impose a cost one would not bear oneself",
    "NOSACRIFICE": "a bystander must be willing to sacrifice himself",
    "DDENOTAC": "the doctrine inside consequentialism (consequentializing)",
    "DOINGALLOWING": "the duty not to kill does not outweigh saving five",
    "DDASWITCH": "turning redirects a threat, which the duty not to kill allows",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop, in textbook order. A view's source holds its
# key verdicts (turning, pushing, the loop, intention); no name joins a view whose holder
# rejects one of them. SIDE: the answer to the self-sacrifice argument (Thomson 2008), which
# every position that keeps SWITCH must give, and the answer to the doing-and-allowing
# argument against turning (Thomson 1985), which it must also give; both are second lines.
CORES = {frozenset(k): v for k, v in [
    ({"LOOPCASE", "NOINTENT"}, "the doctrine of double effect (Aquinas c. 1270; Quinn 1989)"),
    ({"DDEINTENT", "LOOPMEANS"}, "the doctrine of triple effect (Kamm 2007)"),
    ({"DDEINTENT", "LOOPCASE"}, "the means principle, without intention (Tadros 2016)"),
    ({"DOUBLEEFFECT", "TROLLEYPROBLEM"}, "another principle separates the cases (redirecting a "
     "threat: Thomson 1985; permissible harm: Kamm 2007)"),
    ({"DOUBLEEFFECT", "NOPUSH"}, "pushing is permissible too (the consequentialist answer: "
     "Greene 2013; Singer 2005)"),
    ({"DOUBLEEFFECT", "SWITCH"}, "a bystander may not turn the trolley (Thomson 2008)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"SELFCOST"}, "one may impose a cost one would not bear oneself"),
    ({"NOSACRIFICE"}, "a bystander must be willing to sacrifice himself"),
    ({"DOINGALLOWING"}, "the duty not to kill does not outweigh saving five"),
    ({"DDASWITCH"}, "turning redirects a threat, which the duty not to kill allows"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
