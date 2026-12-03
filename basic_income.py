"""Universal basic income cluster: real freedom, machines that take over
work, people who stop working, reciprocity and cost.

Facts and values are separate claims: whether machines will leave many
unable to earn a living (Al), whether a basic income would lead many to stop
working (Jt) and whether a country could afford it (Kz) are empirical;
REALFREEDOM, RECIPROCITY and the bridges carry the values.
Run: uv run basic_income.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Uo", "Yr", "Al", "Jt", "Eb", "Kz")

AXIOMS = [
    Axiom("UNIVERSALINCOME", "The government ought to pay every adult a universal basic income enough "
          "to meet basic needs.", "Uo", lambda w: w["Uo"],
          sources="cf. Van Parijs 1995"),
    Axiom("REALFREEDOM", "Everyone ought to have enough money to live on without having to accept "
          "whatever work is offered.", "Yr", lambda w: w["Yr"],
          sources="Van Parijs 1995"),
    Axiom("FREEDOMINCOME", "If everyone ought to have enough money to live on without having to "
          "accept whatever work is offered, the government ought to pay every adult a universal "
          "basic income enough to meet basic needs.", "Yr → Uo",
          lambda w: not w["Yr"] or w["Uo"],
          sources="Van Parijs 1995",
          proof="lean/AuditEcon.lean: Income.FREEDOMINCOME"),
    Axiom("AUTOMATION", "Within a few decades, machines will do so much of the work now done by "
          "people that many people will be unable to earn a living from work.", "Al",
          lambda w: w["Al"],
          sources="Ford 2015; criticized by Autor 2015"),
    Axiom("AUTOMATIONINCOME", "If machines will leave many people unable to earn a living from "
          "work, the government ought to pay every adult a universal basic income enough to meet "
          "basic needs.", "Al → Uo", lambda w: not w["Al"] or w["Uo"],
          sources="Ford 2015",
          proof="lean/AuditEcon.lean: Income.AUTOMATIONINCOME"),
    Axiom("STOPWORK", "A universal basic income enough to meet basic needs would lead many people "
          "to stop working or to work much less.", "Jt", lambda w: w["Jt"]),
    Axiom("STOPWORKBAR", "If a universal basic income would lead many people to stop working or to "
          "work much less, the government ought not pay it: those who work would carry those who "
          "do not.", "Jt → ¬Uo", lambda w: not w["Jt"] or not w["Uo"],
          proof="lean/AuditEcon.lean: Income.STOPWORKBAR"),
    Axiom("RECIPROCITY", "People who are able to work and who live on what others produce ought to "
          "contribute something in return.", "Eb", lambda w: w["Eb"],
          sources="Rawls 1988; White 2003"),
    Axiom("RECIPROCITYBAR", "If people who are able to work and who live on what others produce "
          "ought to contribute something in return, the government ought not pay a universal basic income: "
          "it asks nothing in return.", "Eb → ¬Uo", lambda w: not w["Eb"] or not w["Uo"],
          sources="cf. White 2003, in a fair economy",
          proof="lean/AuditEcon.lean: Income.RECIPROCITYBAR"),
    Axiom("COST", "A universal basic income enough to meet basic needs would cost more than a "
          "country could raise in taxes without great harm to its economy.", "Kz",
          lambda w: w["Kz"]),
    Axiom("COSTBAR", "If a universal basic income enough to meet basic needs would cost more than a "
          "country could raise without great harm to its economy, the government ought not pay "
          "it.", "Kz → ¬Uo", lambda w: not w["Kz"] or not w["Uo"],
          proof="lean/AuditEcon.lean: Income.COSTBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "UNIVERSALINCOME": "the government ought not pay every adult a basic income",
    "REALFREEDOM": "no one is owed enough to live on without taking the work offered",
    "FREEDOMINCOME": "a basic income is not the way to secure enough to live on",
    "AUTOMATION": "machines will not leave many people unable to earn a living",
    "AUTOMATIONINCOME": "if machines take over work, a basic income is not the answer",
    "STOPWORK": "a basic income would not lead many people to stop working",
    "STOPWORKBAR": "a basic income is right even if many people work less",
    "RECIPROCITY": "people able to work who live on what others produce need not contribute "
                   "anything in return",
    "RECIPROCITYBAR": "a basic income is compatible with a duty to contribute",
    "COST": "a country could afford a basic income",
    "COSTBAR": "a basic income is right even at a great cost to the economy",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For a basic income: two answers to the
# stop-working argument (people would not; or working less is fine). Against: two answers to the
# freedom argument (other means secure it; or no one is owed it), keyed by exact drop sets, with
# the answers to the machine argument as also lines. Sources sit only on the versions their
# authors hold (nested cores, Round 3 holder sweep): Van Parijs & Vanderborght argue that a basic
# income is affordable and accept that it must be sustainable (COSTBAR kept), but they propose a
# smaller one than enough to meet basic needs at first, hence «cf.» (final fixes A); White and Mead
# deny that machines will leave many people without work (White grants a basic income if they did).
# White 2003 holds the reciprocity objection under fair conditions and allows a modest basic income
# or basic capital in unfair ones: RECIPROCITYBAR cites «cf. White 2003, in a fair economy»; the
# position bracket keeps «cf. White 2003» (a lowercase qualifier there is not read as a source).
CORES = {frozenset(k): v for k, v in [
    ({"STOPWORK", "COST"}, "a basic income: few people would stop working (cf. Van Parijs & "
                           "Vanderborght 2017)"),
    ({"STOPWORK"}, "a basic income: few people would stop working"),
    ({"STOPWORKBAR"}, "a basic income, even if many work less: time for care, study and rest is "
                      "worth it"),
    ({"UNIVERSALINCOME", "FREEDOMINCOME", "AUTOMATION"}, "no basic income: targeted aid or a "
                                                         "guaranteed job secures the freedom to "
                                                         "refuse bad work, and asks for a "
                                                         "contribution in return (cf. White 2003)"),
    ({"UNIVERSALINCOME", "FREEDOMINCOME"}, "no basic income: targeted aid or a guaranteed job "
                                           "secures the freedom to refuse bad work, and asks for "
                                           "a contribution in return"),
    ({"UNIVERSALINCOME", "REALFREEDOM", "AUTOMATION"}, "no basic income: no one able to work is "
                                                       "owed enough to live on without taking the "
                                                       "work offered (cf. Mead 1986)"),
    ({"UNIVERSALINCOME", "REALFREEDOM"}, "no basic income: no one able to work is owed enough to "
                                         "live on without taking the work offered"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"REALFREEDOM"}, "no one is owed enough to live on without taking the work offered"),
    ({"FREEDOMINCOME"}, "aid for those in need, or a guaranteed job, secures enough to live on "
                        "better than a basic income"),
    ({"AUTOMATION"}, "machines will not leave many people unable to earn a living (cf. Autor "
                     "2015)"),
    ({"AUTOMATIONINCOME"}, "if machines take over work, a basic income is not the answer"),
    ({"RECIPROCITY"}, "people able to work who live on what others produce need not contribute "
                      "anything in return"),
    ({"RECIPROCITYBAR"}, "a basic income is compatible with a duty to contribute"),
    ({"COST"}, "a country could afford a basic income"),
    ({"COSTBAR"}, "a basic income is right even at a great cost to the economy"),
]}
# The nested cores keep the also lines of the claims they absorb.
ALSO = {frozenset({"STOPWORK", "COST"}): (SIDE[frozenset({"COST"})],),
        frozenset({"UNIVERSALINCOME", "FREEDOMINCOME", "AUTOMATION"}): (SIDE[frozenset({"AUTOMATION"})],),
        frozenset({"UNIVERSALINCOME", "REALFREEDOM", "AUTOMATION"}): (SIDE[frozenset({"AUTOMATION"})],)}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
