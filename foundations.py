"""Foundations of mathematics cluster: logicism, formalism, intuitionism,
set-theoretic foundations and structuralism. Each view meets its classic
objection: logicism must get infinitely many objects from logic alone;
formalism denies the mathematical truth that logicism needs; intuitionism gives up excluded middle;
set-theoretic reduction meets Benacerraf's problem that no fact fixes
which sets the numbers are. Intuitionism, set-theoretic foundations and
structuralism (for those who deny that numbers are sets) each say what
mathematics is about, so each is a rival of formalism, which says it is
about nothing (in the formulas of FORMALISM and INTUITIONISM); logicism
is its rival by LOGICNOTGAME.

Imports LEM (atom El) from logic. Shares atom Tm with mathematics.py:
formalism denies the mathematical truth that MATHKNOW and FACTIVE need.
Run: uv run foundations.py
"""
import logic
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("La", "Lo", "Fg", "Ko", "El", "Nt", "Wo", "Tm", "Us")

AXIOMS = [
    Axiom("LOGICISM", "Arithmetic is part of logic: it follows from laws of logic and definitions "
          "alone.", "La", lambda w: w["La"],
          sources="Frege 1884; Whitehead & Russell 1910"),
    Axiom("LOGICINFINITY", "If so, logic alone proves that infinitely many things exist, since "
          "every number has a successor.", "La → Lo", lambda w: not w["La"] or w["Lo"],
          sources="Frege 1884; Russell 1919, ch. 13",
          proof="lean/AuditScience.lean: SciFound.LOGICINFINITY"),
    Axiom("LOGICNOEXISTENCE", 'Logic alone does not prove that infinitely many things exist.', "¬Lo",
          lambda w: not w["Lo"],
          sources="Russell 1919, ch. 13; Boolos 1997"),
    Axiom("FORMALISM", "Mathematics is a game played with symbols by rules, and its statements are not about anything: numbers are not sets, and mathematics is not about structures.", "Fg ∧ ¬Nt ∧ ¬Us",
          lambda w: w["Fg"] and not w["Nt"] and not w["Us"],
          sources="Heine 1872; Thomae 1898 (game formalism, as attacked by Frege 1903); "
                  "cf. Hilbert 1926 (for the ideal part); cf. Curry 1951",
          proof="lean/AuditScience.lean: SciFound.FORMALISM"),
    Axiom("LOGICNOTGAME", "Arithmetic is not both part of logic and a game about nothing: laws of "
          "logic are literally true.", "¬(La ∧ Fg)", lambda w: not (w["La"] and w["Fg"]),
          sources="Frege 1903, §86-137 (against formalism)"),
    Axiom("INTUITIONISM", 'A mathematical statement is true only if it has a constructive proof. Mathematics is not a game played with symbols by rules whose statements are about nothing, and not every mathematical object is a set.', "Ko ∧ ¬Fg ∧ ¬Nt",
          lambda w: w["Ko"] and not w["Fg"] and not w["Nt"],
          sources="Brouwer 1908; Heyting 1930",
          proof="lean/AuditScience.lean: SciFound.INTUITIONISM"),
    Axiom("INTUITIONISTLEM", "If so, excluded middle is not a law of logic: we have no "
          "construction that proves or refutes every statement.", "Ko → ¬El",
          lambda w: not w["Ko"] or not w["El"],
          sources="Brouwer 1908; Dummett 1975",
          proof="lean/AuditScience.lean: SciFound.INTUITIONISTLEM"),
    logic.LEM,
    Axiom("SETFOUNDATION", "Every mathematical object, the numbers included, is a set.", "Nt",
          lambda w: w["Nt"],
          sources="Zermelo 1908; Maddy 1997"),
    Axiom("WHICHSETS", "If the numbers are sets, some fact fixes which sets they are.", "Nt → Wo",
          lambda w: not w["Nt"] or w["Wo"],
          sources="Benacerraf 1965",
          proof="lean/AuditScience.lean: SciFound.WHICHSETS"),
    Axiom("NOFACT", "No fact fixes which sets the numbers are: rival ways of building them from "
          "sets serve arithmetic equally well.", "¬Wo", lambda w: not w["Wo"],
          sources="Benacerraf 1965"),
    Axiom("STRUCTURALISM", 'Mathematics is about structures: a number is a place in a structure. Not every mathematical object is a set, and some mathematical statements are true without a constructive proof.', "Us ∧ ¬Nt ∧ ¬Ko",
          lambda w: w["Us"] and not w["Nt"] and not w["Ko"],
          sources="Benacerraf 1965; Resnik 1997; Shapiro 1997",
          proof="lean/AuditScience.lean: SciFound.STRUCTURALISM"),
    Axiom("LOGICNOTSTRUCT", "Arithmetic is not both part of logic and about mere places in a "
          "structure: logicism takes numbers to be logical objects.", "¬(La ∧ Us)",
          lambda w: not (w["La"] and w["Us"]),
          sources="Frege 1884; Hale & Wright 2001",
          proof="lean/AuditScience.lean: SciFound.LOGICNOTSTRUCT"),
    Axiom("FORMALISMNOTRUTH", "If mathematics is a game about nothing, mathematical statements are "
          "not literally true.", "Fg → ¬Tm", lambda w: not w["Fg"] or not w["Tm"],
          sources="Frege 1903, §86-137",
          proof="lean/Logic.lean: Math.FORMALISMNOTRUTH"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LOGICISM": "arithmetic is not logic",
    "LOGICINFINITY": "logic does not prove infinitely many things",
    "LOGICNOEXISTENCE": "logic with abstraction principles proves that the numbers exist",
    "FORMALISM": "mathematics is about something",
    "LOGICNOTGAME": "arithmetic as both logic and a game",
    "INTUITIONISM": "proofs need not be constructive",
    "INTUITIONISTLEM": "constructive truth with excluded middle",
    "LEM": "excluded middle fails",
    "SETFOUNDATION": "the numbers are not sets",
    "WHICHSETS": "which sets the numbers are is a free choice",
    "NOFACT": "a fact fixes which sets the numbers are",
    "STRUCTURALISM": "numbers are not places in a structure",
    "LOGICNOTSTRUCT": "numbers as both logical objects and places in a structure",
    "FORMALISMNOTRUTH": "a game about nothing whose statements are literally true",
}.items()}
# Doctrine names only on exact combinations (label rule).
LABELS |= {frozenset(k): v for k, v in [
    ({"LOGICISM", "INTUITIONISM", "SETFOUNDATION", "STRUCTURALISM"},
     "formalism: mathematics is a game with symbols (Heine 1872; Thomae 1898)"),
    ({"LOGICISM", "FORMALISM", "INTUITIONISM", "SETFOUNDATION"},
     "structuralism: numbers are places in a structure (Benacerraf 1965; Shapiro 1997)"),
    ({"FORMALISM", "LEM", "SETFOUNDATION", "STRUCTURALISM"},
     "intuitionism: constructive proof, no excluded middle, numbers as mental constructions "
     "(Brouwer 1908; Heyting 1930)"),
    ({"FORMALISM", "INTUITIONISM", "STRUCTURALISM", "WHICHSETS"},
     "set-theoretic foundations: numbers are sets, and which sets is a free choice "
     "(Zermelo 1908; Quine 1960)"),
    ({"FORMALISM", "INTUITIONISM", "STRUCTURALISM", "NOFACT"},
     "set-theoretic reduction: a fact fixes which sets the numbers are"),
    ({"LOGICNOEXISTENCE", "FORMALISM", "INTUITIONISM", "SETFOUNDATION", "STRUCTURALISM"},
     "logicism: arithmetic is logic, and numbers are logical objects (Frege 1884; "
     "neo-logicism: C. Wright 1983; Hale & Wright 2001)"),
]}
NAME = namer(LABELS)
# Named doctrines that also reject logicism, keyed by the axioms they drop.
CORES = {frozenset(k): LABELS[frozenset(k - {"LOGICISM"})] for k in [
    {"LOGICISM", "FORMALISM", "LEM", "SETFOUNDATION", "STRUCTURALISM"},
    {"LOGICISM", "FORMALISM", "INTUITIONISM", "STRUCTURALISM", "WHICHSETS"},
    {"LOGICISM", "FORMALISM", "INTUITIONISM", "STRUCTURALISM", "NOFACT"},
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
