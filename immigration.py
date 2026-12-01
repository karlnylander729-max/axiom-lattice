"""Immigration cluster: the right to exclude, freedom of movement, the luck
of birth, self-determination and culture, special duties to citizens and
the effect of immigration on the poorest citizens, and self-ownership.
Refugees fall outside the claims (see NOTES).

Imports SELFOWNERSHIP (atom Ow) from self-ownership (capitalism and drug
laws share it). Run: uv run immigration.py
"""
import selfownership
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

SELFOWNERSHIP = next(a for a in selfownership.AXIOMS if a.id == "SELFOWNERSHIP")

ATOMS = atoms("Ja", "Jb", "Jg", "Jd", "Je", "Jf", "Ow")

AXIOMS = [
    Axiom("RIGHTTOEXCLUDE", "A country may refuse to let in peaceful foreigners who are not "
          "fleeing persecution (the right to exclude).", "Ja", lambda w: w["Ja"],
          sources="Walzer 1983; Wellman 2008; Miller 2016"),
    Axiom("MOVEWITHIN", "Freedom to move to and live in any part of one's own country is a human "
          "right.", "Jb", lambda w: w["Jb"]),
    Axiom("CANTILEVER", "If freedom to move to any part of one's own country is a human right, a "
          "country may not refuse to let in peaceful foreigners who are not fleeing persecution: the "
          "reasons for free movement hold across borders too.", "Jb → ¬Ja",
          lambda w: not w["Jb"] or not w["Ja"],
          sources="Carens 2013",
          proof="lean/AuditLiberty.lean: Borders.CANTILEVER"),
    Axiom("BIRTHLUCK", "No one deserves the advantages of being born in a rich country.", "Jg",
          lambda w: w["Jg"],
          sources="Carens 1987; Shachar 2009"),
    Axiom("BIRTHRIGHT", "If no one deserves the advantages of being born in a rich country, a "
          "country may not refuse to let in peaceful foreigners who are not fleeing persecution: "
          "refusing them keeps advantages no one deserves.", "Jg → ¬Ja",
          lambda w: not w["Jg"] or not w["Ja"],
          sources="Carens 1987",
          proof="lean/AuditLiberty.lean: Borders.BIRTHRIGHT"),
    Axiom("SELFDETERMINATION", "A people has a right to govern itself, including a right to "
          "choose who joins it and to keep its shared culture.", "Jd", lambda w: w["Jd"],
          sources="Walzer 1983; Wellman 2008; Miller 2016"),
    Axiom("SELFDETEXCLUDE", "If a people has a right to choose who joins it, a country may refuse "
          "to let in peaceful foreigners who are not fleeing persecution.", "Jd → Ja",
          lambda w: not w["Jd"] or w["Ja"],
          sources="Wellman 2008",
          proof="lean/AuditLiberty.lean: Borders.SELFDETEXCLUDE"),
    Axiom("CITIZENSFIRST", "A country ought to give more weight to the interests of its own "
          "citizens than to the interests of foreigners.", "Je", lambda w: w["Je"],
          sources="Miller 1995; Macedo 2007"),
    Axiom("WAGES", "Immigration in large numbers makes the lowest-paid citizens worse off, through "
          "lower wages and more competition for housing and public services.", "Jf",
          lambda w: w["Jf"],
          sources="Borjas 2016"),
    Axiom("WAGEBRIDGE", "If a country ought to put its own citizens' interests first, and "
          "immigration in large numbers makes the lowest-paid citizens worse off, the country may "
          "refuse to let in peaceful foreigners who are not fleeing persecution.", "Je ∧ Jf → Ja",
          lambda w: not (w["Je"] and w["Jf"]) or w["Ja"],
          sources="Macedo 2007",
          proof="lean/AuditLiberty.lean: Borders.WAGEBRIDGE"),
    SELFOWNERSHIP,
    Axiom("OWNLABOUR", "If each person completely owns their own labour, a country may not refuse "
          "to let in peaceful foreigners who are not fleeing persecution: it may not stop them from "
          "working for, or renting from, citizens who agree.", "Ow → ¬Ja",
          lambda w: not w["Ow"] or not w["Ja"],
          sources="cf. Kukathas 2021",
          proof="lean/AuditLiberty.lean: Borders.OWNLABOUR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "RIGHTTOEXCLUDE": "a country may not refuse to let in peaceful foreigners",
    "MOVEWITHIN": "free movement within a country is not a human right",
    "CANTILEVER": "free movement within a country does not extend across borders",
    "BIRTHLUCK": "the advantages of birth in a rich country can be deserved",
    "BIRTHRIGHT": "undeserved advantages of birth may still be kept",
    "SELFDETERMINATION": "a people has no right to choose who joins it",
    "SELFDETEXCLUDE": "choosing members does not need refusing to let people in",
    "CITIZENSFIRST": "citizens' interests count no more than foreigners'",
    "WAGES": "immigration does not make the lowest-paid citizens worse off",
    "WAGEBRIDGE": "losses to some citizens do not justify refusing to let people in",
    "SELFOWNERSHIP": "no one completely owns their own labour",
    "OWNLABOUR": "self-owners may still refuse to let people in together",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. The other answers (self-determination, the poorest citizens,
# birth luck, self-ownership) are SIDE cores (an also line).
CORES = {frozenset(k): v for k, v in [
    ({"RIGHTTOEXCLUDE"}, "open borders: a country may not refuse to let in peaceful foreigners "
                         "(Carens 1987; Huemer 2010; Kukathas 2021)"),
    ({"CANTILEVER"}, "the right to exclude: a country may control who comes in, and free movement "
                     "within a country does not extend across borders (Walzer 1983; Wellman 2008; "
                     "Miller 2016)"),
    ({"MOVEWITHIN"}, "the right to exclude, with no human right to move within a country"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"SELFDETERMINATION"}, "a people has no right to choose who joins it"),
    ({"SELFDETEXCLUDE"}, "choosing members does not need refusing to let people in"),
    ({"CITIZENSFIRST"}, "citizens' interests count no more than foreigners'"),
    ({"WAGES"}, "immigration does not make the lowest-paid citizens worse off (cf. Card 1990)"),
    ({"WAGEBRIDGE"}, "losses to some citizens do not justify refusing to let people in"),
    ({"BIRTHLUCK"}, "the advantages of birth in a rich country can be deserved"),
    ({"BIRTHRIGHT"}, "undeserved advantages of birth may still be kept"),
    ({"SELFOWNERSHIP"}, "no one completely owns their own labour"),
    ({"OWNLABOUR"}, "self-owners may still refuse to let people in together"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
