"""Wealth tax cluster: a yearly tax on great fortunes, political power, a
growing share of wealth, money that flees, taxing taxed money again, and
self-ownership.

Facts and values are separate claims: whether great wealth buys political
power (Xv), whether the share of the very rich keeps growing (Zv), whether a
wealth tax raises little (Zr) and whether great wealth was mostly taxed
already (Xf) are empirical; the bridges and NODOUBLETAX carry the values.

Imports SELFOWNERSHIP (atom Ow) from self-ownership (shared with the minimum
wage). Run: uv run wealth_tax.py
"""
import selfownership
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

SELFOWNERSHIP = next(a for a in selfownership.AXIOMS if a.id == "SELFOWNERSHIP")

ATOMS = atoms("Wu", "Xv", "Zv", "Zr", "Zn", "Xf", "Ow")

AXIOMS = [
    Axiom("WEALTHTAX", "The government ought to tax the wealth of the very rich every year, not "
          "only their income (a wealth tax).", "Wu", lambda w: w["Wu"],
          sources="Piketty 2014; Saez & Zucman 2019"),
    Axiom("WEALTHPOWER", "Great wealth gives the very rich far more power over politics than "
          "other citizens have.", "Xv", lambda w: w["Xv"],
          sources="Gilens & Page 2014"),
    Axiom("POWERTAX", "If great wealth gives the very rich far more power over politics than other "
          "citizens have, the government ought to tax the wealth of the very rich every year: "
          "power among citizens ought to be more equal.", "Xv → Wu",
          lambda w: not w["Xv"] or w["Wu"],
          sources="Saez & Zucman 2019",
          proof="lean/AuditEcon.lean: Fortune.POWERTAX"),
    Axiom("GROWINGSHARE", "Without a wealth tax, the part of all wealth that the very rich own "
          "keeps growing.", "Zv", lambda w: w["Zv"],
          sources="Piketty 2014"),
    Axiom("GROWINGTAX", "If, without a wealth tax, the part of all wealth that the very rich "
          "own keeps growing, the government ought to tax the wealth of the very rich every year.",
          "Zv → Wu", lambda w: not w["Zv"] or w["Wu"],
          sources="Piketty 2014",
          proof="lean/AuditEcon.lean: Fortune.GROWINGTAX"),
    Axiom("FLIGHT", "A wealth tax would raise little money, because the very rich would move "
          "their wealth or themselves abroad, or hide what they own.", "Zr", lambda w: w["Zr"],
          sources="OECD 2018; denied by Saez & Zucman 2019"),
    Axiom("FLIGHTBAR", "If a wealth tax would raise little money, because the very rich would move "
          "or hide their wealth, the government ought not tax the wealth of the very rich every "
          "year.", "Zr → ¬Wu", lambda w: not w["Zr"] or not w["Wu"],
          proof="lean/AuditEcon.lean: Fortune.FLIGHTBAR"),
    Axiom("NODOUBLETAX", "Money that has already been taxed as income ought not be taxed again "
          "just because its owner keeps it.", "Zn", lambda w: w["Zn"]),
    Axiom("TAXEDBEFORE", "Most of the wealth of the very rich comes from income that has already "
          "been taxed.", "Xf", lambda w: w["Xf"],
          sources="denied by Saez & Zucman 2019"),
    Axiom("DOUBLETAXBAR", "If money already taxed as income ought not be taxed again, and most of "
          "the wealth of the very rich comes from income already taxed, the government ought not "
          "tax the wealth of the very rich every year.", "Zn ∧ Xf → ¬Wu",
          lambda w: not (w["Zn"] and w["Xf"]) or not w["Wu"],
          proof="lean/AuditEcon.lean: Fortune.DOUBLETAXBAR"),
    SELFOWNERSHIP,
    Axiom("OWNWEALTH", "If each person completely owns their own labour, the government ought not "
          "tax the wealth of the very rich every year: what people gain by their labour and by "
          "free exchange is theirs.", "Ow → ¬Wu", lambda w: not w["Ow"] or not w["Wu"],
          sources="cf. Nozick 1974",
          proof="lean/AuditEcon.lean: Fortune.OWNWEALTH"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "WEALTHTAX": "the government ought not tax wealth every year",
    "WEALTHPOWER": "great wealth does not give the very rich far more power over politics",
    "POWERTAX": "more power for the very rich does not call for a wealth tax",
    "GROWINGSHARE": "the part of all wealth that the very rich own does not keep growing",
    "GROWINGTAX": "a growing part for the very rich does not call for a wealth tax",
    "FLIGHT": "a wealth tax would raise real money",
    "FLIGHTBAR": "a wealth tax is right even if it raises little",
    "NODOUBLETAX": "money taxed as income may be taxed again",
    "TAXEDBEFORE": "much of the wealth of the very rich was never taxed as income",
    "DOUBLETAXBAR": "a yearly tax on wealth does not tax the same money twice",
    "SELFOWNERSHIP": "no one completely owns their own labour",
    "OWNWEALTH": "self-owners may still be taxed on their wealth",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For a wealth tax: two answers to the
# argument that money flees (it would not; or the tax is right anyway). Against: one view, named
# by the three arguments every such position keeps (any one is enough), with the answers to the
# power and growing-share arguments as also lines. Sources sit only on the versions their authors
# hold (nested cores, Round 3 holder sweep): Saez & Zucman and Piketty deny TAXEDBEFORE, so not on
# the versions that keep it; Nozick grants the facts and rejects the two bridges. They take no
# stand on self-ownership, so they sit on both self-ownership versions (Round 5: the Round 4
# nested cores gave them a drop they never made). They do reject NODOUBLETAX (REJECTS): they
# would tax wealth on top of income (ENCODING_REVIEW.md «Round 5 fixes, Economics»).
PRACTICAL = {"WEALTHTAX", "SELFOWNERSHIP", "NODOUBLETAX"}
CORES = {frozenset(k): v for k, v in [
    ({"FLIGHT", "TAXEDBEFORE"}, "a wealth tax: a yearly tax on great fortunes would raise real "
                                "money (Saez & Zucman 2019; Piketty 2014)"),
    ({"FLIGHT"}, "a wealth tax: a yearly tax on great fortunes would raise real money"),
    ({"FLIGHTBAR", "TAXEDBEFORE"}, "a wealth tax, even if it raises little: its point is to check "
                                   "great fortunes, not to raise money (cf. Piketty 2014)"),
    ({"FLIGHTBAR"}, "a wealth tax, even if it raises little: its point is to check great "
                    "fortunes, not to raise money"),
    ({"WEALTHTAX", "POWERTAX", "GROWINGTAX"}, "no wealth tax: it would raise little, tax taxed "
                                              "money again, or take what people gained by their "
                                              "own labour (cf. Nozick 1974)"),
    ({"WEALTHTAX"}, "no wealth tax: it would raise little, tax taxed money again, or take what "
                    "people gained by their own labour"),
    # Round 6 symmetry: the practical objection alone, for those who reject self-ownership and
    # would tax money twice. Variant cores (REJECTS of their own extras): the lead one grants the
    # facts and rejects the bridges, as the Nozick view does; one also denies TAXEDBEFORE; the
    # last answers the bare core (a power or growing-share fact denied).
    ({*PRACTICAL, "POWERTAX", "GROWINGTAX"}, "no wealth tax: it would raise little, because the "
                                             "very rich would move or hide their wealth (cf. "
                                             "Scheuer & Slemrod 2021)"),
    ({*PRACTICAL, "POWERTAX", "GROWINGTAX", "TAXEDBEFORE"}, "no wealth tax: it would raise little, "
                                                           "because the very rich would move or "
                                                           "hide their wealth"),
    (PRACTICAL, "no wealth tax: it would raise little, because the very rich would move or hide "
                "their wealth"),
]}
# Order sets the lead version of each view (export ranks versions by SIDE order): against, the
# one that grants the facts and rejects the bridges; for, the one that denies TAXEDBEFORE and
# rejects OWNWEALTH.
SIDE = {frozenset(k): v for k, v in [
    ({"POWERTAX"}, "more power for the very rich calls for other means, such as limits on money "
                   "in politics, or for none, not a wealth tax"),
    ({"GROWINGTAX"}, "a growing part for the very rich calls for other taxes, such as a tax on "
                     "gains as income, or for none, not a wealth tax"),
    ({"TAXEDBEFORE"}, "much of the wealth of the very rich was never taxed as income "
                      "(Saez & Zucman 2019)"),
    ({"OWNWEALTH"}, "self-owners may still be taxed on their wealth"),
    ({"WEALTHPOWER"}, "great wealth does not give the very rich far more power over politics"),
    ({"GROWINGSHARE"}, "the share of wealth held by the very rich does not keep growing"),
    ({"NODOUBLETAX"}, "money taxed as income may be taxed again"),
    ({"DOUBLETAXBAR"}, "a yearly tax on wealth does not tax the same money twice"),
    ({"SELFOWNERSHIP"}, "no one completely owns their own labour"),
]}
REJECTS = {frozenset({"FLIGHT", "TAXEDBEFORE"}): frozenset({"NODOUBLETAX"}),
           frozenset({"FLIGHTBAR", "TAXEDBEFORE"}): frozenset({"NODOUBLETAX"}),
           frozenset({*PRACTICAL, "POWERTAX", "GROWINGTAX"}): frozenset({"SELFOWNERSHIP", "NODOUBLETAX"}),
           frozenset({*PRACTICAL, "POWERTAX", "GROWINGTAX", "TAXEDBEFORE"}):
               frozenset({"SELFOWNERSHIP", "NODOUBLETAX", "TAXEDBEFORE"}),
           frozenset(PRACTICAL): frozenset({"SELFOWNERSHIP", "NODOUBLETAX"})}
# The nested cores keep the also lines of the claims they absorb.
ALSO = {frozenset({"FLIGHT", "TAXEDBEFORE"}): (SIDE[frozenset({"TAXEDBEFORE"})],),
        frozenset({"FLIGHTBAR", "TAXEDBEFORE"}): (SIDE[frozenset({"TAXEDBEFORE"})],),
        frozenset({"WEALTHTAX", "POWERTAX", "GROWINGTAX"}): (SIDE[frozenset({"POWERTAX"})],
                                                            SIDE[frozenset({"GROWINGTAX"})]),
        frozenset({*PRACTICAL, "POWERTAX", "GROWINGTAX"}): (SIDE[frozenset({"POWERTAX"})],
                                                           SIDE[frozenset({"GROWINGTAX"})]),
        frozenset({*PRACTICAL, "POWERTAX", "GROWINGTAX", "TAXEDBEFORE"}): (
            SIDE[frozenset({"POWERTAX"})], SIDE[frozenset({"GROWINGTAX"})],
            SIDE[frozenset({"TAXEDBEFORE"})])}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
