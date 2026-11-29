"""Race cluster: is race biological, social or unreal? Encodes the
argument from the ordinary concept, genetic variation, population
genetics and social construction.

Shares atom Re (racial essences) with race categories. Run: uv run race.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Rb", "Ro", "Re", "Gc")

AXIOMS = [
    Axiom("BIOESSENCE", "Races are biologically real only if racial essences exist: the "
          "ordinary concept of race needs them.", "Rb → Re", lambda w: not w["Rb"] or w["Re"],
          sources="Appiah 1996",
          proof="lean/AuditSocial.lean: Race.BIOESSENCE"),
    Axiom("SOCIALESSENCE", "Social groups count as races only if racial essences exist, since "
          "that is what 'race' means.", "Ro → Re", lambda w: not w["Ro"] or w["Re"],
          sources="Appiah 1996",
          proof="lean/AuditSocial.lean: Race.SOCIALESSENCE"),
    Axiom("NOESSENCE", "No racial essences exist: most human genetic variation lies within "
          "races, not between them.", "¬Re", lambda w: not w["Re"],
          sources="Lewontin 1972; Appiah 1996"),
    Axiom("CLUSTERS", "Genetic clustering methods sort humans into a few populations by continent "
          "of ancestry, which match common racial divisions.", "Gc", lambda w: w["Gc"],
          sources="cf. Rosenberg et al. 2002; Spencer 2014"),
    Axiom("CLUSTERRACE", "If so, races are biologically real.", "Gc → Rb",
          lambda w: not w["Gc"] or w["Rb"],
          sources="Spencer 2014",
          proof="lean/AuditSocial.lean: Race.CLUSTERRACE"),
    Axiom("RACIALIZED", "Practices that sort people by observed or imagined ancestry make real "
          "social groups, and these groups are races (social view).", "Ro", lambda w: w["Ro"],
          sources="Haslanger 2000; Mills 1998; Taylor 2004"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"NOESSENCE"}): "racialism: races share inherited essences",
    frozenset({"RACIALIZED"}): "race is unreal: racialized groups exist, but they are not races "
                               "(Appiah 1996; Zack 2002; Blum 2002)",
    frozenset({"SOCIALESSENCE"}): "social constructionism: races are real social groups "
                                  "without essences (Haslanger 2000; Mills 1998; Taylor 2004)",
    frozenset({"RACIALIZED", "BIOESSENCE"}): "biological view: races are populations by "
                                             "ancestry, without essences (Spencer 2014)",
    frozenset({"SOCIALESSENCE", "BIOESSENCE"}): "races are both biological populations and "
                                                "social groups, without essences (Andreasen 2000; "
                                                "Hardimon 2017)",
}
MODIFIERS = {
    "CLUSTERS": "genetic clusters do not match racial divisions",
    "CLUSTERRACE": "genetic clusters exist but are not races",
}
NAME = namer(LABELS, MODIFIERS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"RACIALIZED"}, "race is unreal: racialized groups exist, but they are not races "
                     "(Appiah 1996; Zack 2002; Blum 2002)"),
    ({"SOCIALESSENCE"}, "social constructionism: races are real social groups without essences "
                        "(Haslanger 2000; Mills 1998; Taylor 2004)"),
    ({"CLUSTERS"}, "the clinal view: human genetic variation forms gradients, not clusters "
                   "that match racial divisions (Serre and Pääbo 2004)"),
    ({"CLUSTERRACE"}, "the ordinary-concept objection: genetic clusters exist but are not races "
                      "(Glasgow 2009)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
