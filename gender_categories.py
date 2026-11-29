"""Gender categories cluster: keep, revise or eliminate? Encodes the
ameliorative project, the hierarchy analysis and the inclusion problem.

Shares atom Ws (a shared social position) with gender: the hierarchy
analysis is a social view that answers the commonality problem.
Run: uv run gender_categories.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Ga", "Kg", "Hg", "Xg", "Ti", "Ws")

AXIOMS = [
    Axiom("AMELIORATE", "We ought to define gender terms so that they best help to end gender "
          "injustice (ameliorative project). Our present gender concepts do not, so we ought "
          "not to keep their present meaning.", "Ga ∧ ¬Kg", lambda w: w["Ga"] and not w["Kg"],
          sources="Haslanger 2000; Haslanger 2012",
          proof="lean/AuditSocial.lean: Gender.AMELIORATE"),
    Axiom("KEEPMEANING", "We ought to keep gender categories with their present meaning.", "Kg",
          lambda w: w["Kg"]),
    Axiom("HIERARCHY", "If we ought to define gender terms so, the best definition of 'woman' "
          "is the hierarchy analysis.", "Ga → Hg", lambda w: not w["Ga"] or w["Hg"],
          sources="Haslanger 2000",
          proof="lean/AuditSocial.lean: Gender.HIERARCHY"),
    Axiom("HIERARCHYSHARED", "On the hierarchy analysis, all women share a single social "
          "position: subordination because of observed or imagined female bodily features.",
          "Hg → Ws", lambda w: not w["Hg"] or w["Ws"],
          sources="Haslanger 2000",
          proof="lean/Reasons.lean: Hierarchy.HIERARCHYSHARED"),
    Axiom("HIERARCHYEND", "If being a woman is being subordinated, the goal is a society in which "
          "no one is a woman in that sense, so we ought to work toward a society without gender "
          "categories.", "Hg → Xg", lambda w: not w["Hg"] or w["Xg"],
          sources="Haslanger 2000",
          proof="lean/AuditSocial.lean: Gender.HIERARCHYEND"),
    Axiom("LIVEDCATEGORIES", "Many people, trans people among them, live by and value being "
          "women or men, so we ought not to work toward a society without gender categories.",
          "¬Xg", lambda w: not w["Xg"]),
    Axiom("INCLUSION", "An acceptable concept of woman counts trans women as women.", "Ti",
          lambda w: w["Ti"],
          sources="Jenkins 2016"),
    Axiom("HIERARCHYEXCLUDES", "The hierarchy analysis counts as women only people seen as "
          "female and subordinated for it, so it leaves out some trans women.", "Hg → ¬Ti",
          lambda w: not w["Hg"] or not w["Ti"],
          sources="Jenkins 2016",
          proof="lean/AuditSocial.lean: Gender.HIERARCHYEXCLUDES"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"AMELIORATE"}): "keep: gender terms ought to be described, not redesigned",
    frozenset({"KEEPMEANING", "HIERARCHY"}): "inclusive revision: an ameliorative concept that "
                                             "counts trans women as women (Jenkins 2016)",
    frozenset({"KEEPMEANING", "LIVEDCATEGORIES"}): "elimination: a just society would have no "
                                                   "gender (Okin 1989; Haslanger 2000)",
    frozenset({"KEEPMEANING", "HIERARCHYEND"}): "revision by the hierarchy analysis, keeping "
                                                "gender categories in the end",
}
MODIFIERS = {
    "INCLUSION": "an acceptable concept may leave out some trans women",
    "HIERARCHYEXCLUDES": "the hierarchy analysis can count trans women, as seen and treated as "
                         "women",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop, each stated as its holders would state it.
CORES = {frozenset(k): v for k, v in [
    ({"AMELIORATE", "INCLUSION"}, "the ordinary concept is sex-based: 'woman' means adult human "
                                  "female, and that meaning ought to be kept (Byrne 2020; "
                                  "Stock 2021)"),
    ({"KEEPMEANING", "HIERARCHY"}, "inclusive revision: an ameliorative concept that counts "
                                   "trans women as women (Jenkins 2016)"),
    ({"KEEPMEANING", "LIVEDCATEGORIES", "INCLUSION"}, "ameliorative replacement: an ameliorative "
                                                      "concept should replace the ordinary one, "
                                                      "aiming at a society without gender "
                                                      "(Haslanger 2000)"),
]}
# The sex-based view keeps the present meaning and holds that an acceptable concept need not
# count trans women as women: a variant core (its key holds its own extra).
REJECTS = {frozenset({"AMELIORATE", "INCLUSION"}): frozenset({"INCLUSION"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
