"""Veil of ignorance cluster: Rawls vs Harsanyi.

Shares ACTCONS (atom Ac) with normative ethics. Run: uv run veil.py
"""
import ethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ACTCONS = next(a for a in ethics.AXIOMS if a.id == "ACTCONS")

ATOMS = atoms("Vi", "Mx", "Ut", "Ac", "Pk", "Wf")

AXIOMS = [
    Axiom("VEIL", "The just principles are those chosen behind a veil of ignorance.",
          "Vi", lambda w: w["Vi"],
          sources="Rawls 1971"),
    Axiom("MAXIMIN", "Maximin is the rational rule behind the veil.", "Mx",
          lambda w: w["Mx"],
          sources="Rawls 1971"),
    Axiom("VEILMAX", "Veil + maximin choose the difference principle, not aggregate "
          "well-being.",
          "Vi ∧ Mx → ¬Ut", lambda w: not (w["Vi"] and w["Mx"]) or not w["Ut"],
          proof="lean/AuditSocial.lean: Justice.VEILMAX"),
    Axiom("CONSJUST", "If act consequentialism and welfarism hold, justice maximizes "
          "aggregate well-being.", "Ac ∧ Wf → Ut",
          lambda w: not (w["Ac"] and w["Wf"]) or w["Ut"],
          proof="lean/AuditSocial.lean: Justice.CONSJUST"),
    Axiom("WELFARIST", "The best outcome has the most aggregate well-being.", "Wf",
          lambda w: w["Wf"]),
    ACTCONS,
    Axiom("MAXIMINCOND", "Maximin is rational only if probabilities are unknown.", "Mx → Pk",
          lambda w: not w["Mx"] or w["Pk"],
          proof="lean/AuditSocial.lean: Justice.MAXIMINCOND"),
    Axiom("EQUIPROB", "Behind the veil, the parties can use equal probabilities.",
          "¬Pk", lambda w: not w["Pk"],
          sources="Harsanyi 1953"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "VEIL": "justice is not what the veil chooses (Nozick 1974)",
    "MAXIMIN": "the parties maximize expected (average) utility behind the veil (Harsanyi 1955; "
               "Harsanyi 1977)",
    "VEILMAX": "maximin behind the veil still favours aggregate well-being",
    "CONSJUST": "consequentialism with non-utilitarian justice",
    "WELFARIST": "prioritarian or egalitarian consequentialism (Parfit 1991)",
    "ACTCONS": "non-consequentialism",
    "MAXIMINCOND": "maximin is rational even with probabilities",
    "EQUIPROB": "a thick veil: no probabilities (Rawls 1971)",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"ACTCONS", "EQUIPROB"}, "justice as fairness (Rawls 1971)"),
    ({"WELFARIST"}, "prioritarian or egalitarian consequentialism (Parfit 1991)"),
    ({"VEIL"}, "justice is not what the veil chooses (Nozick 1974)"),
    ({"EQUIPROB"}, "a thick veil: no probabilities (Rawls 1971)"),
]}
# Claims the holders of a named view reject although keeping them is consistent.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"ACTCONS", "EQUIPROB"}, {"WELFARIST"}),  # Rawls 1971 rejects aggregate well-being as the good
    # Harsanyi 1977 (cited on the view): rule utilitarianism, not act consequentialism
    ({"MAXIMIN"}, {"ACTCONS"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
