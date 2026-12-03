"""Price gouging cluster: whether the government ought to ban sellers from
raising the prices of necessities far above their ordinary prices in an
emergency, and whether doing so is wrong.

Facts and values are separate claims. Whether a ban leads to worse
shortages (Yq) and whether high prices bring in few more necessities and
mostly move them to those who can pay most (Ek) are empirical; the
bridges say what follows if they hold. Values: that price gouging is
wrong (Xu), that necessities ought to go first to those who need them
most (Lh), free transfer (Li) and the nonworseness of selling at a high
price compared with not selling at all (Zi). The moral question (is it
wrong?) and the legal one (ought the government to ban it?) are separate
claims joined by WRONGBAN, so «wrong but not to be banned» can be said.

Imports LIBERTY (atom Li) from justice: the free transfer that upsets
patterns of distribution there is the freedom to sell at any agreed
price here. Run: uv run gouging.py
"""
import justice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster, split_label

LIBERTY = next(a for a in justice.AXIOMS if a.id == "LIBERTY")

ATOMS = atoms("Xd", "Xu", "Yq", "Ek", "Lh", "Li", "Zi")

AXIOMS = [
    Axiom("GOUGINGBAN", "The government ought to ban price gouging: raising the prices of "
          "necessities far above their ordinary prices in an emergency.", "Xd", lambda w: w["Xd"],
          sources="cf. Snyder 2009; criticized by Zwolinski 2008"),
    Axiom("GOUGINGWRONG", "It is wrong for a seller to raise the prices of necessities far above "
          "their ordinary prices in an emergency.", "Xu", lambda w: w["Xu"],
          sources="Sandel 2009; Snyder 2009; denied by Zwolinski 2008"),
    Axiom("WRONGBAN", "If it is wrong for a seller to raise the prices of necessities far above "
          "their ordinary prices in an emergency, the government ought to ban price gouging.",
          "Xu → Xd", lambda w: not w["Xu"] or w["Xd"],
          sources="cf. Sandel 2009",
          proof="lean/AuditPolity.lean: Gouging.WRONGBAN"),
    Axiom("SHORTAGES", "A ban on price gouging leads to worse shortages of necessities in an "
          "emergency than there would be without the ban.", "Yq", lambda w: w["Yq"],
          sources="Zwolinski 2008; Giberson 2011; criticized by Snyder 2009"),
    Axiom("SHORTAGEBAR", "If a ban on price gouging leads to worse shortages of necessities in an "
          "emergency, the government need not ban price gouging: the ban would harm many of the "
          "people it aims to protect.", "Yq → ¬Xd", lambda w: not w["Yq"] or not w["Xd"],
          sources="Zwolinski 2008",
          proof="lean/AuditPolity.lean: Gouging.SHORTAGEBAR"),
    Axiom("FEWMORE", "In an emergency, prices far above ordinary prices bring in few more "
          "necessities: mostly they move the necessities there are to those who can pay most.",
          "Ek", lambda w: w["Ek"],
          sources="cf. Snyder 2009; denied by Zwolinski 2008"),
    Axiom("NEEDFIRST", "In an emergency, necessities ought to go first to those who need them "
          "most, not to those who can pay most.", "Lh", lambda w: w["Lh"],
          sources="Snyder 2009"),
    Axiom("NEEDBAN", "If in an emergency necessities ought to go first to those who need them "
          "most, and prices far above ordinary prices mostly move the necessities there are to "
          "those who can pay most, the government ought to ban price gouging.", "Lh ∧ Ek → Xd",
          lambda w: not (w["Lh"] and w["Ek"]) or w["Xd"],
          sources="Snyder 2009",
          proof="lean/AuditPolity.lean: Gouging.NEEDBAN"),
    LIBERTY,
    Axiom("FREEPRICE", "If people may freely transfer what they justly hold, the government ought "
          "not ban price gouging: a seller may sell what they own at any price a buyer accepts.",
          "Li → ¬Xd", lambda w: not w["Li"] or not w["Xd"],
          sources="cf. Nozick 1974",
          proof="lean/AuditPolity.lean: Gouging.FREEPRICE"),
    Axiom("NONWORSE", "A seller who sells necessities in an emergency at prices far above their "
          "ordinary prices does no greater wrong than a seller who does not sell them there at "
          "all.", "Zi", lambda w: w["Zi"],
          sources="Zwolinski 2008; criticized by Snyder 2009"),
    Axiom("NONWORSEBAR", "If a seller who sells necessities in an emergency at prices far above "
          "their ordinary prices does no greater wrong than one who does not sell them there at "
          "all, it is not wrong for a seller to raise the prices of necessities far above their "
          "ordinary prices in an emergency: not selling there at all is not wrong.", "Zi → ¬Xu",
          lambda w: not w["Zi"] or not w["Xu"],
          sources="Zwolinski 2008",
          proof="lean/AuditPolity.lean: Gouging.NONWORSEBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "GOUGINGBAN": "the government need not ban price gouging",
    "GOUGINGWRONG": "raising the prices of necessities in an emergency is not wrong",
    "WRONGBAN": "a wrong price rise need not be banned by law",
    "SHORTAGES": "a ban on price gouging does not lead to worse shortages",
    "SHORTAGEBAR": "worse shortages do not rule out a ban",
    "FEWMORE": "high prices in an emergency do more than move necessities to those who can pay most",
    "NEEDFIRST": "necessities need not go first to those who need them most",
    "NEEDBAN": "putting need first does not call for a ban",
    "LIBERTY": "people may not always transfer what they hold on any terms they agree",
    "FREEPRICE": "free transfer may be limited by a ban on price gouging",
    "NONWORSE": "selling at a price far above the ordinary price can be worse than not selling",
    "NONWORSEBAR": "selling at such prices is wrong, and so is not selling there at all",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For a ban: two answers to the shortage
# argument (no worse shortages, or worth them). Against: three answers to the case for a ban
# (it is not wrong; wrong but not for the law; high prices bring in more). The answers on free
# transfer, nonworseness and need are SIDE cores (also lines). Snyder 2009 is «cf.» on both ban
# views: his case is fair access to necessities (the SHORTAGEBAR answer), and he doubts that high
# prices bring in many more necessities (FEWMORE), which a no-worse-shortages reader shares; he
# does not argue for a law as such.
# Sources sit only on the version their authors hold (nested cores lead; RSI round 3): Snyder
# rejects LIBERTY (unlimited free transfer) and Zwolinski's NONWORSE, and holds GOUGINGWRONG;
# Zwolinski denies FEWMORE.
CORES = {frozenset(k): v for k, v in [
    ({"SHORTAGES", "LIBERTY", "NONWORSE"}, "a ban on price gouging: such a ban does not lead to "
                                           "worse shortages (cf. Snyder 2009)"),
    ({"SHORTAGES"}, "a ban on price gouging: such a ban does not lead to worse shortages"),
    ({"SHORTAGEBAR", "LIBERTY", "NONWORSE"}, "a ban on price gouging, even if it leads to worse "
                                             "shortages: fair access to necessities matters more "
                                             "(cf. Snyder 2009)"),
    ({"SHORTAGEBAR"}, "a ban on price gouging, even if it leads to worse shortages: fair access "
                      "to necessities matters more"),
    ({"GOUGINGBAN", "GOUGINGWRONG", "FEWMORE"}, "no ban: raising the prices of necessities in an "
                                                "emergency is not wrong (Zwolinski 2008)"),
    ({"GOUGINGBAN", "GOUGINGWRONG"}, "no ban: raising the prices of necessities in an emergency "
                                     "is not wrong"),
    ({"GOUGINGBAN", "WRONGBAN"}, "no ban, though price gouging is wrong: not every wrong ought "
                                 "to be banned by law"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"FEWMORE"}, "high prices in an emergency do more than move necessities to those who can "
                  "pay most (Zwolinski 2008)"),
    ({"NEEDFIRST"}, "necessities need not go first to those who need them most"),
    ({"NEEDBAN"}, "putting need first does not call for a ban"),
    ({"LIBERTY"}, "people may not always transfer what they hold on any terms they agree"),
    ({"FREEPRICE"}, "free transfer may be limited by a ban on price gouging"),
    ({"NONWORSE"}, "selling at a price far above the ordinary price can be worse than not "
                   "selling (Snyder 2009)"),
    ({"NONWORSEBAR"}, "selling at such prices is wrong, and so is not selling there at all"),
    ({"GOUGINGWRONG"}, "raising the prices of necessities in an emergency is not wrong"),
    ({"SHORTAGES"}, "a ban on price gouging does not lead to worse shortages"),
]}
# The nested cores keep the also lines of the claims they add.
ALSO = {
    frozenset({"SHORTAGES", "LIBERTY", "NONWORSE"}): (SIDE[frozenset({"LIBERTY"})],
                                                       SIDE[frozenset({"NONWORSE"})]),
    frozenset({"SHORTAGEBAR", "LIBERTY", "NONWORSE"}): (SIDE[frozenset({"LIBERTY"})],
                                                         SIDE[frozenset({"NONWORSE"})]),
    frozenset({"GOUGINGBAN", "GOUGINGWRONG", "FEWMORE"}): (SIDE[frozenset({"FEWMORE"})],),
}
REJECTS = {}
# Round 6 symmetry: each «no ban» view also has the versions that reject free transfer or its
# bridge, as the ban views do. Each is a nested core with no source (Zwolinski holds free
# transfer) and a variant (REJECTS of its own extra); Zwolinski's nested core gets its own, so a
# version never joins two names.
for _core in ({"GOUGINGBAN", "GOUGINGWRONG", "FEWMORE"}, {"GOUGINGBAN", "GOUGINGWRONG"},
              {"GOUGINGBAN", "WRONGBAN"}):
    _name = split_label(CORES[frozenset(_core)])[0]
    for _premise in ("LIBERTY", "FREEPRICE"):
        _key = frozenset(_core | {_premise})
        CORES[_key] = _name
        REJECTS[_key] = frozenset({_premise})
        ALSO[_key] = ALSO.get(frozenset(_core), ()) + (SIDE[frozenset({_premise})],)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
