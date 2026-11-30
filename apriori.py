"""A priori knowledge cluster: empiricism, rationalism, analyticity, innate concepts.

Imports MATHKNOW (atom Km) from mathematics: mathematics is the standard
case of a priori knowledge. Run: uv run apriori.py
"""
import mathematics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

MATHKNOW = next(a for a in mathematics.AXIOMS if a.id == "MATHKNOW")

ATOMS = atoms("Km", "Ap", "Ad", "Ys", "Im", "Hy", "Ni")

AXIOMS = [
    MATHKNOW,
    Axiom("MATHAP", "Mathematical knowledge is a priori.", "Km → Ap",
          lambda w: not w["Km"] or w["Ap"],
          sources="Kant 1781; Frege 1884",
          proof="lean/AuditEpistemology.lean: AEApriori.MATHAP"),
    Axiom("MATHSYNTHETIC", "Mathematics is synthetic: if we have mathematical knowledge and some "
          "a priori knowledge, some a priori knowledge is of synthetic truths.", "Km ∧ Ap → Ys",
          lambda w: not (w["Km"] and w["Ap"]) or w["Ys"],
          sources="Kant 1781; denied by Ayer 1936",
          proof="lean/AuditEpistemology.lean: AEApriori.MATHSYNTHETIC"),
    Axiom("EMPIRICISM", "No a priori knowledge is of synthetic truths: all a priori knowledge is "
          "of analytic truths (moderate empiricism).", "¬Ys", lambda w: not w["Ys"],
          sources="Ayer 1936",
          proof="lean/AuditEpistemology.lean: AEApriori.EMPIRICISM"),
    Axiom("APDISTINCTION", "If we have some a priori knowledge, a principled distinction exists "
          "between analytic and synthetic truths.", "Ap → Ad",
          lambda w: not w["Ap"] or w["Ad"],
          sources="Kant 1781; Ayer 1936",
          proof="lean/AuditEpistemology.lean: AEApriori.APDISTINCTION"),
    Axiom("REVISABLE", "Any statement could rationally be revised because of experience.", "Im",
          lambda w: w["Im"],
          sources="Quine 1951"),
    Axiom("ANALYTICFIXED", "Analytic truths could not rationally be revised because of "
          "experience.", "Ad → ¬Im", lambda w: not w["Ad"] or not w["Im"],
          sources="Quine 1951 (as the view he attacks)",
          proof="lean/AuditEpistemology.lean: AEApriori.ANALYTICFIXED"),
    Axiom("APUNREV", "A priori knowledge could not rationally be revised because of "
          "experience.", "Ap → ¬Im", lambda w: not w["Ap"] or not w["Im"],
          sources="Kitcher 1980",
          proof="lean/AuditEpistemology.lean: AEApriori.APUNREV"),
    Axiom("CONCEPTLEARN", "Learning a concept is testing a hypothesis that already uses that "
          "concept.", "Hy", lambda w: w["Hy"],
          sources="Fodor 1975"),
    Axiom("LEARNNATIVE", "If so, concepts that are not built from others are innate.",
          "Hy → Ni", lambda w: not w["Hy"] or w["Ni"],
          sources="Fodor 1975; Fodor 1981",
          proof="lean/AuditEpistemology.lean: AEConcepts.LEARNNATIVE"),
    Axiom("CONCEPTEMP", "All concepts come from experience (concept empiricism).", "¬Ni",
          lambda w: not w["Ni"],
          sources="Locke 1690; Prinz 2002"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "MATHKNOW": "no mathematical knowledge",
    "MATHAP": "radical empiricism: mathematics is empirical (Mill 1843; Quine 1951)",
    "MATHSYNTHETIC": "mathematics is analytic",
    "EMPIRICISM": "some a priori knowledge is of synthetic truths",
    "APDISTINCTION": "a priori knowledge without a principled analytic-synthetic distinction",
    "REVISABLE": "some truths are immune to revision (Putnam 1978)",
    "ANALYTICFIXED": "analytic truths can be revised, by a change of language (Carnap 1950; "
                     "Grice & Strawson 1956)",
    "APUNREV": "a priori knowledge can be revised (BonJour 1998; Casullo 2003)",
    "CONCEPTLEARN": "concepts can be learned without already having them (Carey 2009)",
    "LEARNNATIVE": "concepts are acquired but not learned (Fodor 1998)",
    "CONCEPTEMP": "concept nativism (Fodor 1975, 1981)",
}.items()}
NAME = namer(LABELS)
# Named views: one per answer on mathematical knowledge. The synthetic a priori (Ys) splits the
# views that keep a priori mathematics: logical empiricism and Carnap's frameworks take it as
# analytic; Kant, Reichenbach and BonJour as synthetic.
CORES = {frozenset(k): v for k, v in [
    ({"MATHAP"}, "radical empiricism: mathematics is empirical (Mill 1843; Quine 1951)"),
    ({"REVISABLE", "MATHSYNTHETIC"}, "mathematics is analytic a priori (logicism: Frege 1884; "
                                     "logical empiricism: Ayer 1936)"),
    ({"REVISABLE", "EMPIRICISM"}, "classical rationalism: mathematics is synthetic a priori "
                                  "(Kant 1781)"),
    ({"ANALYTICFIXED", "APUNREV", "MATHSYNTHETIC"}, "the relativized a priori: analytic "
                                                    "frameworks (Carnap 1950)"),
    ({"ANALYTICFIXED", "APUNREV", "EMPIRICISM"}, "the relativized a priori: constitutive "
                                                 "principles (Reichenbach 1920; Friedman 2001)"),
    ({"REVISABLE", "EMPIRICISM", "APUNREV"}, "moderate rationalism: synthetic a priori knowledge "
                                             "that experience can correct (BonJour 1998)"),
    ({"MATHKNOW"}, "mathematical fictionalism (Field 1980)"),
]}
# Where concepts come from is a separate question: its answer is a side line under the view
# on mathematics, so each view's name shows once (its versions differ in this line).
SIDE = {frozenset(k): v for k, v in [
    ({"CONCEPTEMP"}, "concept nativism (Fodor 1975, 1981)"),
    ({"CONCEPTLEARN"}, "concept empiricism (Locke 1690; Prinz 2002)"),
    ({"LEARNNATIVE"}, "concepts are acquired but not learned (Fodor 1998)"),
]}
# BonJour 1998 keeps the analytic-synthetic distinction and rejects Quine's claim that any
# statement could be revised by experience (REVISABLE), like Kant; unlike Kant, he holds that
# experience can correct a priori justification (he rejects APUNREV, a variant core).
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"REVISABLE", "EMPIRICISM", "APUNREV"}, {"APUNREV"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
