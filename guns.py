"""Guns cluster: self-defence, a right to the means of it, public safety, the
state's monopoly on force, licensing and the safeguard against tyranny.

Imports SELFDEFENCE (atom Ki) from war: the personal right that the domestic
analogy carries over to nations is the right that MEANSRIGHT carries over to
owning a gun. Run: uv run guns.py
"""
import war
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

SELFDEFENCE = next(a for a in war.AXIOMS if a.id == "SELFDEFENCE")

ATOMS = atoms("Ki", "Ur", "Uh", "Uy", "Ui", "Uf")

AXIOMS = [
    SELFDEFENCE,
    Axiom("MEANSRIGHT", "If a person may kill an attacker to save an innocent life, law-abiding "
          "adults have a right to own a gun for self-defence: a right to defend life includes a "
          "right to effective means.", "Ki → Ur", lambda w: not w["Ki"] or w["Ur"],
          sources="Huemer 2003; criticized by LaFollette 2000",
          proof="lean/AuditCivic.lean: Guns.MEANSRIGHT"),
    Axiom("TYRANNY", "Armed citizens help protect a people against a government that turns "
          "tyrannical.", "Uh", lambda w: w["Uh"],
          sources="Madison 1788"),
    Axiom("TYRANNYRIGHT", "If armed citizens help protect a people against tyranny, law-abiding "
          "adults have a right to own a gun.", "Uh → Ur", lambda w: not w["Uh"] or w["Ur"],
          proof="lean/AuditCivic.lean: Guns.TYRANNYRIGHT"),
    Axiom("MOREGUNS", "More guns in private hands lead to more deaths from guns, by murder, "
          "suicide and accident.", "Uy", lambda w: w["Uy"],
          sources="Hemenway 2004; denied by Lott 1998"),
    Axiom("SAFETYBAN", "If more guns lead to more deaths, the state may ban most private "
          "ownership of guns.", "Uy → Ui", lambda w: not w["Uy"] or w["Ui"],
          proof="lean/AuditCivic.lean: Guns.SAFETYBAN"),
    Axiom("RIGHTBARSBAN", "If law-abiding adults have a right to own a gun, the state may not ban "
          "most private ownership of guns, even to reduce deaths.", "Ur → ¬Ui",
          lambda w: not w["Ur"] or not w["Ui"],
          sources="Huemer 2003",
          proof="lean/AuditCivic.lean: Guns.RIGHTBARSBAN"),
    Axiom("MONOPOLY", "Law-abiding adults do not have a right to own a gun: protecting people with "
          "deadly force is a job for the state and its police alone.", "¬Ur",
          lambda w: not w["Ur"]),
    Axiom("LICENSING", "The state may make a person get a licence, after a background check, "
          "before owning a gun.", "Uf", lambda w: w["Uf"]),
    Axiom("NOLICENCE", "If law-abiding adults have a right to own a gun, the state may not make "
          "them get a licence first: a right needs no permission.", "Ur → ¬Uf",
          lambda w: not w["Ur"] or not w["Uf"],
          proof="lean/AuditCivic.lean: Guns.NOLICENCE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "SELFDEFENCE": "killing is never permissible, even in self-defence",
    "MEANSRIGHT": "self-defence gives no right to a gun",
    "TYRANNY": "armed citizens are no safeguard against tyranny",
    "TYRANNYRIGHT": "a safeguard against tyranny gives no personal right to a gun",
    "MOREGUNS": "more guns do not lead to more deaths",
    "SAFETYBAN": "more deaths do not justify a ban",
    "RIGHTBARSBAN": "the right to a gun may be overridden for public safety",
    "MONOPOLY": "protecting people is not the state's job alone",
    "LICENSING": "no licence may be demanded",
    "NOLICENCE": "a right to a gun may need a licence",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. Main cores: the right to own a gun (two answers to
# the public-safety argument) and gun control without that right. SIDE: the tyranny argument,
# which gun control must answer, and licensing, which the right must answer.
CORES = {frozenset(k): v for k, v in [
    ({"MOREGUNS", "MONOPOLY"}, "gun rights: armed citizens deter crime, so more guns do not "
                               "mean more deaths (Lott 1998)"),
    ({"SAFETYBAN", "MONOPOLY"}, "gun rights: a ban wrongs the law-abiding, even if more guns mean "
                                "more deaths (see Huemer 2003)"),
    ({"MEANSRIGHT"}, "gun control: self-defence gives no right to own a gun, so the state may limit "
                     "guns for public safety (LaFollette 2000)"),
    ({"RIGHTBARSBAN"}, "an overridable right: law-abiding adults have a right to own a gun, but "
                       "public safety can override it"),
    ({"SELFDEFENCE"}, "absolute pacifism: killing is never permissible, even in self-defence "
                      "(Tolstoy 1894)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"TYRANNY"}, "armed citizens are no safeguard against tyranny"),
    ({"TYRANNYRIGHT"}, "a safeguard against tyranny gives no personal right to a gun"),
    ({"NOLICENCE"}, "a right to a gun may need a licence"),
    ({"LICENSING"}, "no licence may be demanded"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
