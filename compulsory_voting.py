"""Compulsory voting cluster: whether it is permissible for the government of a
democracy to fine citizens who do not vote in national elections.

Facts and values are separate claims. Whether compulsory voting makes
governments choose policies that serve poor citizens better (Yj) and
whether those who vote only when fined know less about politics (Xy) are
empirical. Values: a moral duty to vote (Wl), equal say (Oy), the harm
principle (Zh) and the competence principle (Ky). «Permissible» and
«wrong» are moral words here: the question is whether such a law is
right, not whether it is legal.

Imports EQUALSAY (atom Oy) and COMPETENCE (atom Ky) from epistocracy, and
HARMPRINCIPLE (atom Zh) from free speech (drug laws and assisted dying
share it). Run: uv run compulsory_voting.py
"""
import epistocracy
import free_speech
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

EQUALSAY = next(a for a in epistocracy.AXIOMS if a.id == "EQUALSAY")
COMPETENCE = next(a for a in epistocracy.AXIOMS if a.id == "COMPETENCE")
HARMPRINCIPLE = next(a for a in free_speech.AXIOMS if a.id == "HARMPRINCIPLE")

ATOMS = atoms("Be", "Wl", "Yj", "Oy", "Zh", "Xy", "Ky")

AXIOMS = [
    Axiom("COMPULSORYVOTING", "It is permissible for the government of a democracy to fine "
          "citizens who do not vote in national elections (compulsory voting).", "Be",
          lambda w: w["Be"],
          sources="Lijphart 1997; denied by Lever 2010"),
    Axiom("DUTYTOVOTE", "Citizens of a democracy have a moral duty to vote in national elections.",
          "Wl", lambda w: w["Wl"],
          sources="Maskivker 2019; denied by Brennan 2011"),
    Axiom("ENFORCEDUTY", "If citizens of a democracy have a moral duty to vote in national "
          "elections, it is permissible for the government to fine citizens who do not vote.",
          "Wl → Be", lambda w: not w["Wl"] or w["Be"],
          proof="lean/AuditPolity.lean: Voting.ENFORCEDUTY"),
    Axiom("TURNOUTPOLICY", "Compulsory voting makes governments choose policies that serve poor "
          "citizens better, because poor citizens then vote as much as rich citizens.", "Yj",
          lambda w: w["Yj"],
          sources="Lijphart 1997; Fowler 2013; criticized by Citrin, Schickler & Sides 2003"),
    EQUALSAY,
    Axiom("EQUALTURNOUT", "If treating citizens as equals needs an equal say for each of them "
          "in political choices, and compulsory voting makes governments choose policies that "
          "serve poor citizens better because poor citizens then vote as much as rich citizens, "
          "it is permissible for the government of a democracy to fine citizens who do not "
          "vote.", "Oy ∧ Yj → Be", lambda w: not (w["Oy"] and w["Yj"]) or w["Be"],
          sources="Lijphart 1997",
          proof="lean/AuditPolity.lean: Voting.EQUALTURNOUT"),
    HARMPRINCIPLE,
    Axiom("NOHARMVOTE", "If the government may limit the liberty of adults only to prevent harm "
          "to others, it is wrong for the government of a democracy to fine citizens who do not "
          "vote: not voting harms no one else.", "Zh → ¬Be",
          lambda w: not w["Zh"] or not w["Be"],
          sources="cf. Lever 2010",
          proof="lean/AuditPolity.lean: Voting.NOHARMVOTE"),
    Axiom("KNOWLESS", "Citizens who would vote only if they were fined for not voting know less "
          "about politics, on average, than citizens who vote freely.", "Xy", lambda w: w["Xy"],
          sources=""),
    COMPETENCE,
    Axiom("COMPETENCEBAR", "If people have a right not to have political power used over them by "
          "those who choose incompetently or dishonestly, and citizens who would vote only if "
          "fined know less about politics than those who vote freely, it is wrong for the "
          "government of a democracy to fine citizens who do not vote: it makes the electorate "
          "less competent.", "Ky ∧ Xy → ¬Be", lambda w: not (w["Ky"] and w["Xy"]) or not w["Be"],
          proof="lean/AuditPolity.lean: Voting.COMPETENCEBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "COMPULSORYVOTING": "it is wrong to fine citizens who do not vote",
    "DUTYTOVOTE": "citizens have no moral duty to vote",
    "ENFORCEDUTY": "a duty to vote may not be enforced by fines",
    "TURNOUTPOLICY": "compulsory voting does not make policies serve poor citizens better",
    "EQUALTURNOUT": "an equal say does not call for fines on those who do not vote",
    "EQUALSAY": "treating citizens as equals does not need an equal say for each",
    "HARMPRINCIPLE": "harm to others is not the only ground for limiting liberty",
    "NOHARMVOTE": "not voting harms others",
    "KNOWLESS": "those who vote only when fined know no less about politics",
    "COMPETENCE": "there is no right against political power used incompetently",
    "COMPETENCEBAR": "a less informed electorate does not make compulsory voting wrong",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Compulsory voting: two answers to the
# harm principle (liberty may be limited for other ends; or not voting harms others).
# Voluntary voting: two answers to the duty to vote (there is none; or the law may not enforce
# it). The answers on policy, equal say and competence are SIDE cores (also lines).
# Sources sit only on the version their authors hold (nested cores lead; RSI round 3): Lijphart
# and Hill hold that compulsory voting does not leave voters less informed (it draws them into
# politics); Brennan doubts that it makes policies serve poor citizens better.
CORES = {frozenset(k): v for k, v in [
    ({"HARMPRINCIPLE", "KNOWLESS"}, "compulsory voting: liberty may be limited for the common "
                                    "good, not only to prevent harm (cf. Lijphart 1997; cf. Hill "
                                    "2014)"),
    ({"HARMPRINCIPLE"}, "compulsory voting: liberty may be limited for the common good, not only "
                        "to prevent harm"),
    ({"NOHARMVOTE", "KNOWLESS"}, "compulsory voting: not voting harms others, since all depend on "
                                 "a government chosen by all (cf. Hill 2014)"),
    ({"NOHARMVOTE"}, "compulsory voting: not voting harms others, since all depend on a "
                     "government chosen by all"),
    ({"COMPULSORYVOTING", "DUTYTOVOTE", "TURNOUTPOLICY"}, "voluntary voting: there is no moral "
                                                          "duty to vote (Brennan 2011)"),
    ({"COMPULSORYVOTING", "DUTYTOVOTE"}, "voluntary voting: there is no moral duty to vote"),
    ({"COMPULSORYVOTING", "ENFORCEDUTY"}, "voluntary voting: there is a duty to vote, but the "
                                          "law may not enforce it with fines"),
    # Round 6 symmetry: versions of the voluntary-voting views whose holders also reject the harm
    # principle (no source).
    ({"COMPULSORYVOTING", "DUTYTOVOTE", "TURNOUTPOLICY", "HARMPRINCIPLE"},
     "voluntary voting: there is no moral duty to vote"),
    ({"COMPULSORYVOTING", "DUTYTOVOTE", "HARMPRINCIPLE"}, "voluntary voting: there is no moral duty "
                                                          "to vote"),
    ({"COMPULSORYVOTING", "ENFORCEDUTY", "HARMPRINCIPLE"}, "voluntary voting: there is a duty to "
                                                           "vote, but the law may not enforce it "
                                                           "with fines"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"TURNOUTPOLICY"}, "compulsory voting does not make policies serve poor citizens better "
                        "(cf. Citrin, Schickler & Sides 2003)"),
    ({"EQUALTURNOUT"}, "an equal say does not call for fines on those who do not vote"),
    ({"EQUALSAY"}, "treating citizens as equals does not need an equal say for each"),
    ({"KNOWLESS"}, "those who vote only when fined know no less about politics"),
    ({"COMPETENCE"}, "there is no right against political power used incompetently"),
    ({"COMPETENCEBAR"}, "a less informed electorate does not make compulsory voting wrong"),
    ({"HARMPRINCIPLE"}, "harm to others is not the only ground for limiting liberty"),
    ({"NOHARMVOTE"}, "not voting harms others"),
    ({"DUTYTOVOTE"}, "citizens have no moral duty to vote"),
]}
# The nested cores keep the also line of the claim they add.
ALSO = {
    frozenset({"HARMPRINCIPLE", "KNOWLESS"}): (SIDE[frozenset({"KNOWLESS"})],),
    frozenset({"NOHARMVOTE", "KNOWLESS"}): (SIDE[frozenset({"KNOWLESS"})],),
    frozenset({"COMPULSORYVOTING", "DUTYTOVOTE", "TURNOUTPOLICY"}): (SIDE[frozenset({"TURNOUTPOLICY"})],),
    frozenset({"COMPULSORYVOTING", "DUTYTOVOTE", "TURNOUTPOLICY", "HARMPRINCIPLE"}):
        (SIDE[frozenset({"TURNOUTPOLICY"})], SIDE[frozenset({"HARMPRINCIPLE"})]),
    frozenset({"COMPULSORYVOTING", "DUTYTOVOTE", "HARMPRINCIPLE"}): (SIDE[frozenset({"HARMPRINCIPLE"})],),
    frozenset({"COMPULSORYVOTING", "ENFORCEDUTY", "HARMPRINCIPLE"}): (SIDE[frozenset({"HARMPRINCIPLE"})],),
}
# Round 6 symmetry: the compulsory-voting views have versions that reject the harm principle; a
# voluntary-voting view keeps it only because keeping it is consistent. Holders who reject it
# (they oppose fines for other reasons) get a variant core each (export.variant_drops).
REJECTS = {frozenset(k): frozenset({"HARMPRINCIPLE"}) for k in [
    {"COMPULSORYVOTING", "DUTYTOVOTE", "HARMPRINCIPLE"},
    {"COMPULSORYVOTING", "ENFORCEDUTY", "HARMPRINCIPLE"},
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
