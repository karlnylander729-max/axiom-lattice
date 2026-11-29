"""Belief and credence cluster: the lottery paradox and which state is more basic.

No shared atoms. Run: uv run credence.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Fc", "Bb", "Bk", "Cj", "Cb")

AXIOMS = [
    Axiom("LOCKEAN", "Belief is credence above a threshold (Lockean thesis).", "Fc",
          lambda w: w["Fc"],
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
    Axiom("THRESHOLDBASIC", "If belief is credence above a threshold, belief is not more basic "
          "than credence.", "Fc → ¬Bk", lambda w: not w["Fc"] or not w["Bk"],
          sources="Foley 1992",
          proof="lean/AuditEpistemology.lean: AELottery.THRESHOLDBASIC"),
    Axiom("BELIEFFIRST", "Belief is more basic than credence.", "Bk", lambda w: w["Bk"],
          sources="Harman 1986",
          proof="lean/AuditEpistemology.lean: AELottery.BELIEFFIRST"),
    Axiom("BELIEFROUTE", "If belief is more basic than credence, credences are beliefs about "
          "probabilities.", "Bk → Bb", lambda w: not w["Bk"] or w["Bb"],
          sources="Harman 1986",
          proof="lean/AuditEpistemology.lean: AELottery.BELIEFROUTE"),
    Axiom("NOPROBBELIEF", "Agents can have credences without beliefs about probabilities.",
          "¬Bb", lambda w: not w["Bb"]),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"CONJCLOSE", "BELIEFFIRST"}): "credence first: rational belief is not closed "
                                             "under conjunction (Kyburg 1961)",
    frozenset({"CONSISTENT", "BELIEFFIRST"}): "rational beliefs can be inconsistent (Foley 1992; "
                                              "Christensen 2004)",
    frozenset({"LOTTERYPARADOX", "BELIEFFIRST"}): "credence first: a threshold that moves with the "
                                                  "question keeps closure (Leitgeb 2014)",
    frozenset({"LOCKEAN", "NOPROBBELIEF"}): "belief first: credences are beliefs about "
                                            "probabilities (Harman 1986)",
    frozenset({"LOCKEAN", "BELIEFFIRST"}): "neither is more basic: belief and credence are "
                                           "distinct states (Buchak 2014)",
    frozenset({"THRESHOLDBASIC"}): "belief is credence above a threshold, yet more basic",
    frozenset({"BELIEFROUTE"}): "belief first, without credences as beliefs about probabilities",
}
MODIFIERS = {
    "LOCKEAN": "belief is not credence above a threshold",
    "CONJCLOSE": "rational belief is not closed under conjunction",
    "CONSISTENT": "rational beliefs can be inconsistent",
    "LOTTERYPARADOX": "the threshold does not make each lottery belief rational",
    "BELIEFFIRST": "belief is not more basic than credence",
    "NOPROBBELIEF": "credences need beliefs about probabilities",
}
NAME = namer(LABELS, MODIFIERS)

# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    # Foley 1992 and Christensen 2004 keep the Lockean thesis and deny both consistency and
    # conjunction closure as demands on rational belief. One link (LOTTERYPARADOX) joins the
    # two, so dropping CONSISTENT alone already keeps CONJCLOSE consistent.
    ({"CONSISTENT", "BELIEFFIRST"}, {"CONJCLOSE"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
