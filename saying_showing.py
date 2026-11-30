"""Limits of logic cluster: what can be said and what can only be shown.
Encodes the picture theory, the thesis that logical form cannot be
depicted, the self-application that makes the theory itself senseless,
and the split between ineffability and resolute readings.

No shared atoms: the nearest relatives (Tarski's hierarchy in truth,
verification in metaontology) make different claims.
Run: uv run saying_showing.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Pj", "Lf", "Fh", "Tq", "Ih")

AXIOMS = [
    Axiom("PICTURE", "A sentence has sense only if it depicts a possible state of affairs by "
          "sharing its logical form.", "Pj", lambda w: w["Pj"],
          sources="Wittgenstein 1921 (2.18, 4.01)"),
    Axiom("FORMUNSAYABLE", "No sentence can depict the logical form that it shares with what it "
          "depicts: to do so it would have to stand outside logic.", "Lf", lambda w: w["Lf"],
          sources="Wittgenstein 1921 (2.172, 4.12)"),
    Axiom("FORMSENSELESS", "So sentences about logical form have no sense: logical form shows "
          "itself, but cannot be said.", "Pj ∧ Lf → ¬Fh",
          lambda w: not (w["Pj"] and w["Lf"]) or not w["Fh"],
          sources="Wittgenstein 1921 (4.121)",
          proof="lean/AuditLanguage.lean: LangShow.FORMSENSELESS"),
    Axiom("SELFAPPLICATION", "The picture theory is made of sentences about logical form, so if "
          "those have no sense, neither does the theory.", "¬Fh → ¬Tq",
          lambda w: w["Fh"] or not w["Tq"],
          sources="Wittgenstein 1921 (6.54)",
          proof="lean/AuditLanguage.lean: LangShow.SELFAPPLICATION"),
    Axiom("SENSELESSEMPTY", "What has no sense conveys no insight: what we cannot say we cannot "
          "whistle either.", "¬Tq → ¬Ih", lambda w: w["Tq"] or not w["Ih"],
          sources="Ramsey 1931",
          proof="lean/AuditLanguage.lean: LangShow.SENSELESSEMPTY"),
    Axiom("INSIGHT", "The picture theory conveys insight into the nature of language and logic.",
          "Ih", lambda w: w["Ih"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PICTURE": "sense is not picturing: meaning is use (Wittgenstein 1953)",
    "FORMUNSAYABLE": "logical form can be said, in a metalanguage or by coding (Russell 1922; "
                     "Carnap 1934)",
    "FORMSENSELESS": "sentences about form have a sense of their own kind",
    "SELFAPPLICATION": "the theory escapes its own limits",
    "SENSELESSEMPTY": "ineffability reading: nonsense can show what cannot be said (Anscombe "
                      "1959; Geach 1976; Hacker 2000)",
    "INSIGHT": "resolute reading: the theory conveys no doctrine; its sentences are plain "
               "nonsense, and the point is to recognize them as nonsense (Diamond 1988; Conant "
               "2002)",
}.items()}
NAME = namer(LABELS)
# The elucidation reply has no sure holder as a whole position: a label, not a view.
UNNAMED = {frozenset({"SELFAPPLICATION"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
