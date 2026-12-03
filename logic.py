"""Logic cluster: classical or non-classical? Classical logic keeps
excluded middle and explosion. Three pressures push against it: the liar
(with transparent truth, excluded middle yields a true contradiction,
and explosion then makes every statement true), the sorites (with heaps,
excluded middle yields a number n where n + 1 grains make a heap and n
grains do not) and anti-exceptionalism (if the laws of
logic could be revised because of experience, excluded middle is not
known a priori).
Intuitionism, the fourth pressure, is in foundations.py, which imports
LEM.

Imports LIARMEANS and TSCHEMA (atoms Lm, Ts) from truth, and HEAPS and
TOLERANCE (atoms Hp, Sh) from vagueness, and REVISABLE (atom Im) from
apriori. Anti-exceptionalism (Xl) is not asserted on its own: it
follows from universal revisability (REVISABLELOGIC).
Run: uv run logic.py
"""
import apriori
import truth
import vagueness
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


def _get(cluster, axiom_id):
    return next(a for a in cluster.AXIOMS if a.id == axiom_id)


LEM = Axiom("LEM", "Excluded middle is a law of logic: 'S or not S' holds for every statement S.",
            "El", lambda w: w["El"],
            sources="Aristotle, Metaphysics IV; Frege 1879")

ATOMS = atoms("El", "Ec", "Xc", "Lm", "Ts", "Hp", "Sh", "Xl", "Im")

AXIOMS = [
    LEM,
    Axiom("EXPLOSION", "Explosion is a law of logic: from a contradiction, every statement "
          "follows.", "Ec", lambda w: w["Ec"]),
    _get(truth, "LIARMEANS"),
    _get(truth, "TSCHEMA"),
    Axiom("LIARCONTRADICTION", "With excluded middle, a meaningful liar sentence and transparent "
          "truth, the liar is both true and false, so some contradiction is true.",
          "Lm ∧ Ts ∧ El → Xc",
          lambda w: not (w["Lm"] and w["Ts"] and w["El"]) or w["Xc"],
          sources="Priest 2006; Field 2008",
          proof="lean/Logic.lean: Truth.LIARCONTRADICTION"),
    Axiom("NOTRIVIALITY", "If explosion is a law, no contradiction is true: otherwise every "
          "statement would be true.", "Ec → ¬Xc", lambda w: not w["Ec"] or not w["Xc"],
          proof="lean/Logic.lean: Truth.NOTRIVIALITY"),
    _get(vagueness, "HEAPS"),
    _get(vagueness, "TOLERANCE"),
    Axiom("SORITESLEM", "With excluded middle, if heaps exist, then for some number n, n + 1 "
          "grains make a heap and n grains do not: classical reasoning from 'not every grain is "
          "tolerated' proves this.",
          "El ∧ Hp → Sh", lambda w: not (w["El"] and w["Hp"]) or w["Sh"],
          sources="Williamson 1994; Wright 2001",
          proof="lean/Logic.lean: Truth.SORITESLEM"),
    Axiom("EXCEPTIONALISM", "If excluded middle is a law of logic, it is known a priori, and no "
          "experience could rationally revise it.", "El → ¬Xl",
          lambda w: not w["El"] or not w["Xl"],
          sources="Quine 1951 and Williamson 2017 (who deny it)",
          proof="lean/AuditLanguage.lean: LangExcept.EXCEPTIONALISM"),
    Axiom("REVISABLELOGIC", "If any statement could rationally be revised because of experience, "
          "so could the laws of logic.", "Im → Xl", lambda w: not w["Im"] or w["Xl"],
          sources="Quine 1951; cf. Williamson 2017; Hjortland 2017",
          proof="lean/Logic.lean: Revision.REVISABLELOGIC"),
    _get(apriori, "REVISABLE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LEM": "non-classical logic without excluded middle (intuitionistic or paracomplete: Brouwer "
           "1908; Kripke 1975; Field 2008)",
    "EXPLOSION": "paraconsistent logic: explosion fails",
    "LIARMEANS": "classical logic: the liar is meaningless",
    "TSCHEMA": "restricted truth: 'S is true' and S are not always intersubstitutable",
    "LIARCONTRADICTION": "substructural logic: the liar reasoning uses a structural rule, such as "
                         "contraction or cut, that fails (Zardini 2011; Ripley 2013)",
    "NOTRIVIALITY": "trivialism: every statement is true (Kabay 2010)",
    "HEAPS": "no heaps (nihilism about vague objects: Unger 1979)",
    "TOLERANCE": "the tolerance premise is false: for some number n, n + 1 grains make a heap "
                 "and n grains do not",
    "SORITESLEM": "excluded middle and heaps, yet no number n where n + 1 grains make a heap and "
                  "n grains do not",
    "EXCEPTIONALISM": "anti-exceptionalism: logic is revised as science is, and may stay classical "
                      "(Quine 1951; Williamson 2017; Hjortland 2017)",
    "REVISABLELOGIC": "any statement could be revised, except the laws of logic",
    "REVISABLE": "some truths cannot be revised, the laws of logic among them (Putnam 1978)",
}.items()}
NAME = namer(LABELS)
# Named views: one per answer to the liar, to the sorites, and to revising logic.
CORES = {frozenset(k): v for k, v in [
    ({"TSCHEMA"}, "the hierarchy of truth predicates (Tarski 1933)"),
    ({"EXPLOSION"}, "dialetheism (Priest 2006)"),
    ({"LIARCONTRADICTION"}, "substructural theories of truth (Zardini 2011; Ripley 2013)"),
    ({"NOTRIVIALITY"}, "trivialism (Kabay 2010)"),
    ({"TOLERANCE"}, ("epistemicism (Williamson 1994)", "supervaluationism (Fine 1975; Keefe 2000)")),
    ({"HEAPS"}, "nihilism about vague objects (Unger 1979)"),
    ({"REVISABLE"}, "exceptionalism about logic (Frege 1893)"),
    ({"EXCEPTIONALISM"}, "anti-exceptionalism about logic (Quine 1951; Williamson 2017; "
                         "Hjortland 2017)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
