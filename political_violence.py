"""Political violence and protest cluster: whether it is sometimes morally
permissible for protesters in a democracy to use violence against people, or
to damage or destroy what others own, in protest against a serious injustice;
and whether damaging what people own counts as violence (PROPERTYVIOLENCE: if
violence against people is never permissible, neither is damaging what they
own).

Facts and values are separate claims. Whether protests that hurt people or
damage what others own set their cause back (Qz) and whether they have won
changes that peaceful protest had not (Um) are empirical. Values: the right
to kill in self-defence (Ki) and equal say (Oy). «Permissible» is a moral word
here, not a legal one.

Imports SELFDEFENCE (atom Ki) from war (guns imports it too): the personal
right that the domestic analogy carries to nations is the right that
DEFENCEPROTEST carries to protest. Imports EQUALSAY (atom Oy) from experts or
voters (compulsory voting imports it too). Breaking a law as such, without
violence, is the civil disobedience debate. Run: uv run political_violence.py
"""
import epistocracy
import war
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

SELFDEFENCE = next(a for a in war.AXIOMS if a.id == "SELFDEFENCE")
EQUALSAY = next(a for a in epistocracy.AXIOMS if a.id == "EQUALSAY")

ATOMS = atoms("Or", "Ql", "Ki", "Oy", "Qz", "Um")

AXIOMS = [
    Axiom("PROTESTVIOLENCE", "It is sometimes morally permissible for protesters in a democracy to "
          "use violence against people in protest against a serious injustice.", "Or",
          lambda w: w["Or"],
          sources="cf. Pasternak 2018; denied by King 1963"),
    Axiom("PROPERTYDAMAGE", "It is sometimes morally permissible for protesters in a democracy to "
          "damage or destroy things that others own, such as shop windows, cars or machines, in "
          "protest against a serious injustice, when no person is hurt or put in danger.", "Ql",
          lambda w: w["Ql"],
          sources="Malm 2021"),
    Axiom("PROPERTYVIOLENCE", "If it is never morally permissible for protesters in a democracy to "
          "use violence against people in protest, it is never permissible for them to damage or "
          "destroy things that others own in protest either: damaging what people own harms them, "
          "and is violence too.", "¬Or → ¬Ql", lambda w: w["Or"] or not w["Ql"],
          proof="lean/AuditCivil.lean: Violence.PROPERTYVIOLENCE"),
    SELFDEFENCE,
    Axiom("DEFENCEPROTEST", "If a person may kill an attacker when that is the only way to save an "
          "innocent life, it is sometimes morally permissible for protesters in a democracy to use "
          "violence against people in protest against a serious injustice: when the injustice puts "
          "lives in danger and no peaceful means will end it in time.", "Ki → Or",
          lambda w: not w["Ki"] or w["Or"],
          proof="lean/AuditCivil.lean: Violence.DEFENCEPROTEST"),
    EQUALSAY,
    Axiom("EQUALNOVIOLENCE", "If treating citizens as equals needs an equal say for each of them in "
          "political choices, it is never morally permissible for protesters in a democracy to "
          "use violence against people in protest: violence gives those who use it more say than "
          "other citizens.", "Oy → ¬Or", lambda w: not w["Oy"] or not w["Or"],
          sources="cf. Christiano 2008",
          proof="lean/AuditCivil.lean: Violence.EQUALNOVIOLENCE"),
    Axiom("BACKLASH", "In a democracy, protests in which protesters hurt people or damage what "
          "others own turn public opinion against the protesters' cause, and so set the cause back "
          "more than they help it.", "Qz", lambda w: w["Qz"],
          sources="Wasow 2020; cf. Chenoweth & Stephan 2011; contrary evidence: Enos, Kaufman & Sands 2019"),
    Axiom("BACKLASHBAR", "If, in a democracy, protests in which protesters hurt people or damage "
          "what others own set their cause back more than they help it, it is never morally "
          "permissible for protesters there to use violence against people, or to damage or "
          "destroy things that others own, in protest.", "Qz → ¬Or ∧ ¬Ql",
          lambda w: not w["Qz"] or (not w["Or"] and not w["Ql"]),
          proof="lean/AuditCivil.lean: Violence.BACKLASHBAR"),
    Axiom("CONCESSIONS", "In a democracy, protests in which protesters hurt people or damage what "
          "others own have sometimes won changes in policy that peaceful protest alone had not won.",
          "Um", lambda w: w["Um"],
          sources="Enos, Kaufman & Sands 2019; cf. Piven & Cloward 1977"),
    Axiom("WINSPERMIT", "If, in a democracy, protests in which protesters hurt people or damage what "
          "others own have sometimes won changes in policy that peaceful protest alone had not won, "
          "it is sometimes morally permissible for protesters in a democracy to damage or destroy "
          "things that others own in protest against a serious injustice, when no person is hurt "
          "or put in danger.", "Um → Ql", lambda w: not w["Um"] or w["Ql"],
          proof="lean/AuditCivil.lean: Violence.WINSPERMIT"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "PROTESTVIOLENCE": "violence against people in protest is never permissible in a democracy",
    "PROPERTYDAMAGE": "damaging what others own in protest is never permissible in a democracy",
    "PROPERTYVIOLENCE": "damaging what people own is not violence against people",
    "SELFDEFENCE": "killing is never permissible, even in self-defence",
    "DEFENCEPROTEST": "violence in protest is not like personal self-defence",
    "EQUALSAY": "treating citizens as equals does not need an equal say for each",
    "EQUALNOVIOLENCE": "an equal say does not rule out every protest that uses violence against people",
    "BACKLASH": "protests that hurt people or damage what others own do not set their cause back more than they help",
    "BACKLASHBAR": "a protest that sets its cause back is not thereby wrong",
    "CONCESSIONS": "protests that hurt people or damage what others own have not won what peaceful protest could not",
    "WINSPERMIT": "that damage wins changes does not make it permissible",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Violent protest can be justified (both kinds kept):
# two answers to the equal-say argument. Damage without violence: violence against people never,
# damage to what others own sometimes; its sources sit only on the version that keeps self-defence
# (Malm 2021 is no pacifist), so they are not shown under the pacifist version. Nonviolence: neither. The answers on self-defence,
# backlash and concessions are SIDE cores.
# Sources sit only on the versions their authors hold (RSI round 3). Pasternak 2018 argues that
# riots can be justified, not that they do not set their cause back (BACKLASHBAR). Malm 2021 argues
# that sabotage helps the cause (BACKLASH denied). King grants self-defence (1959, against R. F.
# Williams), so not the pacifist versions; he rejects violent protest on principle, not because
# it fails (DEFENCEPROTEST, WINSPERMIT). Headline fairness (round 4): BACKLASHBAR comes before
# BACKLASH in SIDE, so the unsourced equal-say view leads with the version that grants the
# backlash evidence (Wasow 2020) and rejects the bridge, as Pasternak's version does.
CORES = {frozenset(k): v for k, v in [
    ({"EQUALNOVIOLENCE", "BACKLASHBAR"}, "violent protest can be justified: an equal say does not "
                                         "rule out resisting a serious injustice by force (cf. "
                                         "Pasternak 2018)"),
    ({"EQUALNOVIOLENCE"}, "violent protest can be justified: an equal say does not rule out "
                          "resisting a serious injustice by force"),
    ({"EQUALSAY"}, "violent protest can be justified: treating citizens as equals does not need an "
                   "equal say for each"),
    ({"PROTESTVIOLENCE", "PROPERTYVIOLENCE", "DEFENCEPROTEST", "BACKLASH"},
     "damage without violence: protesters may sometimes damage what others own, but never hurt "
     "people (Malm 2021)"),
    ({"PROTESTVIOLENCE", "PROPERTYVIOLENCE", "DEFENCEPROTEST"},
     "damage without violence: protesters may sometimes damage what others own, but never hurt "
     "people"),
    ({"PROTESTVIOLENCE", "PROPERTYVIOLENCE"}, "damage without violence: protesters may sometimes "
                                              "damage what others own, but never hurt people"),
    ({"PROTESTVIOLENCE", "PROPERTYDAMAGE", "DEFENCEPROTEST", "WINSPERMIT"},
     "nonviolence: protest may never hurt people or damage what others own (see King 1963)"),
    ({"PROTESTVIOLENCE", "PROPERTYDAMAGE"}, "nonviolence: protest may never hurt people or damage "
                                            "what others own"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"BACKLASHBAR"}, "a protest that sets its cause back is not thereby wrong"),
    ({"BACKLASH"}, "protests that hurt people or damage what others own do not set their cause "
                   "back more than they help (cf. Enos, Kaufman & Sands 2019)"),
    ({"SELFDEFENCE"}, "absolute pacifism: killing is never permissible, even in self-defence "
                      "(Tolstoy 1894)"),
    ({"DEFENCEPROTEST"}, "violence in protest is not like personal self-defence"),
    ({"CONCESSIONS"}, "protests that hurt people or damage what others own have not won what "
                      "peaceful protest could not"),
    ({"WINSPERMIT"}, "that damage wins changes does not make it permissible"),
]}
# The sourced cores above hold SIDE claims; ALSO keeps their lines under them.
ALSO = {frozenset({"EQUALNOVIOLENCE", "BACKLASHBAR"}): (SIDE[frozenset({"BACKLASHBAR"})],),
        frozenset({"PROTESTVIOLENCE", "PROPERTYVIOLENCE", "DEFENCEPROTEST", "BACKLASH"}):
            (SIDE[frozenset({"BACKLASH"})],),
        frozenset({"PROTESTVIOLENCE", "PROPERTYDAMAGE", "DEFENCEPROTEST", "WINSPERMIT"}):
            (SIDE[frozenset({"DEFENCEPROTEST"})], SIDE[frozenset({"WINSPERMIT"})])}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
