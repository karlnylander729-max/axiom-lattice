"""Knowledge sentences cluster: contextualism, relativism, invariantism.

Imports NOBIV (atom X) and KCLOSURE from epistemology: contextualism
answers the skeptic by letting 'we know we are not brains in vats' be true
in ordinary contexts (CXANSWER, atom Xo), while in skeptical contexts the
denial NOBIV is true, so contextualists keep it and give up disquotation
(DISQUOTATION: a true 'we know ...' gives knowledge). An invariantist who
keeps the low-stakes verdict knows an ordinary fact (INVARIANTANSWER), so
by closure (KCLOSURE) knows that we are not brains in vats, or must deny
closure.
Run: uv run contextualism.py
"""
import epistemology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NOBIV, KCLOSURE = (next(a for a in epistemology.AXIOMS if a.id == i) for i in ("NOBIV", "KCLOSURE"))

ATOMS = atoms("Bl", "Bh", "Ns", "Cx", "Rx", "Dr", "X", "Xo", "Kw")

AXIOMS = [
    Axiom("LOWBANK", "When little is at stake, 'I know the bank will be open' is true.", "Bl",
          lambda w: w["Bl"],
          sources="DeRose 1992"),
    Axiom("HIGHBANK", "When much is at stake, 'I do not know the bank will be open' is true.",
          "Bh", lambda w: w["Bh"],
          sources="DeRose 1992"),
    Axiom("BANKSHIFT", "With the same evidence, both bank verdicts are true only if knowledge "
          "depends on stakes, or the truth of 'knows' differs with context.",
          "Ns ∧ ¬Cx ∧ ¬Rx → ¬(Bl ∧ Bh)",
          lambda w: not (w["Ns"] and not w["Cx"] and not w["Rx"]) or not (w["Bl"] and w["Bh"]),
          proof="lean/Reasons.lean: Bank.BANKSHIFT"),
    Axiom("PURISM", "What is at stake for someone makes no difference to whether they know.",
          "Ns", lambda w: w["Ns"]),
    Axiom("DISAGREE", "People who say 'S knows p' and 'S does not know p' in different contexts "
          "disagree with each other.", "Dr", lambda w: w["Dr"],
          sources="MacFarlane 2005"),
    Axiom("CXNODISAGREE", "If contextualism is true, they do not disagree: their sentences say "
          "different things.", "Cx → ¬Dr", lambda w: not w["Cx"] or not w["Dr"],
          sources="MacFarlane 2005",
          proof="lean/AuditEpistemology.lean: AEKnow.CXNODISAGREE"),
    Axiom("NOASSESSREL", "The truth of a sentence does not depend on the context of the one who "
          "assesses it.", "¬Rx", lambda w: not w["Rx"]),
    Axiom("CXANSWER", "If the content of 'knows' differs with the context of the speaker, then "
          "in an ordinary context a speaker says something true with 'we know we are not brains "
          "in vats'.", "Cx → Xo", lambda w: not w["Cx"] or w["Xo"],
          sources="Cohen 1988; DeRose 1995; Lewis 1996",
          proof="lean/AuditEpistemology.lean: AEKnow.CXANSWER"),
    NOBIV,
    Axiom("DISQUOTATION", "If a speaker in an ordinary context says something true with 'we "
          "know we are not brains in vats', then we know we are not brains in vats.", "Xo → X",
          lambda w: not w["Xo"] or w["X"],
          sources="Hawthorne 2004; denied by DeRose 2009",
          proof="lean/AuditEpistemology.lean: AEKnow.DISQUOTATION"),
    Axiom("INVARIANTANSWER", "If 'I know the bank will be open' is true when little is at "
          "stake, and its truth does not differ with the context of the speaker or of the one "
          "who assesses it, then we know ordinary facts about the external world.",
          "Bl ∧ ¬Cx ∧ ¬Rx → Kw",
          lambda w: not (w["Bl"] and not w["Cx"] and not w["Rx"]) or w["Kw"],
          sources="Hawthorne 2004",
          proof="lean/AuditEpistemology.lean: AEKnow.INVARIANTANSWER"),
    KCLOSURE,
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"LOWBANK"}): "skeptical invariantism: we rarely know (Unger 1975)",
    frozenset({"HIGHBANK"}): "moderate invariantism: the denial is false but apt "
                             "(Rysiew 2001; Brown 2006)",
    frozenset({"BANKSHIFT"}): "the bank cases differ in more than stakes",
    frozenset({"PURISM"}): "interest-relative invariantism (Hawthorne 2004; Stanley 2005)",
    frozenset({"DISAGREE"}): "speakers in different contexts do not disagree",
    frozenset({"CXNODISAGREE"}): "speakers disagree even if 'knows' shifts with context",
    frozenset({"NOASSESSREL"}): "relativism about knowledge sentences (MacFarlane 2005)",
}
MODIFIERS = {
    "NOBIV": "answers the skeptic: we know we are not brains in vats (Moore 1939; Pryor 2000)",
    "KCLOSURE": "closure fails: ordinary knowledge without knowing we are not brains in vats "
                "(Dretske 1970; Nozick 1981)",
    "INVARIANTANSWER": "a true low-stakes knowledge sentence without ordinary knowledge",
    "DISQUOTATION": "a true 'we know' sentence need not give knowledge",
    "CXANSWER": "the ordinary 'we know we are not brains in vats' is not true",
}
NAME = namer(LABELS, MODIFIERS)
# Named views: one per answer to the bank cases, one per answer to the skeptic.
CORES = {frozenset(k): v for k, v in [
    ({"DISAGREE", "DISQUOTATION"}, "contextualism: the speakers talk past each other (Cohen "
                                   "1988; DeRose 1995; Lewis 1996)"),
    ({"HIGHBANK"}, "moderate invariantism: the denial is false but apt (Rysiew 2001; Brown 2006)"),
    ({"PURISM"}, "interest-relative invariantism (Hawthorne 2004; Stanley 2005)"),
    ({"NOBIV"}, "common-sense knowledge answers the skeptic (Moore 1939; Pryor 2000)"),
    ({"KCLOSURE"}, "closure denial (Dretske 1970; Nozick 1981)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
