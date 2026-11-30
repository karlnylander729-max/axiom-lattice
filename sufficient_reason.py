"""Sufficient reason cluster: is every fact explained? Encodes the modal
collapse argument, the cosmological argument from contingency and the
objection from irreducible chance (CHANCE asserts it, so the objection bites here).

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
          "necessary concrete being exists.", "Pd ∧ Cu → Nb",
          lambda w: not (w["Pd"] and w["Cu"]) or w["Nb"],
          sources="Leibniz 1714; Clarke 1705; Pruss 2006",
          proof="lean/AuditMetaphysics.lean: MetaAudit.COSMOLOGICAL"),
    Axiom("NONECESSARYBEING", "No concrete being exists necessarily: whatever we can conceive as "
          "existing, we can also conceive as not existing.", "¬Nb", lambda w: not w["Nb"],
          sources="Hume 1779, Dialogues IX"),
    Axiom("CHANCE", "Some measurement outcomes happen by irreducible chance: nothing earlier fixes "
          "them.", "Qr", lambda w: w["Qr"],
          sources="Born 1926"),
    Axiom("CHANCEBRUTE", "If some outcomes happen by irreducible chance, nothing earlier "
          "necessitates them; so if explanations must necessitate, those outcomes have no "
          "explanation.", "Qr ∧ Xn → ¬Pd",
          lambda w: not (w["Qr"] and w["Xn"]) or not w["Pd"],
          sources="van Inwagen 1983; Pruss 2006 (reply)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CHANCEBRUTE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PSR": "brute facts: some facts have no explanation (Hume 1779; van Inwagen 1983)",
    "CONTINGENCY": "necessitarianism: no fact is contingent (Spinoza 1677; Della Rocca 2010)",
    "NECESSITATION": "explanations need not necessitate",
    "MODALCOLLAPSE": "the modal collapse argument fails",
    "COSMOLOGICAL": "no necessary concrete being is needed",
    "NONECESSARYBEING": "a necessary concrete being exists",
    "CHANCE": "no outcome happens by irreducible chance",
    "CHANCEBRUTE": "chancy outcomes still have explanations",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"PSR"}, "brute facts: some facts have no explanation (Hume 1779; van Inwagen 1983)"),
    ({"CONTINGENCY"}, "necessitarianism: no fact is contingent (Spinoza 1677; Della Rocca 2010)"),
    ({"NECESSITATION", "NONECESSARYBEING"}, "cosmological argument from contingency: a necessary being explains contingent "
                                            "things without necessitating them (Leibniz 1714; Pruss 2006)"),
    ({"NECESSITATION", "COSMOLOGICAL"}, "sufficient reason without necessitation and without a necessary "
                                        "being: the whole needs no explanation beyond its parts"),
    ({"MODALCOLLAPSE", "NONECESSARYBEING"}, "the modal collapse argument fails, and a necessary being exists"),
    ({"MODALCOLLAPSE", "COSMOLOGICAL"}, "the modal collapse argument fails, and no necessary being exists"),
]}
# Secondary choices: the answer to chance, and necessitarianism's view of explanation.
SIDE = {frozenset(k): v for k, v in [
    ({"CHANCE"}, "no outcome happens by irreducible chance"),
    ({"CHANCEBRUTE"}, "chancy outcomes still have explanations"),
    ({"NECESSITATION"}, "explanations need not necessitate"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
