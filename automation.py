"""Automation and jobs cluster: machines that take over work, a chance to earn
a living by work, what displaced workers are owed, gains for the whole
country, and no right to keep a job.

Facts and values are separate claims: whether machines will leave many
unable to earn a living (Al), whether workers who lose their jobs to
machines earn much less for years with little help (Jl) and whether such
machines make a country richer as a whole (Wy) are empirical; the chance to
earn by work, what displaced workers are owed, no right to a job and the
bridges carry the values.

Imports AUTOMATION (atom Al) from universal basic income: there a basic
income is one answer to it; here the question is whether to slow the
machines. Run: uv run automation.py
"""
import basic_income
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

AUTOMATION = next(a for a in basic_income.AXIOMS if a.id == "AUTOMATION")

ATOMS = atoms("Jq", "Al", "Wj", "Jv", "Jl", "Wy", "Kn")

AXIOMS = [
    Axiom("SLOWMACHINES", "The government ought to slow the use of machines that replace workers, "
          "e.g. by a tax on such machines.", "Jq", lambda w: w["Jq"],
          sources="cf. Abbott & Bogenschneider 2018"),
    AUTOMATION,
    Axiom("RIGHTTOWORK", "Everyone who is able to work ought to have a real chance to earn a living "
          "by work.", "Wj", lambda w: w["Wj"],
          sources="UN 1948"),
    Axiom("WORKSLOW", "If everyone who is able to work ought to have a real chance to earn a living "
          "by work, and within a few decades machines will leave many people unable to earn a living "
          "from work, the government ought to slow the use of machines that replace workers.",
          "Wj ∧ Al → Jq", lambda w: not (w["Wj"] and w["Al"]) or w["Jq"],
          proof="lean/AuditEcon2.lean: Automate.WORKSLOW"),
    Axiom("DISPLACEDOWED", "Workers who lose their jobs to machines are owed enough help to keep them "
          "from being made worse off by the change.", "Jv", lambda w: w["Jv"]),
    Axiom("LASTINGLOSS", "Workers who lose their jobs to machines earn much less for many years after, "
          "and the help they get makes up little of what they lose.", "Jl", lambda w: w["Jl"],
          sources="cf. Jacobson, LaLonde & Sullivan 1993; Acemoglu & Restrepo 2020"),
    Axiom("OWEDSLOW", "If workers who lose their jobs to machines are owed enough help to keep them "
          "from being made worse off, and they earn much less for many years after while the help "
          "they get makes up little of what they lose, the government ought to slow the use of "
          "machines that replace workers.", "Jv ∧ Jl → Jq",
          lambda w: not (w["Jv"] and w["Jl"]) or w["Jq"],
          proof="lean/AuditEcon2.lean: Automate.OWEDSLOW"),
    Axiom("MACHINEGAINS", "Machines that replace workers make the country "
          "that uses them richer as a whole, even though some of its people lose.", "Wy",
          lambda w: w["Wy"],
          sources="Autor 2015; criticized by Acemoglu & Restrepo 2019"),
    Axiom("GAINSNOSLOW", "If machines that replace workers make the country that uses them richer as a "
          "whole, the government ought not slow the use of such machines.", "Wy → ¬Jq",
          lambda w: not w["Wy"] or not w["Jq"],
          proof="lean/AuditEcon2.lean: Automate.GAINSNOSLOW"),
    Axiom("NOJOBRIGHT", "No one has a moral right to keep a job when someone finds a way to get the work done "
          "at a lower cost.", "Kn", lambda w: w["Kn"],
          sources="cf. Nozick 1974"),
    Axiom("JOBRIGHTBAR", "If no one has a moral right to keep a job when someone finds a way to get the work "
          "done at a lower cost, the government ought not slow the use of machines that replace "
          "workers.", "Kn → ¬Jq", lambda w: not w["Kn"] or not w["Jq"],
          proof="lean/AuditEcon2.lean: Automate.JOBRIGHTBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "SLOWMACHINES": "the government ought not slow the use of machines that replace workers",
    "AUTOMATION": "machines will not leave many people unable to earn a living",
    "RIGHTTOWORK": "no one is owed a real chance to earn a living by work",
    "WORKSLOW": "a chance to earn by work does not call for slower machines",
    "DISPLACEDOWED": "workers who lose their jobs to machines are not owed help to keep them from being worse off",
    "LASTINGLOSS": "workers who lose their jobs to machines do not lose much for long",
    "OWEDSLOW": "what displaced workers are owed does not call for slower machines",
    "MACHINEGAINS": "machines that replace workers do not make the country richer as a whole",
    "GAINSNOSLOW": "a richer country as a whole does not rule out slowing the machines",
    "NOJOBRIGHT": "workers have some moral right to keep their jobs against cheaper machines",
    "JOBRIGHTBAR": "machines may be slowed even if no one has a moral right to keep a job",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For slowing: two answers to the
# gains argument (much automation does not make a country richer; or a richer whole does not
# justify the losses of some). Against: sharing the gains with those who lose (both bridges
# dropped: the commonest view), the denial that machines will leave many without a living, and
# a bare «do not slow the machines» for the rest, with the other answers as also lines.
# Sources sit only on the version their authors hold (nested cores lead; RSI round 3):
# Acemoglu & Restrepo grant that no one has a moral right to keep a job (they reject
# JOBRIGHTBAR, not NOJOBRIGHT); Autor 2015 documents lasting losses and argues for help, so he
# rejects OWEDSLOW, not DISPLACEDOWED or LASTINGLOSS.
CORES = {frozenset(k): v for k, v in [
    ({"MACHINEGAINS", "JOBRIGHTBAR"}, "slow the machines: much automation replaces workers "
                                      "without making the country richer as a whole (cf. "
                                      "Acemoglu & Restrepo 2019; cf. Acemoglu, Manera & "
                                      "Restrepo 2020)"),
    ({"MACHINEGAINS"}, "slow the machines: much automation replaces workers without making the "
                       "country richer as a whole"),
    ({"GAINSNOSLOW"}, "slow the machines, even if they make the country richer as a whole: the "
                      "gains do not justify the losses of some"),
    ({"SLOWMACHINES", "WORKSLOW", "OWEDSLOW"}, "do not slow the machines: share their gains with "
                                               "those who lose, e.g. by a basic income (Ford 2015; "
                                               "cf. Brynjolfsson & McAfee 2014)"),
    ({"AUTOMATION", "SLOWMACHINES", "OWEDSLOW"}, "do not slow the machines: machines will not "
                                                 "leave many people unable to earn a living (cf. "
                                                 "Autor 2015)"),
    ({"AUTOMATION", "SLOWMACHINES"}, "do not slow the machines: machines will not leave many "
                                     "people unable to earn a living"),
    ({"SLOWMACHINES"}, "do not slow the machines"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"NOJOBRIGHT"}, "workers have some moral right to keep their jobs against cheaper machines"),
    ({"JOBRIGHTBAR"}, "machines may be slowed even if no one has a moral right to keep a job"),
    ({"AUTOMATION"}, "machines will not leave many people unable to earn a living"),
    ({"RIGHTTOWORK"}, "no one is owed a real chance to earn a living by work"),
    ({"WORKSLOW"}, "a chance to earn by work calls for other means, such as shorter hours or jobs "
                   "the government pays for, or for none, not slower machines"),
    ({"DISPLACEDOWED"}, "workers who lose their jobs to machines are not owed help to keep them "
                        "from being worse off"),
    ({"LASTINGLOSS"}, "workers who lose their jobs to machines do not lose much for long"),
    ({"OWEDSLOW"}, "what displaced workers are owed calls for more help, or a basic income, not "
                   "slower machines"),
]}
# The nested cores keep the also line of the claim they add.
ALSO = {
    frozenset({"MACHINEGAINS", "JOBRIGHTBAR"}): (SIDE[frozenset({"JOBRIGHTBAR"})],),
    frozenset({"AUTOMATION", "SLOWMACHINES", "OWEDSLOW"}): (SIDE[frozenset({"OWEDSLOW"})],),
}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
