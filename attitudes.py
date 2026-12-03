"""Propositional attitudes cluster: what is it to believe? Encodes the
survey answers (representational, dispositional, phenomenal, nonexistent)
as rival natures of belief, each facing a classic case, plus the
eliminativist argument from the falsity of folk psychology and the reply
that eliminativism defeats itself.

Shares UNCONSCIOUSCONTENT (atom Uc) with intentionality.
Run: uv run attitudes.py
"""
import intentionality
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

UNCONSCIOUSCONTENT = next(a for a in intentionality.AXIOMS if a.id == "UNCONSCIOUSCONTENT")

ATOMS = atoms("Ba", "Fy", "Rk", "Dj", "Hj", "Nx", "Bz", "Uc")

AXIOMS = [
    Axiom("BELIEFSEXIST", "To assert any theory, eliminativism included, is to express a belief, "
          "so beliefs exist.", "Ba", lambda w: w["Ba"],
          sources="Baker 1987; Boghossian 1990"),
    Axiom("FOLKFALSE", "Folk psychology is a false theory: it has not grown, and it fails to "
          "explain sleep, learning and mental disease.", "Fy", lambda w: w["Fy"],
          sources="Churchland 1981"),
    Axiom("ELIMINATION", "The things a false theory posits do not exist.", "Fy → ¬Ba",
          lambda w: not w["Fy"] or not w["Ba"],
          sources="Churchland 1981; denied by Stich 1996",
          proof="lean/AuditMind.lean: MindAudit.ELIMINATION"),
    Axiom("BELIEFNATURE", "If beliefs exist, to have one is to have a stored internal "
          "representation, a pattern of dispositions, or a state with phenomenal character.",
          "Ba → Rk ∨ Dj ∨ Hj", lambda w: not w["Ba"] or w["Rk"] or w["Dj"] or w["Hj"],
          proof="lean/AuditMind.lean: MindAudit.BELIEFNATURE"),
    Axiom("CHESSPROGRAM", "A chess program can believe that it ought to move its queen out early "
          "without storing any representation with that content.", "Nx", lambda w: w["Nx"],
          sources="Dennett 1978"),
    Axiom("CHESSREPRESENT", "If so, not every belief is a stored internal representation.",
          "Nx → ¬Rk", lambda w: not w["Nx"] or not w["Rk"],
          proof="lean/Experience.lean: Belief.CHESSREPRESENT"),
    Axiom("PARALYSIS", "A completely paralysed person, with no disposition to behave in any way, "
          "can still have beliefs.", "Bz", lambda w: w["Bz"],
          sources="cf. Putnam 1963 (super-Spartans, for pain)"),
    Axiom("PARALYSISDISPOSITION", "If so, to believe is not to have a pattern of dispositions.",
          "Bz → ¬Dj", lambda w: not w["Bz"] or not w["Dj"],
          proof="lean/AuditMind.lean: MindAudit.PARALYSISDISPOSITION"),
    UNCONSCIOUSCONTENT,
    Axiom("SLEEPBELIEF", 'If unconscious states can have content of their own, a belief is not a state with phenomenal character: beliefs persist through dreamless sleep.', "Uc → ¬Hj", lambda w: not w["Uc"] or not w["Hj"],
          proof="lean/AuditMind.lean: MindAudit.SLEEPBELIEF"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {frozenset({k}): v for k, v in {
    "BELIEFSEXIST": "nonexistent: eliminativism (Churchland 1981)",
    "CHESSPROGRAM": "representational: the chess program has no such belief (Fodor 1975; Fodor "
                    "1987)",
    "CHESSREPRESENT": "representational: the belief is stored only implicitly",
    "PARALYSIS": "dispositional: without dispositions to behave there is no belief (Ryle 1949)",
    "PARALYSISDISPOSITION": "dispositional: dispositions to feel and think count too "
                            "(Schwitzgebel 2002)",
    "UNCONSCIOUSCONTENT": "phenomenal: standing beliefs are only dispositions to conscious "
                          "thought (cognitive phenomenology: G. Strawson 1994; Kriegel 2011; cf. Pitt 2004)",
    "SLEEPBELIEF": "phenomenal view that admits beliefs during dreamless sleep",
    "BELIEFNATURE": "beliefs exist but have some other nature",
}.items()}
MODIFIERS = {
    "FOLKFALSE": "folk psychology is not a false theory",
    "ELIMINATION": "a false folk theory can still refer",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop: what a belief is, then folk psychology.
CORES = {frozenset(k): v for k, v in [
    ({"CHESSPROGRAM"}, LABELS[frozenset({"CHESSPROGRAM"})]),
    ({"CHESSREPRESENT"}, LABELS[frozenset({"CHESSREPRESENT"})]),
    ({"PARALYSIS"}, LABELS[frozenset({"PARALYSIS"})]),
    ({"PARALYSISDISPOSITION"}, LABELS[frozenset({"PARALYSISDISPOSITION"})]),
    ({"UNCONSCIOUSCONTENT"}, LABELS[frozenset({"UNCONSCIOUSCONTENT"})]),
    ({"BELIEFNATURE"}, "interpretationism: to believe is to be best interpreted as believing "
                       "(Dennett 1987; Davidson 1984)"),
    # Two views share this drop: folk psychology is a largely true theory, or it is no theory
    # (we read minds by simulation); the name says only what both hold.
    ({"FOLKFALSE"}, "folk psychology is not a false theory (a largely true theory: Horgan & "
                    "Woodward 1985; Fodor 1987; simulation, not a theory: Gordon 1986; Goldman "
                    "2006)"),
    ({"ELIMINATION"}, "a false folk theory can still refer (Stich 1996)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
