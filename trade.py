"""Free trade and protection cluster: jobs lost to imports, special weight for
citizens, young industries, the gains from trade, and a right to buy from
anyone.

Facts and values are separate claims: whether imports cost many workers
their jobs for good (Jy), whether new industries need shelter to grow (En)
and whether free trade makes a country richer as a whole (Oz) are
empirical; CITIZENSFIRST, FREEEXCHANGE and the bridges carry the values.
Defence is outside the claims: protection is defined as shelter for reasons
other than national defence.

Imports CITIZENSFIRST (atom Je) from immigration: the special weight for
citizens that WAGEBRIDGE uses against immigration is the one JOBSBRIDGE uses
against imports. Run: uv run trade.py
"""
import immigration
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster, split_label

CITIZENSFIRST = next(a for a in immigration.AXIOMS if a.id == "CITIZENSFIRST")

ATOMS = atoms("Zz", "Je", "Jy", "En", "Oz", "Zj")

AXIOMS = [
    Axiom("PROTECTION", "A country ought to give some of its industries protection from foreign "
          "competition.", "Zz", lambda w: w["Zz"],
          sources="Hamilton 1791; List 1841"),
    CITIZENSFIRST,
    Axiom("TRADEJOBS", "Imports from countries where wages are low cost many workers their jobs, "
          "and many of those workers never find work as good again.", "Jy", lambda w: w["Jy"],
          sources="Autor, Dorn & Hanson 2013"),
    Axiom("JOBSBRIDGE", "If a country ought to give more weight to its own citizens' interests than "
          "to foreigners' interests, and imports from countries where wages are low cost many "
          "workers their jobs for good, the country ought to give some of its industries "
          "protection from foreign competition.", "Je ∧ Jy → Zz",
          lambda w: not (w["Je"] and w["Jy"]) or w["Zz"],
          sources="Lighthizer 2023",
          proof="lean/AuditEcon.lean: Trade.JOBSBRIDGE"),
    Axiom("INFANTINDUSTRY", "Some new industries can grow strong enough to compete with foreign "
          "rivals only if they are protected from foreign competition for a time.", "En",
          lambda w: w["En"],
          sources="List 1841; Chang 2002; criticized by Krueger & Tuncer 1982"),
    Axiom("INFANTBRIDGE", "If some new industries can grow strong enough to compete only if they are "
          "protected from foreign competition for a time, a country ought to give some of its "
          "industries protection from foreign competition.", "En → Zz",
          lambda w: not w["En"] or w["Zz"],
          sources="Hamilton 1791; List 1841",
          proof="lean/AuditEcon.lean: Trade.INFANTBRIDGE"),
    Axiom("TRADEGAINS", "Free trade makes each country that takes part in it richer as a whole, even "
          "though some of its people lose.", "Oz", lambda w: w["Oz"],
          sources="Ricardo 1817; Krugman 1993"),
    Axiom("GAINSBRIDGE", "If free trade makes each country that takes part in it richer as a whole, "
          "a country ought not give any of its industries protection from foreign competition: its "
          "gains can pay to help those who lose.", "Oz → ¬Zz",
          lambda w: not w["Oz"] or not w["Zz"],
          sources="Bhagwati 2002; criticized by Rodrik 2011",
          proof="lean/AuditEcon.lean: Trade.GAINSBRIDGE"),
    Axiom("FREEEXCHANGE", "People have a right to buy goods from whoever they choose, wherever the "
          "seller lives.", "Zj", lambda w: w["Zj"],
          sources="cf. Friedman 1962"),
    Axiom("EXCHANGEBRIDGE", "If people have a right to buy goods from whoever they choose, wherever "
          "the seller lives, a country ought not give any of its industries protection from "
          "foreign competition.", "Zj → ¬Zz", lambda w: not w["Zj"] or not w["Zz"],
          proof="lean/AuditEcon.lean: Trade.EXCHANGEBRIDGE"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "PROTECTION": "no industry ought to get protection from foreign competition, except for defence",
    "CITIZENSFIRST": "citizens' interests count no more than foreigners'",
    "TRADEJOBS": "imports from low-wage countries do not cost many workers their jobs for good",
    "JOBSBRIDGE": "jobs lost to imports do not justify protection",
    "INFANTINDUSTRY": "new industries do not need protection to grow strong",
    "INFANTBRIDGE": "young industries that need protection ought not get it",
    "TRADEGAINS": "free trade does not make every country that takes part richer",
    "GAINSBRIDGE": "a richer country as a whole does not rule out protection",
    "FREEEXCHANGE": "there is no right to buy from whoever one chooses abroad",
    "EXCHANGEBRIDGE": "a right to buy from abroad may be limited by protection",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Free trade: one view, with the answers to
# the jobs and young-industry arguments as also lines. Its sources sit only on the version that
# grants the facts and the special weight for citizens and rejects the two bridges (Ricardo argues
# from national gain; the classical line grants young industries in theory and denies the
# policy), so they are not shown under the versions that deny those claims. Protection: two
# answers to the gains from trade (the gains are not general; or they do not settle the question).
CORES = {frozenset(k): v for k, v in [
    ({"PROTECTION", "JOBSBRIDGE", "INFANTBRIDGE"}, "free trade: no industry ought to get protection "
                                                   "from foreign competition, except for defence "
                                                   "(Ricardo 1817; Bhagwati 2002)"),
    ({"PROTECTION"}, "free trade: no industry ought to get protection from foreign competition, "
                     "except for defence"),
    ({"TRADEGAINS"}, "protection: free trade does not make every country that takes part "
                     "richer (Chang 2002)"),
    ({"GAINSBRIDGE"}, "protection: a richer country as a whole does not justify the losses of "
                      "some (Rodrik 2011; cf. Lighthizer 2023)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"CITIZENSFIRST"}, "citizens' interests count no more than foreigners' (cf. Goodin 1988)"),
    ({"TRADEJOBS"}, "imports from low-wage countries do not cost many workers their jobs for good"),
    ({"JOBSBRIDGE"}, "jobs lost to imports do not justify protection"),
    ({"INFANTINDUSTRY"}, "new industries do not need protection to grow strong (cf. Krueger & "
                         "Tuncer 1982)"),
    ({"INFANTBRIDGE"}, "young industries that need protection ought not get it"),
    ({"FREEEXCHANGE"}, "there is no right to buy from whoever one chooses abroad"),
    ({"EXCHANGEBRIDGE"}, "a right to buy from abroad may be limited by protection"),
]}
ALSO, REJECTS = {}, {}
# Round 6 symmetry: free trade also has the versions that reject the right to buy from abroad or
# its bridge, as the protection views do (most free traders argue from gains, not a right). Each
# is a nested core with no source and a variant (REJECTS of its own extra); the Ricardo core gets
# its own, so a version never joins two names.
for _core in ({"PROTECTION", "JOBSBRIDGE", "INFANTBRIDGE"}, {"PROTECTION"}):
    _name = split_label(CORES[frozenset(_core)])[0]
    for _premise in ("FREEEXCHANGE", "EXCHANGEBRIDGE"):
        _key = frozenset(_core | {_premise})
        CORES[_key] = _name
        REJECTS[_key] = frozenset({_premise})
        ALSO[_key] = (SIDE[frozenset({_premise})],)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
