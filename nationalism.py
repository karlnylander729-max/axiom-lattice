"""Nationalism and globalism cluster: two questions. Ought each country to
keep the final say over its own laws, rather than be bound by a
supranational body (national sovereignty)? And ought a country to give
more weight to its own citizens' interests than to foreigners'
(CITIZENSFIRST)? Borders and trade are not asked here: immigration and
free trade ask them.

Facts and values are separate claims. Whether people pay to help one
another and trust one another mainly when they share a national identity
(Zq) and whether some great dangers can be overcome only by a supranational
body (Zu) are empirical. Values: a people's right to govern itself (Eaa),
constitutive attachments (Cm) and the equal moral worth of every person
(Zy).

Self-government is its own claim here (Eaa), not immigration's
SELFDETERMINATION (Jd), which also gives a right to choose who joins and to
keep a culture: a democratic cosmopolitan can grant self-government and
deny the right to exclude. Imports CITIZENSFIRST (atom Je; immigration and
trade share it) from immigration, and CONSTITUTIVE (atom Cm) from
communitarianism. Run: uv run nationalism.py
"""
import communitarianism
import immigration
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

CITIZENSFIRST = next(a for a in immigration.AXIOMS if a.id == "CITIZENSFIRST")
CONSTITUTIVE = next(a for a in communitarianism.AXIOMS if a.id == "CONSTITUTIVE")

ATOMS = atoms("Zm", "Eaa", "Zq", "Zu", "Je", "Cm", "Zy")

AXIOMS = [
    Axiom("SOVEREIGNTY", "Each country ought to keep the final say over its own laws, and not be "
          "bound by laws made by a supranational body (national sovereignty).", "Zm",
          lambda w: w["Zm"],
          sources="Hazony 2018"),
    Axiom("SELFGOVERNMENT", "A people has a right to govern itself.", "Eaa", lambda w: w["Eaa"],
          sources="Miller 1995"),
    Axiom("SELFRULE", "If a people has a right to govern itself, each country ought to keep the "
          "final say over its own laws: a people bound by laws made by a supranational body does "
          "not govern itself.", "Eaa → Zm", lambda w: not w["Eaa"] or w["Zm"],
          sources="cf. Miller 1995",
          proof="lean/AuditPolity.lean: Nations.SELFRULE"),
    Axiom("SOLIDARITY", "People are willing to pay taxes to help those in need, and to trust one "
          "another, mainly when they share a national identity.", "Zq", lambda w: w["Zq"],
          sources="Miller 1995; criticized by Banting & Kymlicka 2006"),
    Axiom("SOLIDARITYRULE", "If people are willing to pay taxes to help those in need, and to trust "
          "one another, mainly when they share a national identity, each country ought to keep "
          "the final say over its own laws: help for those in need rests on the nation.",
          "Zq → Zm", lambda w: not w["Zq"] or w["Zm"],
          sources="cf. Miller 1995",
          proof="lean/AuditPolity.lean: Nations.SOLIDARITYRULE"),
    Axiom("GLOBALDANGERS", "Some great dangers, such as climate change, pandemics and nuclear war, "
          "can be overcome only if countries are bound by laws made by a supranational body.",
          "Zu", lambda w: w["Zu"],
          sources="cf. Held 1995"),
    Axiom("GLOBALRULE", "If some great dangers can be overcome only if countries are bound by laws "
          "made by a supranational body, it is not the case that each country ought to keep the "
          "final say over its own laws.", "Zu → ¬Zm", lambda w: not w["Zu"] or not w["Zm"],
          sources="Held 1995",
          proof="lean/AuditPolity.lean: Nations.GLOBALRULE"),
    CITIZENSFIRST,
    CONSTITUTIVE,
    Axiom("ATTACHMENTDUTY", "If some of a person's attachments, e.g. to family, community or "
          "nation, partly make up who the person is, so that the person cannot stand back from them "
          "and revise them, a country ought to give more weight to the interests of its own "
          "citizens than to the interests of foreigners.", "Cm → Je",
          lambda w: not w["Cm"] or w["Je"],
          sources="MacIntyre 1984",
          proof="lean/AuditPolity.lean: Nations.ATTACHMENTDUTY"),
    Axiom("EQUALWORTH", "Every person has equal moral worth, whatever country they belong to "
          "(moral cosmopolitanism).", "Zy", lambda w: w["Zy"],
          sources="Beitz 1979; Pogge 1992; Nussbaum 1994"),
    Axiom("EQUALWORTHBAR", "If every person has equal moral worth, whatever country they "
          "belong to, it is not the case that a country ought to give more weight to the "
          "interests of its own citizens than to the interests of foreigners.", "Zy → ¬Je",
          lambda w: not w["Zy"] or not w["Je"],
          sources="Nussbaum 1994; criticized by Goodin 1988",
          proof="lean/AuditPolity.lean: Nations.EQUALWORTHBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "SOVEREIGNTY": "a country need not keep the final say over all its laws",
    "SELFGOVERNMENT": "a people as such has no right to govern itself",
    "SELFRULE": "a people that governs itself may share the making of its laws with other countries",
    "SOLIDARITY": "help and trust among people do not rest mainly on a national identity",
    "SOLIDARITYRULE": "help and trust within a nation do not need its final say over its laws",
    "GLOBALDANGERS": "great dangers can be overcome without a supranational body",
    "GLOBALRULE": "great dangers do not justify giving up the final say over a country's laws",
    "CITIZENSFIRST": "citizens' interests count no more than foreigners'",
    "CONSTITUTIVE": "a person can stand back from any attachment and revise it",
    "ATTACHMENTDUTY": "attachments to a nation do not give a country a duty to put its citizens first",
    "EQUALWORTH": "a person's moral worth can depend on the country they belong to",
    "EQUALWORTHBAR": "equal worth is consistent with a duty to put a country's own citizens first",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. A name joins one view on sovereignty and
# one on citizens first (the two halves share no claim). Sovereignty: two answers to the
# argument from great dangers; against it, the answer to self-rule. Citizens first: two
# answers to equal worth; against it, the answer to constitutive attachments. The other
# answers are SIDE cores (also lines). Held 1995 sits only on the shared-sovereignty version
# he holds (a nested core; RSI round 3): a people has a right to govern itself, which it may
# share with others, and help and trust need not rest on a national identity.
CORES = {frozenset(k): v for k, v in [
    ({"GLOBALDANGERS"}, "national sovereignty: great dangers can be overcome by agreements among "
                        "free countries, without a supranational body (Hazony 2018; cf. Kant "
                        "1795)"),
    ({"GLOBALRULE"}, "national sovereignty, even against great dangers: a people's rule over "
                     "itself comes first"),
    ({"SOVEREIGNTY", "SELFRULE", "SOLIDARITY"}, "shared sovereignty: a country need not keep the "
                                                "final say over all its laws (see Held 1995)"),
    ({"SOVEREIGNTY"}, "shared sovereignty: a country need not keep the final say over all its "
                      "laws"),
    ({"EQUALWORTH"}, "patriotism as a rival morality: one's own nation comes first, and there is "
                     "no impartial standpoint from which every person counts the same (see "
                     "MacIntyre 1984)"),
    ({"EQUALWORTHBAR"}, "priority for citizens within equal worth: every person has equal moral "
                        "worth, and a country ought still to put its own citizens first (Miller "
                        "1995; Tamir 1993; cf. Goodin 1988)"),
    ({"CITIZENSFIRST", "ATTACHMENTDUTY"}, "cosmopolitanism: citizens' interests count no more "
                                          "than foreigners', even if some attachments are part of "
                                          "who people are (see Nussbaum 1994)"),
    ({"CITIZENSFIRST", "CONSTITUTIVE"}, "cosmopolitanism: citizens' interests count no more than "
                                        "foreigners', and a person can stand back from any "
                                        "attachment and revise it"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"SELFGOVERNMENT"}, "a people as such has no right to govern itself"),
    ({"SELFRULE"}, "a people that governs itself may share the making of its laws with other "
                   "countries"),
    ({"SOLIDARITY"}, "help and trust among people do not rest mainly on a national identity "
                     "(Banting & Kymlicka 2006)"),
    ({"SOLIDARITYRULE"}, "help and trust within a nation do not need its final say over its laws"),
    ({"GLOBALDANGERS"}, "great dangers can be overcome without a supranational body"),
    ({"CONSTITUTIVE"}, "a person can stand back from any attachment and revise it"),
    ({"ATTACHMENTDUTY"}, "attachments to a nation do not give a country a duty to put its "
                         "citizens first"),
    ({"EQUALWORTH"}, "a person's moral worth can depend on the country they belong to"),
]}
# The nested core keeps the also lines of the claims it adds.
ALSO = {frozenset({"SOVEREIGNTY", "SELFRULE", "SOLIDARITY"}): (SIDE[frozenset({"SELFRULE"})],
                                                              SIDE[frozenset({"SOLIDARITY"})])}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
