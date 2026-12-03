"""Term and age limits cluster: whether the law of a democracy ought to limit
the number of terms of office one person may serve as president or prime
minister, and whether it ought to bar people over a fixed age from those offices.

Facts and values are separate claims. Whether leaders with no term limit use
their power to stay in office (Xz), whether most people over seventy-five
decline enough to lead a government less well (Yx), and whether term limits make government
worse (Baa) are empirical. Values: the competence principle (Ky) and that only
the voters ought to judge whether a candidate is fit to lead (Bab). Negations
of «ought» are «need not».

Imports COMPETENCE (atom Ky) from experts or voters (compulsory voting imports
it too): a right not to be governed by those who choose incompetently is the
value the age-limit argument needs. Run: uv run term_limits.py
"""
import epistocracy
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

COMPETENCE = next(a for a in epistocracy.AXIOMS if a.id == "COMPETENCE")

ATOMS = atoms("Vu", "Vy", "Xz", "Ky", "Yx", "Baa", "Bab")

AXIOMS = [
    Axiom("TERMLIMITS", "The law of a democracy ought to limit the number of terms of office that "
          "one person may serve as president or prime minister.", "Vu", lambda w: w["Vu"],
          sources=""),
    Axiom("AGELIMIT", "The law of a democracy ought to bar people over a fixed age, such as "
          "seventy-five, from becoming or staying president or prime minister.", "Vy", lambda w: w["Vy"],
          sources=""),
    Axiom("ENTRENCH", "Presidents and prime ministers who face no limit on their number of terms of office "
          "tend to use the power of their office to stay in it, by weakening the elections, courts "
          "and press that could remove them.", "Xz", lambda w: w["Xz"],
          sources="cf. Ginsburg, Melton & Elkins 2011"),
    Axiom("ENTRENCHLIMIT", "If presidents and prime ministers who face no limit on their number of terms of "
          "office tend to use the power of their office to stay in it, the law of a democracy "
          "ought to limit the number of terms of office that one person may serve as president or "
          "prime minister.", "Xz → Vu", lambda w: not w["Xz"] or w["Vu"],
          proof="lean/AuditCivil.lean: Limits.ENTRENCHLIMIT"),
    COMPETENCE,
    Axiom("AGEDECLINE", "Most people over seventy-five think and remember less well than they did "
          "when younger, enough to make them lead a government less well.", "Yx",
          lambda w: w["Yx"],
          sources=""),
    Axiom("DECLINELIMIT", "If people have a right not to have political power used over them by "
          "those who choose incompetently or dishonestly, and most people over seventy-five think "
          "and remember less well than they did when younger, enough to make them lead a government "
          "less well, the law of a democracy ought to bar "
          "people over a fixed age, such as seventy-five, from becoming or staying president or "
          "prime minister.", "Ky ∧ Yx → Vy", lambda w: not (w["Ky"] and w["Yx"]) or w["Vy"],
          proof="lean/AuditCivil.lean: Limits.DECLINELIMIT"),
    Axiom("LEADEREXPERIENCE", "Term limits make government worse, because they force leaders out "
          "when they have the most experience, and leaders in their last term of office have less "
          "reason to serve voters well.", "Baa", lambda w: w["Baa"],
          sources="Hamilton 1788"),
    Axiom("EXPERIENCEBAR", "If term limits make government worse, the law of a democracy need not "
          "limit the number of terms of office that one person may serve as president or prime "
          "minister.", "Baa → ¬Vu", lambda w: not w["Baa"] or not w["Vu"],
          sources="Hamilton 1788",
          proof="lean/AuditCivil.lean: Limits.EXPERIENCEBAR"),
    Axiom("VOTERSJUDGE", "In a democracy, only the voters ought to judge whether a candidate is fit "
          "to lead the government.", "Bab", lambda w: w["Bab"],
          sources=""),
    Axiom("VOTERSTERMBAR", "If only the voters ought to judge whether a candidate is fit to lead the "
          "government, the law of a democracy need not limit the number of terms of office that "
          "one person may serve as president or prime minister: a term limit judges fitness in the voters' "
          "place.", "Bab → ¬Vu", lambda w: not w["Bab"] or not w["Vu"],
          proof="lean/AuditCivil.lean: Limits.VOTERSTERMBAR"),
    Axiom("VOTERSAGEBAR", "If only the voters ought to judge whether a candidate is fit to lead the "
          "government, the law of a democracy need not bar people over a fixed age from becoming "
          "or staying president or prime minister: an age limit judges fitness in the voters' place.",
          "Bab → ¬Vy", lambda w: not w["Bab"] or not w["Vy"],
          proof="lean/AuditCivil.lean: Limits.VOTERSAGEBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "TERMLIMITS": "no limit on the number of terms",
    "AGELIMIT": "no upper age limit",
    "ENTRENCH": "leaders with no term limit do not tend to entrench themselves",
    "ENTRENCHLIMIT": "the risk that leaders entrench themselves does not call for term limits",
    "COMPETENCE": "there is no right against political power used incompetently",
    "AGEDECLINE": "most people over seventy-five do not decline enough to lead a government less well",
    "DECLINELIMIT": "decline with age does not call for an age limit",
    "LEADEREXPERIENCE": "term limits do not make government worse",
    "EXPERIENCEBAR": "term limits are worth what they cost in experience",
    "VOTERSJUDGE": "the voters are not the only judges of who is fit to lead",
    "VOTERSTERMBAR": "a term limit does not judge fitness in the voters' place",
    "VOTERSAGEBAR": "an age limit does not judge fitness in the voters' place",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. A name joins one view on term limits (kept when
# LEADEREXPERIENCE or EXPERIENCEBAR is dropped) and one on an age limit (kept when VOTERSJUDGE or
# VOTERSAGEBAR is dropped). The answers on entrenchment, decline and competence are SIDE cores.
# Jefferson 1787 (to Madison, 20 December) wants rotation in office and never grants that it
# costs good government: cf. on the LEADEREXPERIENCE view, not on EXPERIENCEBAR (RSI round 3).
# Headline fairness (round 4): the term-limits view shown first is the one that grants the cost
# in experience (EXPERIENCEBAR), since studies of term-limited legislatures find that cost
# and modern defenders of executive term limits weigh it against entrenchment.
CORES = {frozenset(k): v for k, v in [
    ({"EXPERIENCEBAR"}, "term limits: worth what they cost in experience"),
    ({"LEADEREXPERIENCE"}, "term limits: they do not make government worse (cf. Jefferson 1787)"),
    ({"TERMLIMITS"}, "no term limits (Hamilton 1788)"),
    ({"VOTERSJUDGE"}, "an age limit: the voters are not the only judges of who is fit to lead"),
    ({"VOTERSAGEBAR"}, "an age limit, though the voters judge who is fit to lead"),
    ({"AGELIMIT"}, "no age limit"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"ENTRENCH"}, "leaders with no term limit do not tend to entrench themselves"),
    ({"ENTRENCHLIMIT"}, "the risk that leaders entrench themselves does not call for term limits"),
    ({"VOTERSTERMBAR"}, "a term limit does not judge fitness in the voters' place"),
    ({"COMPETENCE"}, "there is no right against political power used incompetently"),
    ({"AGEDECLINE"}, "most people over seventy-five do not decline enough to lead a government less well"),
    ({"DECLINELIMIT"}, "decline with age does not call for an age limit"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
