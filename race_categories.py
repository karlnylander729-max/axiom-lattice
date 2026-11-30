"""Race categories cluster: keep, revise or eliminate? Encodes
conservation, reconstruction and eliminativism.

Imports NOESSENCE (atom Re) from race. Run: uv run race_categories.py
"""
import race
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NOESSENCE = next(a for a in race.AXIOMS if a.id == "NOESSENCE")

ATOMS = atoms("Ep", "Re", "Mr", "Kr", "Rq", "Tk")

AXIOMS = [
    Axiom("CARRIESESSENCE", "Racial categories, as now used, rest on the belief that racial "
          "essences exist.", "Ep", lambda w: w["Ep"],
          sources="Appiah 1996"),
    NOESSENCE,
    Axiom("FALSEBELIEF", "Categories that rest on a false belief ought not to be kept with their "
          "present meaning.", "Ep ∧ ¬Re → ¬Mr",
          lambda w: not (w["Ep"] and not w["Re"]) or not w["Mr"],
          proof="lean/AuditSocial.lean: Race.FALSEBELIEF"),
    Axiom("CONSERVE", "We ought to use racial categories and keep their present meaning.", "Mr ∧ Kr",
          lambda w: w["Mr"] and w["Kr"],
          sources="Du Bois 1897; Outlaw 1996",
          proof="lean/AuditSocial.lean: Race.CONSERVE"),
    Axiom("NOREVISION", "Racial categories cannot be freed of the belief in racial essences: "
          "that belief is part of what they mean.", "¬Rq", lambda w: not w["Rq"],
          sources="Appiah 1996"),
    Axiom("DROPFALSE", "If categories rest on a false belief that cannot be removed, we ought to "
          "stop using them.", "Ep ∧ ¬Re ∧ ¬Rq → ¬Kr",
          lambda w: not (w["Ep"] and not w["Re"] and not w["Rq"]) or not w["Kr"],
          sources="Appiah 1996; Zack 1993",
          proof="lean/AuditSocial.lean: Race.DROPFALSE"),
    Axiom("TRACKINJUSTICE", "Fighting racial injustice needs categories for the groups into which "
          "people are sorted by race.", "Tk", lambda w: w["Tk"],
          sources="Mills 1998; Taylor 2004"),
    Axiom("TRACKKEEP", "If so, we ought to use racial categories in some form.",
          "Tk → Kr", lambda w: not w["Tk"] or w["Kr"],
          proof="lean/AuditSocial.lean: Race.TRACKKEEP"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"NOESSENCE"}): "racial essentialism: racial essences exist",
    frozenset({"CARRIESESSENCE"}): "racial categories need no essences: they name real groups, such as "
                                   "groups with a shared history and culture or a shared social position "
                                   "(conservation: Du Bois 1897; Outlaw 1996; social constructionism: "
                                   "Mills 1998; Taylor 2004)",
    frozenset({"FALSEBELIEF"}): "keep the present categories despite the false belief they rest on",
    frozenset({"CONSERVE", "NOREVISION"}): "reconstruction: revise racial categories to drop the "
                                           "belief in essences (Glasgow 2009; Haslanger 2000)",
    frozenset({"CONSERVE", "DROPFALSE"}): "go on using racial categories to fight injustice, "
                                          "though the belief in essences stays",
    frozenset({"CONSERVE", "TRACKKEEP"}): "eliminativism: name the groups with other terms, e.g. "
                                          "'racialized group' (Appiah 1996; Blum 2002)",
    frozenset({"CONSERVE", "TRACKINJUSTICE"}): "eliminativism: fighting racial injustice does not "
                                               "need racial categories",
    frozenset({"FALSEBELIEF", "DROPFALSE"}): "keep the present categories: a false belief that stays "
                                             "is no reason to drop them",
    frozenset({"FALSEBELIEF", "NOREVISION"}): "keep the present categories: the belief in essences "
                                              "can be removed",
}
# Labels with no sure holder: they stay labels.
UNNAMED = {frozenset({"FALSEBELIEF", "DROPFALSE"}), frozenset({"FALSEBELIEF", "NOREVISION"})}
MODIFIERS = {
    "NOREVISION": "that belief can be removed",
    "DROPFALSE": "a false belief that stays is no reason to drop them",
}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
