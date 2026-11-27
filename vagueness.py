"""Vagueness cluster: the sorites paradox and bivalence.

Shares atom Bi (bivalence for future contingents) with time and fatalism:
bivalence for every statement covers the future too. Run: uv run vagueness.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Gb", "Sh", "Hp", "Bi", "Sb")

AXIOMS = [
    Axiom("GENBIV", "Every meaningful statement is true or false.", "Gb", lambda w: w["Gb"]),
    Axiom("BIVSHARP", "If bivalence holds and heaps exist, 'heap' has a sharp cutoff.",
          "Gb ∧ Hp → Sh", lambda w: not (w["Gb"] and w["Hp"]) or w["Sh"],
          sources="Williamson",
          proof="lean/AuditMetaphysics.lean: MetaAudit.BIVSHARP"),
    Axiom("TOLERANCE", "One grain never makes the difference between heap and not.", "¬Sh",
          lambda w: not w["Sh"]),
    Axiom("HEAPS", "Heaps exist.", "Hp", lambda w: w["Hp"]),
    Axiom("GENBIVFUT", "Bivalence for every statement covers future contingents.",
          "Gb → Bi", lambda w: not w["Gb"] or w["Bi"],
          proof="lean/Logic.lean: Truth.GENBIVFUT"),
    Axiom("GAPSHARP", "With heaps and gaps, the line between clear and borderline cases is "
          "sharp.", "¬Gb ∧ Hp → Sb", lambda w: w["Gb"] or not w["Hp"] or w["Sb"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.GAPSHARP"),
    Axiom("HIGHERORDER", 'The boundary between clear cases and borderline cases is not sharp.',
          "¬Sb", lambda w: not w["Sb"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "GENBIV": "truth-value gaps or degrees of truth (supervaluationism: Fine 1975; "
                 "degree theory: Machina 1976; Smith 2008)",
    "BIVSHARP": "bivalence without sharp cutoffs",
    "TOLERANCE": "epistemicism: unknowable sharp cutoffs (Williamson)",
    "HEAPS": "nihilism about vague objects (Unger)",
    "GAPSHARP": "iterated gaps: 'definitely' is itself vague (Fine)",
    "HIGHERORDER": "sharp second-order boundaries are acceptable",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
