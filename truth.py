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
    Axiom("LIARMEANS", "The liar sentence is meaningful.", "Lm", lambda w: w["Lm"]),
    Axiom("TSCHEMA", "Truth is transparent: 'S is true' and S are intersubstitutable.", "Ts", lambda w: w["Ts"]),
    Axiom("LIAR", "Bivalence, a meaningful liar and the T-schema are not all true.",
          "¬(Gb ∧ Lm ∧ Ts)", lambda w: not (w["Gb"] and w["Lm"] and w["Ts"]),
          proof="lean/Logic.lean: Truth.LIAR"),
    GENBIV,
    Axiom("EXPRESSIVE", "Our language can say of a gappy sentence that it is not true.", "Rv",
          lambda w: w["Rv"]),
    Axiom("REVENGE", "Gaps + expressiveness + a meaningful strengthened liar + T-schema are "
          "inconsistent.", "¬(¬Gb ∧ Lm ∧ Ts ∧ Rv)",
          lambda w: not (not w["Gb"] and w["Lm"] and w["Ts"] and w["Rv"]),
          proof="lean/Logic.lean: Truth.REVENGE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LIARMEANS": "the liar is meaningless",
    "TSCHEMA": "restricted T-schema: a hierarchy of truth predicates (Tarski)",
    "LIAR": "true contradictions (dialetheism: Priest)",
    "GENBIV": "truth-value gaps with transparent truth (Kripke 1975; cf. Field 2008)",
    "EXPRESSIVE": "expressive limits on the language (Kripke)",
    "REVENGE": "the strengthened liar is not a new problem",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
