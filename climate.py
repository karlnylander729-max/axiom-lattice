"""Climate policy cluster: how much people alive now ought to give up for
people who will live later, and who ought to pay. Values: no pure time
discount, ability to pay, polluter pays. Facts, each its own empirical claim
tied to the values by an if-claim: how great the harm of slow cuts will be,
whether people in 2100 will be much richer, and which countries caused most
past emissions.

Ability to pay (Zw) works on both questions: it puts most of the cost on
rich countries, and, if people in 2100 will be much richer, it argues
against a large cost now. Not linked to environment (intrinsic value in
nature) or population (person-affecting views): no atom there says what
these claims need; the non-identity problem for climate is a seminar
question. Run: uv run climate.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Zk", "Yl", "Zo", "Yd", "Zw", "Yt", "Zs", "Ei")

AXIOMS = [
    Axiom("CUTBY2050", "The world's governments have a duty to cut greenhouse gas emissions to near "
          "zero by about 2050, even at a large cost to people alive now.", "Zk", lambda w: w["Zk"]),
    Axiom("NODISCOUNT", "The well-being of people who will live later counts as much as the "
          "well-being of people alive now: a harm does not matter less because it comes later.",
          "Yl", lambda w: w["Yl"],
          sources="Ramsey 1928; Stern 2007; criticized by Nordhaus 2007"),
    Axiom("GREATHARM", "Unless greenhouse gas emissions are cut to near zero by about 2050, climate "
          "change will harm people who live later far more than cutting them would cost people "
          "alive now.", "Zo", lambda w: w["Zo"],
          sources="Stern 2007"),
    Axiom("FUTUREDUTY", "If the well-being of people who will live later counts as much as ours, and "
          "slow cuts would harm them far more than quick cuts would cost us, the world's governments "
          "have a duty to cut emissions to near zero by about 2050, even at a large cost to people "
          "alive now.", "Yl ∧ Zo → Zk", lambda w: not (w["Yl"] and w["Zo"]) or w["Zk"],
          sources="Stern 2007",
          proof="lean/AuditPolicy.lean: Climate.FUTUREDUTY"),
    Axiom("RICHERLATER", "People who will live in 2100 will be much richer than people alive now, "
          "even with climate change.", "Yd", lambda w: w["Yd"],
          sources="Schelling 1995"),
    Axiom("ABILITYTOPAY", "Those most able to pay ought to pay most of the cost of a problem that "
          "many people share (ability to pay).", "Zw", lambda w: w["Zw"],
          sources="Shue 1999; Caney 2010"),
    Axiom("RICHERPAY", "If those most able to pay ought to pay most of the cost, and people in 2100 "
          "will be much richer than people alive now, the world's governments have no duty to cut "
          "emissions to near zero by about 2050 at a large cost to people alive now: the richer "
          "people of the future ought to bear more of the cost.", "Zw ∧ Yd → ¬Zk",
          lambda w: not (w["Zw"] and w["Yd"]) or not w["Zk"],
          sources="cf. Schelling 1995",
          proof="lean/AuditPolicy.lean: Climate.RICHERPAY"),
    Axiom("EACHOWN", "Rich countries have no duty to pay most of the cost of fighting climate "
          "change: each country need pay only for cutting its own emissions.", "¬Yt",
          lambda w: not w["Yt"],
          sources="cf. Posner & Weisbach 2010"),
    Axiom("POLLUTERPAYS", "Those whose emissions cause harm ought to pay for that harm, in proportion "
          "to their emissions (polluter pays).", "Zs", lambda w: w["Zs"],
          sources="Shue 1999; Caney 2005"),
    Axiom("PASTEMISSIONS", "The countries that are now rich caused most of the carbon dioxide "
          "emissions from burning coal, oil and gas since 1850.", "Ei", lambda w: w["Ei"]),
    Axiom("POLLUTERRICH", "If those whose emissions cause harm ought to pay in proportion to their "
          "emissions, and the countries that are now rich caused most emissions since 1850, rich "
          "countries have a duty to pay most of the cost of fighting climate change.",
          "Zs ∧ Ei → Yt", lambda w: not (w["Zs"] and w["Ei"]) or w["Yt"],
          sources="Shue 1999; criticized by Caney 2005",
          proof="lean/AuditPolicy.lean: Climate.POLLUTERRICH"),
    Axiom("ABILITYRICH", "If those most able to pay ought to pay most of the cost of a shared problem, "
          "rich countries have a duty to pay most of the cost of fighting climate change.",
          "Zw → Yt", lambda w: not w["Zw"] or w["Yt"],
          sources="Caney 2010",
          proof="lean/AuditPolicy.lean: Climate.ABILITYRICH"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "CUTBY2050": "no duty to cut emissions to near zero by 2050 at a large cost now",
    "NODISCOUNT": "harms that come later matter less",
    "GREATHARM": "slow cuts would not harm later people far more than quick cuts cost",
    "FUTUREDUTY": "even a far greater harm later does not justify a large cost now",
    "RICHERLATER": "people in 2100 will not be much richer than people now",
    "ABILITYTOPAY": "those most able to pay need not pay most",
    "RICHERPAY": "richer people later cannot undo harm that only quick cuts prevent",
    "EACHOWN": "rich countries have a duty to pay most of the cost",
    "POLLUTERPAYS": "who pays is not strictly in proportion to emissions",
    "PASTEMISSIONS": "the rich countries did not cause most past emissions",
    "POLLUTERRICH": "past emissions count for less, since earlier emitters did not know the harm",
    "ABILITYRICH": "being able to pay gives rich countries no duty to pay most",
}.items()}
NAME = namer(LABELS)
# Recognised views on how much to give up now, keyed by the claims they drop. The answers on who
# pays are SIDE cores (also lines), so each view can be joined with any answer on who pays.
# Sources sit only on the versions their authors hold (nested cores, Round 3 holder sweep): Stern
# holds that rich countries ought to bear more of the cost; Nordhaus, Lomborg and Beckerman &
# Pasek argue for no transfer of that kind and no payment for past harm, so their versions keep
# EACHOWN and reject ABILITYRICH and POLLUTERPAYS (a judgement: ENCODING_REVIEW.md).
# Headline fairness (Round 4): the quick-cuts side leads with Stern's view, which grants that
# people in 2100 will be richer; the view that denies it (RICHERLATER) comes after.
NOCOST = {"ABILITYRICH", "POLLUTERPAYS"}
CORES = {frozenset(k): v for k, v in [
    ({"RICHERPAY", "EACHOWN"}, "quick cuts: emissions near zero by 2050, and richer people later "
                               "cannot undo harm that only quick cuts prevent (see Stern 2007)"),
    ({"RICHERPAY"}, "quick cuts: emissions near zero by 2050, and richer people later cannot "
                    "undo harm that only quick cuts prevent"),
    ({"RICHERLATER"}, "quick cuts: emissions near zero by 2050, and people in 2100 will not be "
                      "much richer than we are"),
    ({"ABILITYTOPAY"}, "quick cuts, without an ability-to-pay rule: emissions near zero by 2050, "
                       "and those most able to pay need not pay most"),
    ({"CUTBY2050", "NODISCOUNT", *NOCOST}, "no large cost now: harms that come later count for "
                                           "less, so the cost now ought to stay small (Nordhaus "
                                           "2008)"),
    ({"CUTBY2050", "NODISCOUNT"}, "no large cost now: harms that come later count for less, so the cost "
                                  "now ought to stay small"),
    ({"CUTBY2050", "GREATHARM", *NOCOST}, "no large cost now: slow cuts would not harm later "
                                          "people far more than quick cuts would cost now "
                                          "(Lomborg 2007)"),
    ({"CUTBY2050", "GREATHARM"}, "no large cost now: slow cuts would not harm later people far more "
                                 "than quick cuts would cost now"),
    ({"CUTBY2050", "FUTUREDUTY", *NOCOST}, "no large cost now: even a far greater harm later does "
                                           "not oblige people now to bear a large cost (cf. "
                                           "Beckerman & Pasek 2001)"),
    ({"CUTBY2050", "FUTUREDUTY"}, "no large cost now: even a far greater harm later does not oblige "
                                  "people now to bear a large cost"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"EACHOWN"}, "rich countries have a duty to pay most of the cost"),
    ({"ABILITYRICH"}, "being able to pay gives rich countries no duty to pay most"),
    ({"POLLUTERPAYS"}, "who pays is not strictly in proportion to emissions"),
    ({"POLLUTERRICH"}, "past emissions count for less, since earlier emitters did not know the harm"),
    ({"PASTEMISSIONS"}, "the rich countries did not cause most past emissions"),
]}
# The nested cores keep the also lines of the claims they absorb.
NOCOST_LINES = (SIDE[frozenset({"ABILITYRICH"})], SIDE[frozenset({"POLLUTERPAYS"})])
ALSO = {frozenset({"RICHERPAY", "EACHOWN"}): (SIDE[frozenset({"EACHOWN"})],),
        **{k: NOCOST_LINES for k in CORES if NOCOST <= k}}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
