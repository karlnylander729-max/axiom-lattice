"""Experts or voters cluster (epistocracy against democracy): whether, on some
political questions, the final choice ought to rest with those who know
most about them rather than with all citizens equally.

Facts and values are separate claims. Whether most voters know too little
to judge which policies serve their aims (Jx), whether those who know most
would choose better policies (Np) and whether a test of political
knowledge would favour the richer and more educated (Qo, the demographic
objection) are empirical. Values: the competence principle (Ky), that
only the policies a way of sharing power leads to give it value (Op), and
that treating citizens as equals needs an equal say for each (Oy).

Shares atoms Ky (the competence principle) and Oy (equal say) with
compulsory voting. Run: uv run epistocracy.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Me", "Ky", "Jx", "Np", "Op", "Oy", "Qo")

AXIOMS = [
    Axiom("EPISTOCRACY", "On some political questions, the final choice ought to rest with those "
          "who know most about them, not with all citizens equally.", "Me",
          lambda w: w["Me"],
          sources="Brennan 2016"),
    Axiom("COMPETENCE", "People have a right not to have political power used over them by those "
          "who choose incompetently or dishonestly (the competence principle).", "Ky",
          lambda w: w["Ky"],
          sources="Brennan 2011; Brennan 2016"),
    Axiom("IGNORANCE", "Most citizens who vote know so little about politics that they cannot "
          "judge well which policies would serve even their own aims.", "Jx", lambda w: w["Jx"],
          sources="Converse 1964; Somin 2013; criticized by Lupia 1994"),
    Axiom("COMPETENCERULE", "If people have a right not to have political power used over them by "
          "those who choose incompetently or dishonestly, and most citizens who vote know so little "
          "about politics that they cannot judge well which policies would serve even their own "
          "aims, then on some political questions the final "
          "choice ought to rest with those who know most about them.", "Ky ∧ Jx → Me",
          lambda w: not (w["Ky"] and w["Jx"]) or w["Me"],
          sources="Brennan 2016",
          proof="lean/AuditPolity.lean: Experts.COMPETENCERULE"),
    Axiom("BETTERPOLICY", "On some political questions, those who know most about them would "
          "choose policies that serve citizens better than the policies chosen by a vote in which "
          "all citizens count equally.", "Np", lambda w: w["Np"],
          sources="Caplan 2007; Brennan 2016; denied by Landemore 2012"),
    Axiom("RESULTSONLY", "The right way to share political power is whatever way leads to the best "
          "policies for those governed: equal votes have no value in themselves.", "Op",
          lambda w: w["Op"],
          sources="Arneson 2003; Brennan 2016; criticized by Christiano 2008"),
    Axiom("RESULTSRULE", "If the right way to share political power is whatever way leads to the "
          "best policies, and on some questions those who know most would choose better policies "
          "than all citizens voting equally, then on those questions the final choice ought to "
          "rest with those who know most.", "Op ∧ Np → Me",
          lambda w: not (w["Op"] and w["Np"]) or w["Me"],
          sources="Brennan 2016",
          proof="lean/AuditPolity.lean: Experts.RESULTSRULE"),
    Axiom("EQUALSAY", "Treating citizens as equals needs an equal say for each of them in "
          "political choices.", "Oy", lambda w: w["Oy"],
          sources="Waldron 1999; Christiano 2008"),
    Axiom("EQUALSAYBAR", "If treating citizens as equals needs an equal say for each of them in "
          "political choices, then on no political question ought the final choice to rest with "
          "those who know most rather than with all citizens equally.", "Oy → ¬Me",
          lambda w: not w["Oy"] or not w["Me"],
          sources="Christiano 2008",
          proof="lean/AuditPolity.lean: Experts.EQUALSAYBAR"),
    Axiom("DEMOGRAPHIC", "Any test of political knowledge would give more power to groups that are "
          "already richer and more educated, and their choices would favour their own interests and "
          "views over those of others.",
          "Qo", lambda w: w["Qo"],
          sources="Estlund 2008; criticized by Brennan 2016"),
    Axiom("DEMOGRAPHICBAR", "If any test of political knowledge would give more power to groups "
          "that are already richer and more educated, whose choices would favour their own "
          "interests and views over those of others, then on no political question ought the "
          "final choice to rest with those who know most rather than with all citizens "
          "equally.", "Qo → ¬Me",
          lambda w: not w["Qo"] or not w["Me"],
          sources="Estlund 2008",
          proof="lean/AuditPolity.lean: Experts.DEMOGRAPHICBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "EPISTOCRACY": "no political question ought to be left to those who know most",
    "COMPETENCE": "there is no right against political power used incompetently",
    "IGNORANCE": "most citizens who vote know enough to judge which policies serve their aims",
    "COMPETENCERULE": "an ill-informed electorate does not justify leaving questions to those who know most",
    "BETTERPOLICY": "those who know most would not choose better policies than all citizens voting equally",
    "RESULTSONLY": "equal votes have value in themselves",
    "RESULTSRULE": "better policies do not justify leaving questions to those who know most",
    "EQUALSAY": "treating citizens as equals does not need an equal say for each",
    "EQUALSAYBAR": "equal citizens may leave some questions to those who know most",
    "DEMOGRAPHIC": "a test of political knowledge need not favour the richer and more educated, or "
                   "their choices would not favour their own interests and views",
    "DEMOGRAPHICBAR": "a test that favours the richer and more educated does not rule out leaving questions to those who know most",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Epistocracy: two answers to the argument
# from equal say (it is not needed; or equal citizens may delegate). Democracy: three answers
# to the argument from better policies. The other answers are SIDE cores (also lines).
# Sources sit only on the version their authors hold (nested cores lead; RSI round 3): Brennan
# and Mill deny that the knowers would rule for their own group (DEMOGRAPHIC); the democrats
# grant that most voters know little and hold a right to competent rule, and deny that an
# ill-informed electorate calls for expert rule (they reject COMPETENCERULE).
CORES = {frozenset(k): v for k, v in [
    ({"EQUALSAY", "DEMOGRAPHIC"}, "epistocracy: treating citizens as equals does not need an "
                                  "equal say for each (Brennan 2016; Mill 1861; cf. Plato, "
                                  "Republic VI)"),
    ({"EQUALSAY"}, "epistocracy: treating citizens as equals does not need an equal say for each"),
    ({"EQUALSAYBAR"}, "expert rule within democracy: equal citizens may leave some questions to "
                      "those who know most"),
    ({"EPISTOCRACY", "BETTERPOLICY", "COMPETENCERULE"}, "democracy: all citizens voting equally "
                                                        "choose at least as well as those who "
                                                        "know most (Landemore 2012)"),
    ({"EPISTOCRACY", "BETTERPOLICY"}, "democracy: all citizens voting equally choose at least as "
                                      "well as those who know most"),
    ({"EPISTOCRACY", "RESULTSONLY", "COMPETENCERULE"}, "democracy: an equal say has value in "
                                                       "itself, whatever policies it leads to "
                                                       "(Christiano 2008)"),
    ({"EPISTOCRACY", "RESULTSONLY"}, "democracy: an equal say has value in itself, whatever "
                                     "policies it leads to"),
    ({"EPISTOCRACY", "RESULTSRULE", "COMPETENCERULE"}, "democracy: better policies do not justify "
                                                       "unequal political power (see Estlund "
                                                       "2008)"),
    ({"EPISTOCRACY", "RESULTSRULE"}, "democracy: better policies do not justify unequal political "
                                     "power"),
]}
# Round 5 «Holders also reject»: Estlund 2008 rejects the view that the right way to share power
# is whatever leads to the best policies (the expert/boss fallacy; the qualified acceptability
# requirement), so his view also rejects RESULTSONLY.
REJECTS = {frozenset({"EPISTOCRACY", "RESULTSRULE", "COMPETENCERULE"}): frozenset({"RESULTSONLY"})}
SIDE = {frozenset(k): v for k, v in [
    ({"COMPETENCE"}, "there is no right against political power used incompetently"),
    ({"IGNORANCE"}, "most citizens who vote know enough to judge which policies serve their aims "
                    "(Lupia 1994)"),
    ({"COMPETENCERULE"}, "an ill-informed electorate does not justify leaving questions to those "
                         "who know most"),
    ({"BETTERPOLICY"}, "those who know most would not choose better policies than all citizens "
                       "voting equally"),
    ({"RESULTSONLY"}, "equal votes have value in themselves"),
    ({"RESULTSRULE"}, "better policies do not justify leaving questions to those who know most"),
    ({"EQUALSAY"}, "treating citizens as equals does not need an equal say for each"),
    ({"DEMOGRAPHIC"}, "a test of political knowledge need not favour the richer and more educated, "
                      "or their choices would not favour their own interests and views"),
    ({"DEMOGRAPHICBAR"}, "a test that favours the richer and more educated does not rule out "
                         "leaving questions to those who know most"),
]}
# The nested cores keep the also line of the claim they add.
ALSO = {
    frozenset({"EQUALSAY", "DEMOGRAPHIC"}): (SIDE[frozenset({"DEMOGRAPHIC"})],),
    frozenset({"EPISTOCRACY", "BETTERPOLICY", "COMPETENCERULE"}): (SIDE[frozenset({"COMPETENCERULE"})],),
    frozenset({"EPISTOCRACY", "RESULTSONLY", "COMPETENCERULE"}): (SIDE[frozenset({"COMPETENCERULE"})],),
    frozenset({"EPISTOCRACY", "RESULTSRULE", "COMPETENCERULE"}): (SIDE[frozenset({"COMPETENCERULE"})],),
}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
