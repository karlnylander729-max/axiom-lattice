"""Newcomb's problem cluster: one box or two? Encodes causal dominance
against the evidential theory and the "why ain'cha rich?" argument.

No shared atoms. No link to free will: RELIABLEPREDICTOR asks for a
highly reliable predictor, not an infallible one, and statistical
reliability is compatible with leeway and with indeterminism. Infallible
foreknowledge of free acts is encoded in theology and time_fatalism (atom
Fk). Run: uv run newcomb.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Oj", "Do", "Ew", "Rj", "Wr")

AXIOMS = [
    Axiom("DOMINANCE", "If one option does better than another in every state of the world that "
          "the choice cannot causally affect, it is the rational choice.", "Do",
          lambda w: w["Do"],
          sources="Nozick 1969; Gibbard & Harper 1978; Joyce 1999"),
    Axiom("DOMINANCETWOBOX", "The boxes are filled before the choice, so taking both does better "
          "whatever they hold: given dominance, taking only the opaque box is not rational.",
          "Do → ¬Oj", lambda w: not w["Do"] or not w["Oj"],
          sources="Nozick 1969",
          proof="lean/AuditEthics.lean: EthNewcomb.DOMINANCETWOBOX"),
    Axiom("EVIDENTIALTHEORY", "The rational choice is the one with the most expected value, with "
          "the probabilities of states taken given each option.", "Ew", lambda w: w["Ew"],
          sources="Jeffrey 1965"),
    Axiom("RELIABLEPREDICTOR", "The predictor is highly reliable, and the one who chooses knows "
          "it.", "Rj", lambda w: w["Rj"],
          sources="Nozick 1969"),
    Axiom("EVIDENTIALONEBOX", "Given a reliable predictor, taking only the opaque box has the "
          "most expected value on the evidential theory.", "Ew ∧ Rj → Oj",
          lambda w: not (w["Ew"] and w["Rj"]) or w["Oj"],
          proof="lean/Reasons.lean: Newcomb.EVIDENTIALONEBOX"),
    Axiom("RICHERCHOICE", "A choice is rational if those who make it can be predicted to end up "
          "richer than those who do not.", "Wr", lambda w: w["Wr"],
          sources="Lewis 1981 (stating the argument, not accepting it)"),
    Axiom("RICHERONEBOX", "Given a reliable predictor, those who take one box end up richer.",
          "Wr ∧ Rj → Oj", lambda w: not (w["Wr"] and w["Rj"]) or w["Oj"],
          proof="lean/AuditEthics.lean: EthNewcomb.RICHERONEBOX"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"DOMINANCE"}): "one box: causal dominance is not what counts (evidential theory: "
                              "Ahmed 2014; backtracking counterfactuals: Horgan 1981)",
    frozenset({"DOMINANCETWOBOX"}): "dominance, yet it does not favour two boxes here",
    frozenset({"RELIABLEPREDICTOR"}): "the case is ill-posed: no predictor of such choices can be "
                                      "known to be reliable (Levi 1975)",
    frozenset({"EVIDENTIALTHEORY"}): "two boxes: causal theory of rational choice (Gibbard & "
                                     "Harper 1978; Lewis 1981; Joyce 1999)",
    frozenset({"EVIDENTIALONEBOX"}): "two boxes, even on the evidential theory (tickle defence: Eells 1982; ratifiability: Jeffrey 1983)",
}
MODIFIERS = {
    "RICHERCHOICE": "the predictor rewards irrationality (Lewis 1981)",
    "RICHERONEBOX": "riches here are not tied to the choice",
}
NAME = namer(LABELS, MODIFIERS)
# Rejecting DOMINANCETWOBOX rejects a definition (the claim is proved from them); no holder.
UNNAMED = {frozenset({"DOMINANCETWOBOX"})}
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"EVIDENTIALTHEORY"}, "two boxes: causal theory of rational choice (Gibbard & Harper 1978; "
                           "Lewis 1981; Joyce 1999)"),
    ({"EVIDENTIALONEBOX"}, "two boxes, even on the evidential theory (tickle defence: Eells 1982; ratifiability: Jeffrey 1983)"),
    ({"RICHERCHOICE"}, "the predictor rewards irrationality (Lewis 1981)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
