"""Reparations cluster: whether the governments of countries that carried out
slavery or colonial rule owe reparations for it today.

Facts and values are separate claims. Whether some racial groups still suffer
from the effects of past racial injustice (Vw), whether much of the wealth of
some rich countries comes from slavery or colonial rule (Baf), and whether help
by present need would repair any lasting harm as well as reparations (Bag) are
empirical. Values: that a government owes repair for the country's past wrongs
(Bad), and that no person owes repair for a wrong done before they were born
(Bae). Negations of «owe» are «need not pay».

Imports PASTWRONGS (atom Vw) from affirmative action, with the same meaning.
Affirmative action asks whether race may count in admissions and hiring;
this debate asks whether repair is owed for slavery and colonial rule, so
no other claim repeats it. Run: uv run reparations.py
"""
import affirmative
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

PASTWRONGS = next(a for a in affirmative.AXIOMS if a.id == "PASTWRONGS")

ATOMS = atoms("Bac", "Vw", "Bad", "Bae", "Baf", "Bag")

AXIOMS = [
    Axiom("REPARATIONS", "The governments of countries that carried out slavery or colonial rule "
          "owe reparations for it today, to the descendants of those who were enslaved or ruled, "
          "or to their countries.", "Bac", lambda w: w["Bac"],
          sources="Boxill 1972; Coates 2014; Darity & Mullen 2020"),
    PASTWRONGS,
    Axiom("LASTINGREPAIR", "If some racial groups still suffer from the effects of past racial "
          "injustice, the governments of countries that carried out slavery or colonial rule owe "
          "reparations for it today: slavery and colonial rule are at the root of that injustice, and "
          "repair is owed where the harm still lasts.", "Vw → Bac",
          lambda w: not w["Vw"] or w["Bac"],
          sources="Coates 2014",
          proof="lean/AuditCivil.lean: Repair.LASTINGREPAIR"),
    Axiom("STATEDEBT", "A country's government owes repair for grave wrongs that the country did, "
          "even after all who did them or suffered them have died, just as it still owes the "
          "country's old debts.", "Bad", lambda w: w["Bad"],
          sources="Thompson 2002"),
    Axiom("STATEDEBTREPAIR", "If a country's government owes repair for grave wrongs that the "
          "country did, even after all who did them or suffered them have died, the governments of "
          "countries that carried out slavery or colonial rule owe reparations for it today.",
          "Bad → Bac", lambda w: not w["Bad"] or w["Bac"],
          sources="Thompson 2002",
          proof="lean/AuditCivil.lean: Repair.STATEDEBTREPAIR"),
    Axiom("NOINHERITEDGUILT", "No person owes repair for a wrong that was done before they were "
          "born.", "Bae", lambda w: w["Bae"],
          sources=""),
    Axiom("TAXPAYERSBAR", "If no person owes repair for a wrong that was done before they were "
          "born, the governments of countries that carried out slavery or colonial rule need not "
          "pay reparations for it today: the money would come from citizens who did no such "
          "wrong.", "Bae → ¬Bac", lambda w: not w["Bae"] or not w["Bac"],
          sources="cf. Horowitz 2002",
          proof="lean/AuditCivil.lean: Repair.TAXPAYERSBAR"),
    Axiom("ENRICHED", "Much of the wealth of some rich countries today comes from slavery or "
          "colonial rule.", "Baf", lambda w: w["Baf"],
          sources="Williams 1944; criticized by Eltis & Engerman 2000"),
    Axiom("ENRICHEDREPAY", "If much of the wealth of some rich countries today comes from slavery or "
          "colonial rule, the governments of countries that carried out slavery or colonial rule "
          "owe reparations for it today: wealth gained by injustice ought to go back to those "
          "wronged or to their heirs.", "Baf → Bac", lambda w: not w["Baf"] or w["Bac"],
          proof="lean/AuditCivil.lean: Repair.ENRICHEDREPAY"),
    Axiom("NEEDINSTEAD", "Help given to people by their present need, whatever their ancestry, "
          "would do as much as reparations to repair any lasting harm of slavery and colonial "
          "rule.", "Bag", lambda w: w["Bag"],
          sources="cf. Wilson 1987; denied by Darity & Mullen 2020"),
    Axiom("NEEDBAR", "If help given to people by their present need would do as much as "
          "reparations to repair any lasting harm of slavery and colonial rule, the governments of "
          "countries that carried out slavery or colonial rule need not pay reparations for it "
          "today: they ought to help people by their need instead.", "Bag → ¬Bac",
          lambda w: not w["Bag"] or not w["Bac"],
          proof="lean/AuditCivil.lean: Repair.NEEDBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "REPARATIONS": "no reparations are owed for slavery or colonial rule",
    "PASTWRONGS": "past racial injustice no longer holds groups back",
    "LASTINGREPAIR": "lasting harm does not by itself make reparations owed",
    "STATEDEBT": "a government owes no repair once all who did or suffered a wrong have died",
    "STATEDEBTREPAIR": "a government's duty to repair old wrongs does not reach reparations",
    "NOINHERITEDGUILT": "some people owe repair for wrongs done before they were born",
    "TAXPAYERSBAR": "a government can owe repair that its citizens did not cause",
    "ENRICHED": "little of the wealth of rich countries today comes from slavery or colonial rule",
    "ENRICHEDREPAY": "wealth that came from old injustice does not make reparations owed",
    "NEEDINSTEAD": "help by need would not repair what reparations would",
    "NEEDBAR": "reparations repair a wrong, not only a harm",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Reparations: two answers to «I never owned
# slaves» (a government can owe what its citizens did not cause; or some people owe repair for
# wrongs done before they were born). No reparations: the core, with its answers to the three
# arguments for reparations as SIDE cores.
# Sources sit only on the versions their authors hold (RSI round 3). Boxill 1972 and Thompson
# 2002 hold that reparation answers a wrong, which help by need does not (NEEDBAR dropped).
# Coates 2014 and Darity & Mullen 2020 argue that help by need, whatever ancestry, would not
# close the gap that slavery and later wrongs left (NEEDINSTEAD dropped; round 4). Headline
# fairness (round 4): almost no academic opponent denies that past wrongs still hold groups
# back, so the lead no-reparations version keeps PASTWRONGS, ENRICHED and STATEDEBT and rejects
# the bridges. Round 6: it has no source. Waldron 1992's supersession thesis (changed
# circumstances can end an old entitlement) is about land and property, and he stresses present
# injustice; he does not argue that no reparations are owed for slavery, so «cf. Waldron 1992»
# sits only on the «so much has changed» line (ENRICHEDREPAY). Horowitz 2002 denies that all
# descendants still suffer from slavery and that the precedents (living victims) reach the
# dead: cf. only on the PASTWRONGS and STATEDEBT versions.
CORES = {frozenset(k): v for k, v in [
    ({"TAXPAYERSBAR", "NEEDBAR"}, "reparations: a government can owe repair for its country's "
                                  "wrongs, though no citizen now living did them (Boxill 1972; "
                                  "Thompson 2002)"),
    ({"TAXPAYERSBAR", "NEEDINSTEAD"}, "reparations: a government can owe repair for its country's "
                                      "wrongs, though no citizen now living did them (Coates 2014; "
                                      "Darity & Mullen 2020)"),
    ({"TAXPAYERSBAR"}, "reparations: a government can owe repair for its country's wrongs, though "
                       "no citizen now living did them"),
    ({"NOINHERITEDGUILT"}, "reparations: some people owe repair for wrongs done before they were "
                           "born"),
    ({"REPARATIONS", "LASTINGREPAIR", "ENRICHEDREPAY", "STATEDEBTREPAIR"},
     "no reparations are owed for slavery or colonial rule"),
    ({"REPARATIONS", "PASTWRONGS", "STATEDEBT"}, "no reparations are owed for slavery or colonial "
                                                 "rule (cf. Horowitz 2002)"),
    ({"REPARATIONS"}, "no reparations are owed for slavery or colonial rule"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"NEEDINSTEAD"}, "help by need would not repair what reparations would (Darity & Mullen 2020)"),
    ({"NEEDBAR"}, "reparations repair a wrong, not only a harm"),
    ({"PASTWRONGS"}, "past racial injustice no longer holds groups back"),
    ({"LASTINGREPAIR"}, "lasting harm does not by itself make reparations owed"),
    ({"STATEDEBT"}, "a government owes no repair once all who did or suffered a wrong have died"),
    ({"STATEDEBTREPAIR"}, "a government's duty to repair old wrongs does not reach reparations"),
    ({"ENRICHED"}, "little of the wealth of rich countries today comes from slavery or colonial rule "
                   "(cf. Eltis & Engerman 2000)"),
    ({"ENRICHEDREPAY"}, "wealth that came from old injustice does not make reparations owed: "
                        "so much has changed that what was owed then is no longer owed (cf. Waldron 1992)"),
]}
# The nested cores above hold SIDE claims; ALSO keeps their lines under them (without a source
# where the core already names it).
ALSO = {frozenset({"TAXPAYERSBAR", "NEEDBAR"}): (SIDE[frozenset({"NEEDBAR"})],),
        frozenset({"TAXPAYERSBAR", "NEEDINSTEAD"}):
            ("help by need would not repair what reparations would",),
        frozenset({"REPARATIONS", "LASTINGREPAIR", "ENRICHEDREPAY", "STATEDEBTREPAIR"}):
            (SIDE[frozenset({"LASTINGREPAIR"})], SIDE[frozenset({"ENRICHEDREPAY"})],
             SIDE[frozenset({"STATEDEBTREPAIR"})]),
        frozenset({"REPARATIONS", "PASTWRONGS", "STATEDEBT"}):
            (SIDE[frozenset({"PASTWRONGS"})], SIDE[frozenset({"STATEDEBT"})])}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
