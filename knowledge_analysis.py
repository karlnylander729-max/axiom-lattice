"""Analysis of knowledge cluster: Gettier cases, repairs and knowledge first.

Imports EXTKNOW (atom Kw) from epistemology: infallibilism escapes Gettier
cases only at the price of most external-world knowledge.
Run: uv run knowledge_analysis.py
"""
import epistemology
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

EXTKNOW = next(a for a in epistemology.AXIOMS if a.id == "EXTKNOW")

ATOMS = atoms("Fj", "Gl", "Br", "Jk", "Nl", "An", "Ks", "Kw")

AXIOMS = [
    Axiom("FALLIBLE", "A justified belief can be false (fallibilism).", "Fj",
          lambda w: w["Fj"]),
    Axiom("GETTIERCASE", "If justification is fallible, some justified true beliefs are true "
          "only by luck (Gettier cases).", "Fj → Gl", lambda w: not w["Fj"] or w["Gl"],
          sources="Gettier 1963; Zagzebski 1994",
          proof="lean/AuditEpistemology.lean: AEKnow.GETTIERCASE"),
    Axiom("BARNCASE", "If justification is fallible, some justified true beliefs inferred from "
          "no false belief are true only by luck (fake-barn cases).", "Fj → Br",
          lambda w: not w["Fj"] or w["Br"],
          sources="Goldman 1976",
          proof="lean/AuditEpistemology.lean: AEKnow.BARNCASE"),
    Axiom("ANTILUCK", "A belief true only by luck is not knowledge: Gettier cases refute the "
          "JTB analysis, and fake-barn cases refute both it and no false lemmas.",
          "¬(Gl ∧ Jk) ∧ ¬(Br ∧ (Jk ∨ Nl))",
          lambda w: not (w["Gl"] and w["Jk"]) and not (w["Br"] and (w["Jk"] or w["Nl"])),
          proof="lean/AuditEpistemology.lean: AEKnow.ANTILUCK"),
    Axiom("JTB", "Knowledge has an analysis: it is justified true belief.", "An ∧ Jk",
          lambda w: w["An"] and w["Jk"],
          proof="lean/AuditEpistemology.lean: AEKnow.JTB"),
    Axiom("NOFALSELEMMA", "Knowledge has an analysis: it is justified true belief with no "
          "false lemmas.", "An ∧ Nl", lambda w: w["An"] and w["Nl"],
          sources="Clark 1963",
          proof="lean/AuditEpistemology.lean: AEKnow.NOFALSELEMMA"),
    Axiom("ANALYSABLE", "Knowledge can be analysed into true belief plus further conditions.",
          "An", lambda w: w["An"]),
    Axiom("KMENTAL", "Knowing is itself a mental state.", "Ks", lambda w: w["Ks"],
          sources="Williamson 2000"),
    Axiom("NOCONJANALYSIS", "A mental state has no analysis into belief plus truth plus further "
          "conditions, since truth is not mental.", "Ks → ¬An",
          lambda w: not w["Ks"] or not w["An"],
          sources="Williamson 2000",
          proof="lean/AuditEpistemology.lean: AEKnow.NOCONJANALYSIS"),
    Axiom("INFALLSKEP", "If justification must guarantee truth, we know little about the "
          "external world.", "Fj ∨ ¬Kw", lambda w: w["Fj"] or not w["Kw"],
          proof="lean/AuditEpistemology.lean: AEKnow.INFALLSKEP"),
    EXTKNOW,
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"ANTILUCK"}): "justified true belief: lucky true belief can be knowledge "
                             "(Hetherington 2001; cf. Weatherson 2003)",
    frozenset({"GETTIERCASE", "BARNCASE"}): "justified true belief: fallible justification "
                                           "without luck cases",
    frozenset({"FALLIBLE"}): "justified true belief with infallible justification",
    frozenset({"BARNCASE", "JTB"}): "no false lemmas: no fake-barn cases (cf. Clark 1963)",
    frozenset({"JTB", "NOFALSELEMMA"}): "another analysis, e.g. reliability, sensitivity, safety "
                                       "or virtue",
    frozenset({"JTB", "NOFALSELEMMA", "ANALYSABLE"}): "knowledge first: knowledge has no "
                                                     "analysis (Williamson 2000)",
}
MODIFIERS = {
    "NOCONJANALYSIS": "knowing is a mental state with an analysis",
    "KMENTAL": "knowing is not itself a mental state",
    "INFALLSKEP": "infallible justification for ordinary beliefs (McDowell 1982)",
    "EXTKNOW": "external-world skepticism",
}
NAME = namer(LABELS, MODIFIERS)
# Named views: each analysis that knowing is not itself a mental state; skeptic answers.
CORES = {frozenset(k): v for k, v in [
    ({"ANTILUCK", "KMENTAL"}, "the justified true belief analysis (Hetherington 2001; "
                              "Weatherson 2003)"),
    ({"BARNCASE", "JTB", "KMENTAL"}, "the no-false-lemmas analysis (Clark 1963)"),
    # The atoms do not tell these four analyses apart: each keeps the fake-barn verdict.
    ({"JTB", "NOFALSELEMMA", "KMENTAL"}, (
        "reliabilism about knowledge (Goldman 1967; Goldman 1976)",
        "the sensitivity analysis (Nozick 1981)",
        "the safety analysis (Sosa 1999; Pritchard 2005)",
        "virtue epistemology (Zagzebski 1996)")),
    ({"FALLIBLE", "KMENTAL"}, "infallibilism (Dutant 2016)"),
    ({"EXTKNOW"}, "external-world skepticism (Unger 1975)"),
    ({"INFALLSKEP"}, "epistemological disjunctivism (McDowell 1982; Pritchard 2012)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
