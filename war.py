"""War cluster: pacifism, national self-defence, last resort, rescue abroad and
the killing of civilians.

Shares atom Dx (the means principle) with double effect: a view that allows
civilian deaths no one intends, but never deliberate killing of civilians, is
the means principle applied to war (WARMEANS). SELFDEFENCE (atom Ki) is the
personal right that the domestic analogy carries over to nations; the guns
debate imports it. Run: uv run war.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Wp", "Ki", "Wv", "Ls", "Vh", "Xb", "Dx")

AXIOMS = [
    Axiom("WARPERMISSIBLE", "War is sometimes permissible.", "Wp", lambda w: w["Wp"],
          sources="Aquinas c. 1270; Walzer 1977"),
    Axiom("SELFDEFENCE", "A person may kill an attacker when that is the only way to save an "
          "innocent life, their own or another's.", "Ki", lambda w: w["Ki"],
          sources="Aquinas c. 1270; Locke 1689; denied by Tolstoy 1894"),
    Axiom("DOMESTICANALOGY", "If a person may kill an attacker to save innocent lives, war is "
          "sometimes permissible: a nation may defend its people from attack in the same way "
          "(the domestic analogy).", "Ki → Wp", lambda w: not w["Ki"] or w["Wp"],
          sources="Walzer 1977; criticized by Rodin 2002",
          proof="lean/AuditCivic.lean: War.DOMESTICANALOGY"),
    Axiom("CIVILIANS", "Every war kills some civilians.", "Wv", lambda w: w["Wv"]),
    Axiom("NOCOLLATERAL", "If every war kills civilians, war is never permissible: killing "
          "civilians is wrong even as a foreseen side effect that no one intends.", "Wv → ¬Wp",
          lambda w: not w["Wv"] or not w["Wp"],
          sources="Holmes 1989; May 2015",
          proof="lean/AuditCivic.lean: War.NOCOLLATERAL"),
    Axiom("LASTRESORT", "If war is sometimes permissible, then sometimes no peaceful means of "
          "ending a conflict remains: war may only be a last resort.", "Wp → Ls",
          lambda w: not w["Wp"] or w["Ls"],
          sources="criticized by Walzer 2004",
          proof="lean/AuditCivic.lean: War.LASTRESORT"),
    Axiom("PEACEFULMEANS", "Some peaceful means of ending a conflict, such as talks or "
          "sanctions, always remains.", "¬Ls", lambda w: not w["Ls"],
          sources="Walzer 2004"),
    Axiom("RESCUEWAR", "If war is sometimes permissible, then war to stop a mass killing in "
          "another country is sometimes permissible too: innocent lives count the same wherever "
          "they are.", "Wp → Vh", lambda w: not w["Wp"] or w["Vh"],
          sources="Walzer 1977",
          proof="lean/AuditCivic.lean: War.RESCUEWAR"),
    Axiom("NONINTERVENTION", "No country may go to war to stop a mass killing inside another "
          "country: every nation has a right not to be attacked by another nation.", "¬Vh",
          lambda w: not w["Vh"]),
    Axiom("NONCOMBATANT", "Deliberately killing civilians to win a war is never permissible.",
          "¬Xb", lambda w: not w["Xb"],
          sources="Anscombe 1956; Nagel 1972"),
    Axiom("LESSEREVIL", "If war is sometimes permissible, so is deliberately killing civilians "
          "when that is needed to win it.", "Wp → Xb", lambda w: not w["Wp"] or w["Xb"],
          sources="criticized by Walzer 1977",
          proof="lean/AuditCivic.lean: War.LESSEREVIL"),
    Axiom("WARMEANS", "If war is sometimes permissible though every war kills civilians, while "
          "deliberately killing them is never permissible, then harming someone as a means can be "
          "wrong when causing the same harm as a foreseen side effect is permissible (the means "
          "principle).", "Wp ∧ Wv ∧ ¬Xb → Dx",
          lambda w: not (w["Wp"] and w["Wv"] and not w["Xb"]) or w["Dx"],
          sources="Anscombe 1961; Walzer 1977",
          proof="lean/AuditCivic.lean: War.WARMEANS"),
]

LINKS = {"WARMEANS": ("double_effect", "No view in this debate rejects it. It matters only beside "
                                       "a denial of the means principle.")}

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "WARPERMISSIBLE": "war is never permissible",
    "SELFDEFENCE": "killing is never permissible, even in self-defence",
    "DOMESTICANALOGY": "war is not like personal self-defence",
    "CIVILIANS": "some wars kill no civilians",
    "NOCOLLATERAL": "civilian deaths that no one intends can be permissible",
    "LASTRESORT": "a last resort is the last reasonable option, not the last possible one",
    "PEACEFULMEANS": "sometimes no peaceful means is left",
    "RESCUEWAR": "war only in defence against attack",
    "NONINTERVENTION": "war to stop a mass killing abroad can be permissible",
    "NONCOMBATANT": "deliberately killing civilians can be permissible when needed to win",
    "LESSEREVIL": "deliberately killing civilians is never permissible, even when needed to win",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop, in textbook order. SIDE: the answers every
# position that allows war must give: what 'last resort' means, rescue abroad, and whether
# civilians may ever be targeted.
CORES = {frozenset(k): v for k, v in [
    ({"NOCOLLATERAL"}, "just war theory: war is sometimes permissible, and so are civilian "
                       "deaths that no one intends, when proportionate (Anscombe 1961; "
                       "Walzer 1977)"),
    ({"WARPERMISSIBLE", "DOMESTICANALOGY"}, "contingent pacifism: a person may kill in "
                                            "self-defence, but war is never permissible, since "
                                            "it kills civilians (Holmes 1989; May 2015)"),
    ({"WARPERMISSIBLE", "SELFDEFENCE"}, "absolute pacifism: killing is never permissible, "
                                        "even in self-defence (Tolstoy 1894)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"LASTRESORT"}, "a last resort is the last reasonable option, not the last possible one "
                     "(Walzer 2004)"),
    ({"PEACEFULMEANS"}, "sometimes no peaceful means is left"),
    ({"NONINTERVENTION"}, "war to stop a mass killing abroad can be permissible (Walzer 1977)"),
    ({"RESCUEWAR"}, "war only in defence against attack"),
    ({"NONCOMBATANT"}, "deliberately killing civilians can be permissible when needed to win "
                       "(supreme emergency: Walzer 1977)"),
    ({"LESSEREVIL"}, "deliberately killing civilians is never permissible, even when needed to "
                     "win (Anscombe 1956; Nagel 1972)"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
