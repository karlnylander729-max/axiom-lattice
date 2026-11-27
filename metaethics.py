"""Metaethics cluster. Shares NATONLY (atom Z) with mind and theology.

Run: uv run metaethics.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("B", "M", "T", "E", "Z")

AXIOMS = [
    Axiom("COGNIT", "Moral judgments are beliefs (cognitivism).", "B", lambda w: w["B"]),
    Axiom("INTERNAL", "Moral judgments necessarily motivate (internalism).", "M",
          lambda w: w["M"]),
    Axiom("BELIEFNOMOTIVE", "No belief necessarily motivates; motivation needs desire.", "B → ¬M",
          lambda w: not w["B"] or not w["M"],
          proof="lean/AuditEthics.lean: EthMeta.BELIEFNOMOTIVE"),
    Axiom("MORALKNOW", "We know some moral truths.", "E", lambda w: w["E"]),
    Axiom("KNOWREQ", "Moral knowledge needs belief in a mind-independent fact.", "E → B ∧ T",
          lambda w: not w["E"] or (w["B"] and w["T"]),
          proof="lean/AuditEthics.lean: EthMeta.KNOWREQ"),
    Axiom("OPENQ", "Moral facts are not natural facts (open question argument).",
          "T → Z", lambda w: not w["T"] or w["Z"],
          proof="lean/AuditEthics.lean: EthMeta.OPENQ"),
    NATONLY,
]

# Every position, keyed by exactly the axioms it drops. Names go only where
# they fit the whole position.
LABELS = {
    frozenset({"INTERNAL", "OPENQ"}): "naturalist realism, externalist (Cornell: Boyd, Brink)",
    frozenset({"BELIEFNOMOTIVE", "OPENQ"}): "naturalist realism, beliefs alone can motivate",
    frozenset({"KNOWREQ", "BELIEFNOMOTIVE"}): "constructivism, beliefs alone can motivate (Korsgaard)",
    frozenset({"KNOWREQ", "INTERNAL"}): "constructivism, externalist",
    frozenset({"NATONLY", "INTERNAL"}): "non-naturalist realism, externalist (Shafer-Landau)",
    frozenset({"NATONLY", "BELIEFNOMOTIVE"}): "non-naturalist realism, beliefs alone can motivate",
    frozenset({"MORALKNOW", "INTERNAL"}): "error theory, externalist",
    frozenset({"MORALKNOW", "BELIEFNOMOTIVE"}): "error theory, beliefs alone can motivate",
    frozenset({"COGNIT", "MORALKNOW"}): "non-cognitivism (Ayer, Stevenson)",
    frozenset({"COGNIT", "KNOWREQ"}): "quasi-realism (Blackburn, Gibbard)",
}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
