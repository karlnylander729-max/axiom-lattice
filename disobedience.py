"""Civil disobedience cluster: whether it is sometimes morally permissible for
citizens of a democracy to break a law in protest against a serious injustice,
and on what conditions (openly and accepting the punishment, or also in secret
or while evading punishment). Violence in protest is the next debate
(political_violence); this one asks about breaking a law as such.

Facts and values are separate claims. Whether lawbreaking in protest has ended
injustice sooner than lawful means alone (Jm) and whether it spreads
disrespect for the law (No) are empirical. Values: a duty to obey every law of
a democracy (Ff), that a seriously unjust law gives no duty to obey it (If),
and that lawbreaking in protest ought to be open and accept the punishment
(¬Oh). DUTYTOOBEY states both Ff and ¬If: a duty to obey every law, even an
unjust one, covers seriously unjust laws too (audit N3: a separate link claim
Ff → ¬If would only restate its words). «Permissible» is a moral word here: the question is whether breaking
the law is right, not whether it is legal.

Shares atom Ah (some governments have legitimate authority) with politics: a
duty to obey every law of a democracy is a duty to obey a government, so
philosophical anarchism, which denies any such duty, rejects DUTYTOOBEY.
Run: uv run disobedience.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Qw", "Ff", "Ah", "If", "Jm", "No", "Oh")

AXIOMS = [
    Axiom("DISOBEDIENCE", "It is sometimes morally permissible for citizens of a democracy to break "
          "a law in protest against a serious injustice.", "Qw", lambda w: w["Qw"],
          sources="Thoreau 1849; King 1963; Rawls 1971"),
    Axiom("DUTYTOOBEY", "Citizens of a democracy have a moral duty to obey every one of its laws, "
          "even an unjust law, and so even a seriously unjust law can give them a moral duty to "
          "obey it.", "Ff ∧ ¬If", lambda w: w["Ff"] and not w["If"],
          sources="cf. Plato, Crito 51b; denied by Simmons 1979",
          proof="lean/AuditCivil.lean: Disobey.DUTYTOOBEY"),
    Axiom("OBEYBAR", "If citizens of a democracy have a moral duty to obey every one of its laws, "
          "even an unjust law, it is never morally permissible for them to break a law in protest "
          "against a serious injustice: they ought to work to change it by lawful means instead.",
          "Ff → ¬Qw", lambda w: not w["Ff"] or not w["Qw"],
          sources="cf. Plato, Crito 51b; criticized by King 1963",
          proof="lean/AuditCivil.lean: Disobey.OBEYBAR"),
    Axiom("OBEYAUTHORITY", "If citizens of a democracy have a moral duty to obey every one of its "
          "laws, then some governments have legitimate authority.", "Ff → Ah",
          lambda w: not w["Ff"] or w["Ah"],
          proof="lean/AuditCivil.lean: Disobey.OBEYAUTHORITY"),
    Axiom("UNJUSTLAW", "A seriously unjust law gives no one a moral duty to obey it.", "If",
          lambda w: w["If"],
          sources="King 1963; cf. Aquinas c. 1270"),
    Axiom("UNJUSTBREAK", "If a seriously unjust law gives no one a moral duty to obey it, it is "
          "sometimes morally permissible for citizens of a democracy to break a law in protest "
          "against a serious injustice.", "If → Qw", lambda w: not w["If"] or w["Qw"],
          sources="King 1963",
          proof="lean/AuditCivil.lean: Disobey.UNJUSTBREAK"),
    Axiom("PROTESTWORKS", "Breaking laws in public protest has helped to end some serious "
          "injustices sooner than lawful means alone would have, as with racial "
          "segregation in the United States.", "Jm", lambda w: w["Jm"],
          sources="Morris 1984"),
    Axiom("WORKSPERMIT", "If breaking laws in public protest has helped to end some serious "
          "injustices sooner than lawful means alone would have, it is sometimes "
          "morally permissible for citizens of a democracy to break a law in protest against a "
          "serious injustice.", "Jm → Qw", lambda w: not w["Jm"] or w["Qw"],
          proof="lean/AuditCivil.lean: Disobey.WORKSPERMIT"),
    Axiom("LAWLESSNESS", "When some citizens break laws in protest because they judge them unjust, "
          "others come to break laws they merely dislike, and respect for the law declines.",
          "No", lambda w: w["No"],
          sources=""),
    Axiom("LAWLESSBAR", "If, when some citizens break laws in protest, others come to break laws "
          "they merely dislike and respect for the law declines, it is never morally permissible "
          "for citizens of a democracy to break a law in protest against a serious injustice.",
          "No → ¬Qw", lambda w: not w["No"] or not w["Qw"],
          sources="cf. Plato, Crito 50b",
          proof="lean/AuditCivil.lean: Disobey.LAWLESSBAR"),
    Axiom("FIDELITYTOLAW", "It is never morally permissible for citizens of a democracy to break a "
          "law in secret or while evading punishment, even to resist a serious injustice: those "
          "who break a law in protest ought to do so openly and accept the punishment.", "¬Oh",
          lambda w: not w["Oh"],
          sources="denied by Delmas 2018"),
    Axiom("UNJUSTCOVERT", "If a seriously unjust law gives no one a moral duty to obey it, it is "
          "sometimes morally permissible for citizens of a democracy to break a law in secret or "
          "while evading punishment, to resist a serious injustice, as those who hid people "
          "escaping slavery did.", "If → Oh", lambda w: not w["If"] or w["Oh"],
          sources="Delmas 2018",
          proof="lean/AuditCivil.lean: Disobey.UNJUSTCOVERT"),
]

LINKS = {
    "OBEYAUTHORITY": ("politics", "No view in this debate rejects it. It matters only beside the "
                                  "view that no government has legitimate authority."),
}

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "DISOBEDIENCE": "it is never permissible to break a law in protest in a democracy",
    "DUTYTOOBEY": "there is no duty to obey every law of a democracy, or a seriously unjust law "
                  "gives no duty to obey it",
    "OBEYBAR": "a serious injustice can outweigh a duty to obey the law",
    "OBEYAUTHORITY": "a duty to obey every law of a democracy, though no government has legitimate authority",
    "UNJUSTLAW": "even a seriously unjust law can give a duty to obey it",
    "UNJUSTBREAK": "a law that gives no duty to obey it may still not be broken in protest",
    "PROTESTWORKS": "breaking laws in protest has not ended injustice sooner than lawful means",
    "WORKSPERMIT": "that lawbreaking in protest helps does not make it permissible",
    "LAWLESSNESS": "breaking laws in protest does not spread disrespect for the law",
    "LAWLESSBAR": "harm to respect for the law does not rule out every protest that breaks a law",
    "FIDELITYTOLAW": "breaking a law in secret or evading punishment can be permissible",
    "UNJUSTCOVERT": "lawbreaking ought to be open and accept the punishment, even against an unjust law",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Breaking a law in protest is permissible when
# there is no duty to obey every law, or when a serious injustice outweighs that duty (a duty that,
# by DUTYTOOBEY's own words, covers seriously unjust laws too, so that view drops UNJUSTLAW); the
# uncivil variant also drops FIDELITYTOLAW. Lawful means only drops DISOBEDIENCE; its holders who
# grant that a seriously unjust law gives no duty to obey it also drop DUTYTOOBEY and UNJUSTBREAK,
# and UNJUSTCOVERT or FIDELITYTOLAW (UNJUSTCOVERT is in that core, so the open-lawbreaking line,
# idle on a view that breaks no law, is not shown under it as an also line).
# The answers on open lawbreaking, unjust laws, results and respect for the law are SIDE cores.
# Sources sit only on the versions their authors hold (RSI round 3). King 1963 asks openness and
# acceptance of the penalty of civil disobedience, not a ban on all secret resistance (he would have
# aided Jews in Hitler's Germany): every maximal «no duty» version that keeps UNJUSTLAW holds FIDELITYTOLAW
# or UNJUSTCOVERT, so he sits only on the variant that leaves both open (C6, REJECTS/SUSPENDS below).
# Thoreau 1849 helped a fugitive slave escape and defended John Brown, so «cf. Thoreau» sits beside
# Delmas on uncivil disobedience (he values right over respect for law: LAWLESSBAR). Rawls 1971
# calls civil disobedience a stabilizing device (denies LAWLESSNESS). Delmas 2018 and the Crito
# reject the bridges (LAWLESSBAR; WORKSPERMIT: Socrates weighs no results). A seriously unjust law
# giving a duty to obey it (UNJUSTLAW dropped) is held by none of King, Thoreau or Rawls.
# Rawls 1971 (§§ 55-59) bounds the duty to obey to laws within the limits of injustice, so his
# view only resembles «a duty to obey every law can be outweighed»: cf. (round 4). Headline
# fairness (round 4): WORKSPERMIT comes before PROTESTWORKS in SIDE, so the unsourced
# lawful-means views lead with the version that grants that lawbreaking helped end segregation.
CORES = {frozenset(k): v for k, v in [
    ({"DUTYTOOBEY", "FIDELITYTOLAW", "UNJUSTCOVERT", "LAWLESSNESS"},
     "civil disobedience: there is no duty to obey every law of a democracy (King 1963)"),
    ({"DUTYTOOBEY"}, "civil disobedience: there is no duty to obey every law of a democracy"),
    ({"OBEYBAR", "UNJUSTLAW", "LAWLESSNESS"}, "civil disobedience: a duty to obey every law can be "
                                              "outweighed by a serious injustice (cf. Rawls 1971)"),
    ({"OBEYBAR", "UNJUSTLAW"}, "civil disobedience: a duty to obey every law can be outweighed by "
                               "a serious injustice"),
    ({"DUTYTOOBEY", "FIDELITYTOLAW", "LAWLESSBAR"},
     "uncivil disobedience: a serious injustice may be resisted by breaking a law, even in secret or "
     "while evading punishment (Delmas 2018; cf. Thoreau 1849)"),
    ({"DUTYTOOBEY", "FIDELITYTOLAW"}, "uncivil disobedience: a serious injustice may be resisted "
                                      "by breaking a law, even in secret or while evading "
                                      "punishment"),
    ({"DISOBEDIENCE", "DUTYTOOBEY", "UNJUSTBREAK", "UNJUSTCOVERT"},
     "lawful means only, though a seriously unjust law gives no duty to obey it"),
    ({"DISOBEDIENCE", "DUTYTOOBEY", "UNJUSTBREAK", "FIDELITYTOLAW"},
     "no lawbreaking in protest, though a seriously unjust law may be resisted in secret"),
    ({"DISOBEDIENCE", "UNJUSTLAW", "WORKSPERMIT"}, "lawful means only: in a democracy, a law may "
                                                   "never be broken in protest (cf. Plato, Crito)"),
    ({"DISOBEDIENCE"}, "lawful means only: in a democracy, a law may never be broken in protest"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"UNJUSTCOVERT"}, "lawbreaking ought to be open and accept the punishment, even against an "
                       "unjust law"),
    ({"FIDELITYTOLAW"}, "breaking a law in secret or evading punishment can be permissible"),
    ({"UNJUSTLAW"}, "even a seriously unjust law can give a duty to obey it"),
    ({"UNJUSTBREAK"}, "a law that gives no duty to obey it may still not be broken in protest"),
    ({"WORKSPERMIT"}, "that lawbreaking in protest helps does not make it permissible"),
    ({"PROTESTWORKS"}, "breaking laws in protest has not ended injustice sooner than lawful means"),
    ({"LAWLESSNESS"}, "breaking laws in protest does not spread disrespect for the law"),
    ({"LAWLESSBAR"}, "harm to respect for the law does not rule out every protest that breaks a law"),
]}
# C6 (2026-12-03): King's version leaves both open-lawbreaking claims open. His Letter asks openness and
# acceptance of the penalty of civil disobedience and leaves secret resistance to grave injustice aside, so
# his version is a variant core: the no-duty view that keeps UNJUSTCOVERT, with UNJUSTCOVERT dropped too
# (REJECTS) and both FIDELITYTOLAW and UNJUSTCOVERT suspended (SUSPENDS): neither held nor rejected.
# LAWLESSNESS is in the key so the variant joins only the no-duty view that denies it (King: civil
# disobedience shows «the highest respect for law»), not the lawful-means views (ALSO keeps its line).
REJECTS = {frozenset({"DUTYTOOBEY", "FIDELITYTOLAW", "UNJUSTCOVERT", "LAWLESSNESS"}): frozenset({"UNJUSTCOVERT"})}
SUSPENDS = {frozenset({"DUTYTOOBEY", "FIDELITYTOLAW", "UNJUSTCOVERT", "LAWLESSNESS"}): frozenset({"FIDELITYTOLAW", "UNJUSTCOVERT"})}
# The sourced cores above hold SIDE claims; ALSO keeps their lines under them.
ALSO = {frozenset({"OBEYBAR", "UNJUSTLAW", "LAWLESSNESS"}): (SIDE[frozenset({"LAWLESSNESS"})],),
        frozenset({"DUTYTOOBEY", "FIDELITYTOLAW", "UNJUSTCOVERT", "LAWLESSNESS"}): (SIDE[frozenset({"LAWLESSNESS"})],),
        frozenset({"DUTYTOOBEY", "FIDELITYTOLAW", "LAWLESSBAR"}): (SIDE[frozenset({"LAWLESSBAR"})],),
        frozenset({"DISOBEDIENCE", "UNJUSTLAW", "WORKSPERMIT"}):
            (SIDE[frozenset({"UNJUSTLAW"})], SIDE[frozenset({"WORKSPERMIT"})])}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
