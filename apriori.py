"""A priori knowledge cluster: empiricism, rationalism, analyticity, innate concepts.

Imports MATHKNOW (atom Km) from mathematics: mathematics is the standard
case of a priori knowledge. Run: uv run apriori.py
"""
import mathematics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

MATHKNOW = next(a for a in mathematics.AXIOMS if a.id == "MATHKNOW")

ATOMS = atoms("Km", "Ap", "Ad", "Im", "Hy", "Ni")

AXIOMS = [
    MATHKNOW,
    Axiom("MATHAP", "Mathematical knowledge is a priori.", "Km → Ap",
          lambda w: not w["Km"] or w["Ap"],
          sources="Kant 1781; Frege 1884",
          proof="lean/AuditEpistemology.lean: AEApriori.MATHAP"),
    Axiom("EMPIRICISM", "All a priori knowledge is of analytic truths, so a priori knowledge "
          "needs the analytic-synthetic distinction (moderate empiricism).", "Ap → Ad",
          lambda w: not w["Ap"] or w["Ad"],
          sources="Ayer 1936",
          proof="lean/AuditEpistemology.lean: AEApriori.EMPIRICISM"),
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
    "EMPIRICISM": "rationalism: synthetic a priori knowledge (BonJour 1998)",
    "REVISABLE": "some truths are immune to revision (Putnam 1978)",
    "ANALYTICFIXED": "analytic truths can be revised, by a change of language (Carnap 1950; "
                     "Grice & Strawson 1956)",
    "APUNREV": "a priori knowledge can be revised (BonJour 1998; Casullo 2003)",
    "CONCEPTLEARN": "concepts can be learned without already having them (Carey 2009)",
    "LEARNNATIVE": "concepts are acquired but not learned (Fodor 1998)",
    "CONCEPTEMP": "concept nativism (Fodor 1975, 1981)",
}.items()}
NAME = namer(LABELS)
# Named views: one per answer on mathematical knowledge, one per answer on concepts.
CORES = {frozenset(k): v for k, v in [
    ({"MATHAP"}, "radical empiricism: mathematics is empirical (Mill 1843; Quine 1951)"),
    ({"REVISABLE"}, "logical empiricism: mathematics is analytic (Ayer 1936)"),
    ({"REVISABLE", "EMPIRICISM"}, "classical rationalism: some a priori knowledge is synthetic "
                                  "(Kant 1781)"),
    ({"ANALYTICFIXED", "APUNREV"}, "the relativized a priori (Reichenbach 1920; Carnap 1950; "
                                   "Friedman 2001)"),
    ({"APUNREV", "EMPIRICISM"}, "moderate rationalism (BonJour 1998)"),
    ({"MATHKNOW"}, "mathematical fictionalism (Field 1980)"),
    ({"CONCEPTEMP"}, "concept nativism (Fodor 1975, 1981)"),
    ({"CONCEPTLEARN"}, "concept empiricism (Locke 1690; Prinz 2002)"),
    ({"LEARNNATIVE"}, "concepts are acquired but not learned (Fodor 1998)"),
]}

# Classical rationalism keeps the formula of EMPIRICISM (Ap → Ad: Kant draws the
# analytic-synthetic distinction) but rejects its text (all a priori knowledge is of
# analytic truths). A variant core (export.variant_drops): added beside logical empiricism.
REJECTS = {frozenset({"REVISABLE", "EMPIRICISM"}): frozenset({"EMPIRICISM"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
