"""Policing and prisons cluster: whether the main aim of prison ought to be to
rehabilitate offenders, and whether governments ought to move money from the
police to social services ("defund the police"). Values: retribution and
consequences as the grounds of punishment, and the if-claims that tie crime
prevention to policy. Facts, each its own empirical claim: whether prisons
that aim at harsh punishment prevent at least as much crime as prisons that
aim to rehabilitate, whether social services prevent more violent crime than
the same money given to the police, and whether more police lead to less
violent crime.

Shares atom Rt (punishment is justified by retribution) with punishment and
imports CONSEQPUNISH (atom Cs) from capital punishment, so an answer on the
grounds of punishment carries between the three debates; this debate asks
what prisons and police are for, not whether punishment or the death penalty
is justified. Run: uv run policing.py
"""
import capital
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

CONSEQPUNISH = next(a for a in capital.AXIOMS if a.id == "CONSEQPUNISH")

ATOMS = atoms("Qt", "Rt", "Cs", "Vc", "At", "Eu", "My")

AXIOMS = [
    Axiom("REHABILITATE", "The main aim of prison ought to be to rehabilitate offenders: to help "
          "them live without crime after release.", "Qt", lambda w: w["Qt"],
          sources="Cullen & Gilbert 1982"),
    Axiom("RETRIBUTION", "Punishment is justified by retribution: offenders ought to get the "
          "punishment they deserve.", "Rt", lambda w: w["Rt"],
          sources="Kant 1797; Moore 1997"),
    Axiom("RETRIBUTIONAIM", "If punishment is justified by retribution, the main aim of prison need "
          "not be to rehabilitate offenders: it is to give them the punishment they deserve.",
          "Rt → ¬Qt", lambda w: not w["Rt"] or not w["Qt"],
          sources="criticized by Duff 2001",
          proof="lean/AuditPolicy.lean: Policing.RETRIBUTIONAIM"),
    CONSEQPUNISH,
    Axiom("HARSHWORKS", "Prisons whose main aim is harsh punishment prevent at least as much crime "
          "as prisons whose main aim is to rehabilitate offenders.", "Vc", lambda w: w["Vc"],
          sources="cf. Martinson 1974; denied by Lipsey & Cullen 2007"),
    Axiom("DETERAIM", "If punishment is justified by its consequences, and prisons that aim at harsh "
          "punishment prevent at least as much crime as prisons that aim to rehabilitate, the main "
          "aim of prison need not be to rehabilitate offenders.", "Cs ∧ Vc → ¬Qt",
          lambda w: not (w["Cs"] and w["Vc"]) or not w["Qt"],
          proof="lean/AuditPolicy.lean: Policing.DETERAIM"),
    Axiom("DEFUND", "Governments ought to move a large part of the money that now goes to the police "
          "to social services such as mental health care, housing and youth work.", "At",
          lambda w: w["At"],
          sources="Vitale 2017"),
    Axiom("SERVICESPREVENT", "Money given to social services such as mental health care, housing and "
          "youth work prevents more violent crime than the same money given to the police.", "Eu",
          lambda w: w["Eu"],
          sources="cf. Heller 2014"),
    Axiom("SERVICESMOVE", "If money given to social services prevents more violent crime than the "
          "same money given to the police, governments ought to move a large part of the money that "
          "now goes to the police to such services.", "Eu → At",
          lambda w: not w["Eu"] or w["At"],
          proof="lean/AuditPolicy.lean: Policing.SERVICESMOVE"),
    Axiom("MOREPOLICE", "More police lead to less violent crime.", "My", lambda w: w["My"],
          sources="Chalfin & McCrary 2018"),
    Axiom("POLICEKEEP", "If more police lead to less violent crime, governments need not move a large "
          "part of the money that now goes to the police to other services.", "My → ¬At",
          lambda w: not w["My"] or not w["At"],
          proof="lean/AuditPolicy.lean: Policing.POLICEKEEP"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "REHABILITATE": "the main aim of prison need not be to rehabilitate",
    "RETRIBUTION": "punishment is not justified by retribution",
    "RETRIBUTIONAIM": "deserved punishment can aim to rehabilitate",
    "CONSEQPUNISH": "punishment is not justified by its consequences",
    "HARSHWORKS": "prisons that aim to rehabilitate prevent more crime",
    "DETERAIM": "rehabilitation stays the aim even where it prevents no more crime",
    "DEFUND": "governments need not move money from the police",
    "SERVICESPREVENT": "social services do not prevent more violent crime than the police",
    "SERVICESMOVE": "preventing more crime elsewhere is no reason to move police money",
    "MOREPOLICE": "more police do not lead to less violent crime",
    "POLICEKEEP": "money can do more good elsewhere, even if more police lower violent crime",
}.items()}
LABELS = {frozenset({"RETRIBUTION", "CONSEQPUNISH"}): "rehabilitation as the aim, with punishment "
                                                     "justified neither by desert nor by its "
                                                     "consequences", **LABELS}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop: one view on prisons and one on police money
# make a position (the two halves share no claim). Deserved punishment that aims to rehabilitate
# takes its answer on deterrence as a SIDE core (an also line). The retributive view is a variant
# core (REJECTS): its holders drop REHABILITATE, as the punitive view does, and also reject
# CONSEQPUNISH, which keeping the rest leaves open. The deterrence view is its mirror (round 6):
# a variant core whose holders drop REHABILITATE and also reject RETRIBUTION (cf. Bentham 1789:
# punishment is an evil, justified only by the greater evil it prevents; «cf.» because the view
# keeps HARSHWORKS, and Bentham's frugality rule opposes needless severity: final fixes A). The view that drops
# REHABILITATE alone holds both RETRIBUTION and CONSEQPUNISH: the mixed view, with no source
# (round 6): Hart 1968 makes crime prevention the general justifying aim and desert only a limit
# on who may be punished and how much, which RETRIBUTION («punishment is justified by
# retribution») does not say. Duff 2001 holds RETRIBUTION and REHABILITATE and rejects consequentialist
# justification, so he sits only on the version that drops CONSEQPUNISH (a nested core; RSI
# round 3). «Rehabilitation, with punishment justified neither by desert nor by its
# consequences» has no sure holder: a LABELS name, not a named view.
CORES = {frozenset(k): v for k, v in [
    ({"REHABILITATE", "CONSEQPUNISH"}, "the retributive view: prison is for giving offenders the "
                                       "punishment they deserve, and punishment is not justified "
                                       "by its consequences (Kant 1797; Moore 1997)"),
    ({"REHABILITATE", "RETRIBUTION"}, "the deterrence view: punishment is justified by its "
                                      "consequences, not by desert, and rehabilitation need not be "
                                      "the main aim of prison (cf. Bentham 1789)"),
    ({"REHABILITATE"}, "the mixed view: punishment is justified both by desert and by its "
                       "consequences, and rehabilitation need not be the main aim of prison"),
    ({"RETRIBUTION", "HARSHWORKS"}, "rehabilitation as the aim: punishment is justified by its "
                                    "consequences, and prisons that rehabilitate prevent more crime "
                                    "(Cullen & Gilbert 1982)"),
    ({"RETRIBUTION", "DETERAIM"}, "rehabilitation as the aim, even where it prevents no more crime "
                                  "than harsh punishment"),
    ({"RETRIBUTIONAIM", "CONSEQPUNISH"}, "deserved punishment that aims to rehabilitate (Duff "
                                         "2001)"),
    ({"RETRIBUTIONAIM"}, "deserved punishment that aims to rehabilitate"),
    ({"MOREPOLICE"}, "defund the police: more police do not lead to less violent crime (Vitale 2017)"),
    ({"POLICEKEEP"}, "defund the police: money does more good in social services, even if more "
                     "police lower violent crime"),
    ({"DEFUND", "SERVICESPREVENT"}, "keep police funding: social services do not prevent more "
                                    "violent crime than the police (cf. Chalfin & McCrary 2018)"),
    ({"DEFUND", "SERVICESMOVE"}, "keep police funding, even if social services prevent more "
                                 "violent crime"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"HARSHWORKS"}, "prisons that aim to rehabilitate prevent more crime"),
    ({"DETERAIM"}, "rehabilitation stays the aim even where it prevents no more crime"),
    ({"CONSEQPUNISH"}, "punishment is not justified by its consequences"),
]}
# The nested core keeps the also line of the claim it adds.
ALSO = {frozenset({"RETRIBUTIONAIM", "CONSEQPUNISH"}): (SIDE[frozenset({"CONSEQPUNISH"})],)}
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"REHABILITATE", "CONSEQPUNISH"}, {"CONSEQPUNISH"}),
    ({"REHABILITATE", "RETRIBUTION"}, {"RETRIBUTION"}),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
