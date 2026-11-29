"""Sufficient reason cluster: is every fact explained? Encodes the modal
collapse argument, the cosmological argument from contingency and the
objection from irreducible chance.

Shares atom Qr (irreducible chance) with quantum: collapse theories make
some outcomes chancy. Spacetime imports PSR (the shift argument).
Run: uv run sufficient_reason.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Pd", "Cu", "Xn", "Nb", "Qr")

PSR = Axiom("PSR", "Every fact has an explanation: a reason why it holds and not otherwise.",
            "Pd", lambda w: w["Pd"],
            sources="Leibniz 1714; Della Rocca 2010; Pruss 2006")

AXIOMS = [
    PSR,
    Axiom("CONTINGENCY", "Some facts are contingent: e.g. that anything exists, or that the "
          "world contains just these things, could have failed to hold.", "Cu",
          lambda w: w["Cu"]),
    Axiom("NECESSITATION", "An explanation of a fact always necessitates it: given the "
          "explanation, the fact could not have failed to hold.", "Xn", lambda w: w["Xn"]),
    Axiom("MODALCOLLAPSE", "If every fact has an explanation that necessitates it, the "
          "conjunction of all contingent facts has one. A necessary explanation would make that "
          "conjunction necessary; a contingent one would be part of it and explain itself. So no "
          "fact is contingent.", "Pd ∧ Xn → ¬Cu",
          lambda w: not (w["Pd"] and w["Xn"]) or not w["Cu"],
          sources="van Inwagen 1983, pp. 202-204; Bennett 1984",
          proof="lean/AuditMetaphysics.lean: MetaAudit.MODALCOLLAPSE"),
    Axiom("COSMOLOGICAL", "If every fact has an explanation and some facts are contingent, the "
          "existence of contingent things has an explanation that is not contingent: a "
          "necessary being exists.", "Pd ∧ Cu → Nb",
          lambda w: not (w["Pd"] and w["Cu"]) or w["Nb"],
          sources="Leibniz 1714; Clarke 1705; Pruss 2006",
          proof="lean/AuditMetaphysics.lean: MetaAudit.COSMOLOGICAL"),
    Axiom("NONECESSARYBEING", "No being exists necessarily: whatever we can conceive as "
          "existing, we can also conceive as not existing.", "¬Nb", lambda w: not w["Nb"],
          sources="Hume 1779, Dialogues IX"),
    Axiom("CHANCEBRUTE", "If some outcomes happen by irreducible chance, nothing earlier "
          "necessitates them; so if explanations must necessitate, those outcomes have no "
          "explanation.", "Qr ∧ Xn → ¬Pd",
          lambda w: not (w["Qr"] and w["Xn"]) or not w["Pd"],
          sources="van Inwagen 1983; Pruss 2006 (reply)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CHANCEBRUTE"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"PSR"}): "brute facts: some facts have no explanation (Hume 1779; van Inwagen 1983)",
    frozenset({"CONTINGENCY"}): "necessitarianism: no fact is contingent (Spinoza 1677; Della Rocca "
                                "2010)",
    frozenset({"NECESSITATION", "NONECESSARYBEING"}): "sufficient reason with explanations that "
        "do not necessitate, and a necessary being (cosmological argument: Pruss 2006)",
    frozenset({"NECESSITATION", "COSMOLOGICAL"}): "sufficient reason with explanations that do "
        "not necessitate, and no necessary being: the whole needs no explanation beyond its parts",
    frozenset({"MODALCOLLAPSE", "NONECESSARYBEING"}): "sufficient reason with necessitating "
        "explanations, but no modal collapse, and a necessary being",
    frozenset({"MODALCOLLAPSE", "COSMOLOGICAL"}): "sufficient reason with necessitating "
        "explanations, but no modal collapse, and no necessary being",
}
MODIFIERS = {
    "CHANCEBRUTE": "chancy outcomes still have explanations",
}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
