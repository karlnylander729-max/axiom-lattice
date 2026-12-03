"""Vagueness cluster: the sorites paradox and bivalence.

Two cutoff atoms: Sh, "'heap' has a sharp cutoff" (the existential; the
tolerance premise TOLERANCE is its negation), and Cl, "for some number n,
'n grains make a heap' is false and 'n + 1 grains make a heap' is true" (a
true instance). Bivalence gives Cl (BIVSHARP); Cl gives Sh (INSTANCECUTOFF).
Without bivalence, Sh can hold with no true instance: supervaluationism
rejects TOLERANCE yet keeps NOCUTOFF.

Shares atom Bi (bivalence for future contingents) with time and fatalism:
bivalence for every statement covers the future too. Run: uv run vagueness.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Gb", "Sh", "Cl", "Hp", "Bi", "Sb")

AXIOMS = [
    Axiom("GENBIV", "Every meaningful statement is true or false.", "Gb", lambda w: w["Gb"]),
    Axiom("BIVSHARP", "If every meaningful statement is true or false and heaps exist, then for some "
          "number n, 'n grains make a heap' is false and 'n + 1 grains make a heap' is true.",
          "Gb ∧ Hp → Cl", lambda w: not (w["Gb"] and w["Hp"]) or w["Cl"],
          sources="Williamson 1994",
          proof="lean/AuditMetaphysics.lean: MetaAudit.BIVSHARP"),
    Axiom("INSTANCECUTOFF", "If for some number n, 'n grains make a heap' is false and 'n + 1 grains "
          "make a heap' is true, then 'heap' has a sharp cutoff.",
          "Cl → Sh", lambda w: not w["Cl"] or w["Sh"],
          proof="lean/Logic.lean: Truth.INSTANCECUTOFF"),
    Axiom("NOCUTOFF", "For no number n are both true: 'n grains make a heap' is false, and 'n + 1 "
          "grains make a heap' is true.", "¬Cl", lambda w: not w["Cl"],
          sources="Fine 1975; Keefe 2000"),
    Axiom("TOLERANCE", "For every number n: if n + 1 grains make a heap, then n grains make a heap "
          "too. So for no number n do n + 1 grains make a heap while n grains do not.", "¬Sh",
          lambda w: not w["Sh"], sources="Wright 1975"),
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

# One name per response; a position joins the responses it makes. Doctrine names sit on
# CORES (exact drop sets), not on these single-drop labels.
LABELS = {frozenset({k}): v for k, v in {
    "GENBIV": "truth-value gaps or degrees of truth",
    "INSTANCECUTOFF": "a true cutoff number, yet no sharp cutoff",
    "NOCUTOFF": "some number is truly the cutoff",
    "TOLERANCE": "the tolerance premise is false",
    "HEAPS": "nihilism about vague objects (Unger 1979)",
    "GAPSHARP": "iterated gaps: 'definitely' is itself vague",
    "HIGHERORDER": "sharp second-order boundaries are acceptable",
}.items()}
# Dropping BIVSHARP keeps bivalence but rejects a classical theorem (the least-number
# argument, proven in Lean); no source holds it, so it is labelled but not named.
NAME = namer({**LABELS, frozenset({"BIVSHARP"}): "bivalence without a true cutoff number"})
# Named views. Supervaluationism and degree theory share one drop set here: both reject
# bivalence and the tolerance premise and deny that any one number is truly the cutoff; they
# differ on excluded middle (logic.py) and on whether "some number is the cutoff" is true.
CORES = {frozenset(k): v for k, v in [
    ({"NOCUTOFF", "TOLERANCE"}, "epistemicism: sharp cutoffs that no one can know (Williamson 1994)"),
    ({"GENBIV", "GAPSHARP"}, ("supervaluationism: true on every sharpening (Fine 1975; Keefe 2000)",
                             "degree theory: truth comes in degrees (Machina 1976; Smith 2008)")),
    ({"HEAPS"}, "nihilism about vague objects (Unger 1979)"),
]}
# Claims the holders reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"NOCUTOFF", "TOLERANCE"}, {"HIGHERORDER"}),  # Williamson 1994: the clear/borderline line is sharp too
    ({"GENBIV", "GAPSHARP"}, {"TOLERANCE"}),  # the tolerance premise is false (super-false) or not fully true
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
