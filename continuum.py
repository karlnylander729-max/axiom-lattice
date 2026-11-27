"""Continuum hypothesis cluster: does it have a determinate truth value?
Encodes the universe view (one universe of sets, fixed by an exact
concept of set) against set-theoretic pluralism (many equally real
universes of sets, as forcing suggests).

Shares atom Ao (abstract mathematical objects) with mathematics.
Run: uv run continuum.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Cz", "Uw", "Mw", "Sk", "Ao")

AXIOMS = [
    Axiom("SETPLURALISM", "The standard axioms of set theory neither prove nor refute the "
          "continuum hypothesis, and forcing builds well-understood universes of sets where it "
          "holds and others where it fails; these universes are all equally real, so no single "
          "universe of sets is the only one.", "Mw ∧ ¬Uw",
          lambda w: w["Mw"] and not w["Uw"],
          sources="Gödel 1940; Cohen 1963 (independence); Hamkins 2012 (pluralism)",
          proof="lean/AuditScience.lean: SciMain.SETPLURALISM"),
    Axiom("PLURALINDETERMINATE", "If so, the continuum hypothesis has no determinate truth value: "
          "it holds in some universes of sets and fails in others.", "Mw → ¬Cz",
          lambda w: not w["Mw"] or not w["Cz"],
          sources="Hamkins 2012",
          proof="lean/AuditScience.lean: SciMain.PLURALINDETERMINATE"),
    Axiom("SHARPCONCEPT", "The concept of a set of real numbers is exact enough to fix which sets "
          "of real numbers exist.", "Sk", lambda w: w["Sk"],
          sources="Kreisel 1967; Martin 2001"),
    Axiom("SHARPUNIVERSE", "If so, exactly one universe of sets exists, at least as far as the "
          "sets of real numbers.", "Sk → Uw", lambda w: not w["Sk"] or w["Uw"],
          sources="Zermelo 1930; Martin 2001",
          proof="lean/AuditScience.lean: SciMain.SHARPUNIVERSE"),
    Axiom("UNIVERSEDETERMINATE", "If exactly one universe of sets exists, the continuum "
          "hypothesis is either determinately true or determinately false in it.", "Uw → Cz",
          lambda w: not w["Uw"] or w["Cz"],
          proof="lean/Metaphysics.lean: Sets.UNIVERSEDETERMINATE"),
    Axiom("PLATONISMUNIVERSE", "If abstract mathematical objects exist and there are not many "
          "equally real universes of sets, exactly one universe of sets exists, and the continuum "
          "hypothesis is a question about it.", "Ao ∧ ¬Mw → Uw",
          lambda w: not (w["Ao"] and not w["Mw"]) or w["Uw"],
          sources="Gödel 1947",
          proof="lean/AuditScience.lean: SciMain.PLATONISMUNIVERSE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SETPLURALISM": "universe view: the continuum hypothesis is determinate, though the standard "
                    "axioms leave it open (Gödel 1947; Woodin 2001)",
    "PLURALINDETERMINATE": "many universes of sets, and still a determinate continuum "
                           "hypothesis",
    "SHARPCONCEPT": "set-theoretic pluralism: the concept of set is not exact, and each of its "
                    "sharpenings has its own universe (Hamkins 2012; cf. Feferman 2011)",
    "SHARPUNIVERSE": "an exact concept of a set of real numbers that still leaves "
                     "many universes",
    "UNIVERSEDETERMINATE": "exactly one universe of sets, in which the continuum hypothesis is "
                           "not determinate",
    "PLATONISMUNIVERSE": "abstract objects without a universe of sets",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
