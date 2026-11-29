"""Truth cluster: the liar paradox.

Shares GENBIV (atom Gb) with vagueness. Run: uv run truth.py
"""
import vagueness
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

GENBIV = next(a for a in vagueness.AXIOMS if a.id == "GENBIV")

ATOMS = atoms("Lm", "Ts", "Gb", "Rv")

AXIOMS = [
    Axiom("LIARMEANS", "The liar sentence, 'this sentence is false', is meaningful.", "Lm", lambda w: w["Lm"]),
    Axiom("TSCHEMA", "Truth is transparent: 'S is true' and S are intersubstitutable.", "Ts", lambda w: w["Ts"]),
    Axiom("LIAR", "Bivalence, a meaningful liar and the T-schema are not all true.",
          "¬(Gb ∧ Lm ∧ Ts)", lambda w: not (w["Gb"] and w["Lm"] and w["Ts"]),
          proof="lean/Logic.lean: Truth.LIAR"),
    GENBIV,
    Axiom("EXPRESSIVE", "Our language can say of a gappy sentence that it is not true.", "Rv",
          lambda w: w["Rv"]),
    Axiom("REVENGE", "These do not all hold together: some meaningful statement is neither true nor false, the liar sentence 'this sentence is false' is meaningful, truth is transparent, and our language can say of a gappy sentence that it is not true.", "¬(¬Gb ∧ Lm ∧ Ts ∧ Rv)",
          lambda w: not (not w["Gb"] and w["Lm"] and w["Ts"] and w["Rv"]),
          proof="lean/Logic.lean: Truth.REVENGE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LIARMEANS": "the liar is meaningless",
    "TSCHEMA": "restricted T-schema: a hierarchy of truth predicates (Tarski 1933)",
    "LIAR": "true contradictions (dialetheism: Priest 1987)",
    "GENBIV": "truth-value gaps with transparent truth",
    "EXPRESSIVE": "expressive limits on the language",
    "REVENGE": "the strengthened liar is not a new problem",
}.items()}
NAME = namer(LABELS)
# Named views on exact drop sets; the single drops are named by LABELS.
CORES = {frozenset(k): v for k, v in [
    ({"GENBIV", "EXPRESSIVE"}, "truth-value gaps with expressive limits (Kripke 1975)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
