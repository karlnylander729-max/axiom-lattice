"""Belief and credence cluster: the lottery paradox and which state is more basic.

No shared atoms. Run: uv run credence.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Fc", "Bb", "Cj", "Cb")

AXIOMS = [
    Axiom("LOCKEAN", "Belief is credence above a threshold, so credence is more basic "
          "(Lockean thesis).", "Fc", lambda w: w["Fc"],
          sources="Foley 1992"),
    Axiom("CONJCLOSE", "If it is rational to believe each of two propositions, it is rational "
          "to believe their conjunction.", "Cj", lambda w: w["Cj"]),
    Axiom("CONSISTENT", "Rational beliefs are consistent: they can all be true together.", "Cb",
          lambda w: w["Cb"]),
    Axiom("LOTTERYPARADOX", "In a large lottery where every ticket has the same chance, the "
          "threshold makes it rational to believe of each ticket that it loses; conjunction then gives the inconsistent belief that "
          "all lose and one wins.", "Fc ∧ Cj → ¬Cb",
          lambda w: not (w["Fc"] and w["Cj"]) or not w["Cb"],
          sources="Kyburg 1961",
          proof="lean/AuditEpistemology.lean: AELottery.LOTTERYPARADOX"),
    Axiom("BELIEFFIRST", 'Credences are beliefs about probabilities, so belief is more basic than credence, and credence is not more basic than belief.', "Bb ∧ ¬Fc", lambda w: w["Bb"] and not w["Fc"],
          proof="lean/AuditEpistemology.lean: AELottery.BELIEFFIRST"),
    Axiom("NOPROBBELIEF", "Agents can have credences without beliefs about probabilities.",
          "¬Bb", lambda w: not w["Bb"]),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"CONJCLOSE", "BELIEFFIRST"}): "credence first: rational belief is not closed "
                                             "under conjunction (Kyburg 1961; Foley 1992)",
    frozenset({"CONSISTENT", "BELIEFFIRST"}): "credence first: rational beliefs can be "
                                              "inconsistent",
    frozenset({"LOTTERYPARADOX", "BELIEFFIRST"}): "credence first: a threshold that moves with the "
                                                  "question keeps closure (Leitgeb 2014)",
    frozenset({"LOCKEAN", "NOPROBBELIEF"}): "belief first: credences are beliefs about "
                                            "probabilities (Harman 1986)",
    frozenset({"LOCKEAN", "BELIEFFIRST"}): "neither is more basic: belief and credence are "
                                           "distinct states (Buchak 2014)",
}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
