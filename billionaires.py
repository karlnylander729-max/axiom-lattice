"""Billionaires and desert cluster: market desert, how great fortunes are made,
luck, and desert for effort.

Facts and values are separate claims: whether most billion-dollar fortunes
were built by selling what people choose to buy (Zl) and whether most of the
gap between a billionaire and others who worked as hard comes from luck (Le)
are empirical; desert for market income, for effort only, and none for luck
are values, and the bridges say what follows.

Imports MERIT (atom Dd: people deserve their market income) from distributive
justice. Run: uv run billionaires.py
"""
import justice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

MERIT = next(a for a in justice.AXIOMS if a.id == "MERIT")

ATOMS = atoms("Az", "Dd", "Zl", "Le", "Lz", "Ej")

AXIOMS = [
    Axiom("BILLIONDESERVED", "Some people deserve to own a billion dollars or more.", "Az",
          lambda w: w["Az"]),
    MERIT,
    Axiom("BUILTFORTUNES", "Most of those who own a billion dollars or more gained it by building firms "
          "that sell goods or services people choose to buy, not by inheritance, monopoly power or "
          "favours from government.", "Zl", lambda w: w["Zl"],
          sources="Kaplan & Rauh 2013; criticized by Stiglitz 2012"),
    Axiom("EARNEDFORTUNE", "If people deserve their market income, and most of those who own a "
          "billion dollars or more gained it by building firms that sell what people choose to buy, "
          "then some people deserve to own a billion dollars or more.", "Dd ∧ Zl → Az",
          lambda w: not (w["Dd"] and w["Zl"]) or w["Az"],
          proof="lean/AuditEcon2.lean: Billion.EARNEDFORTUNE"),
    Axiom("LUCKYFORTUNES", "Most of the difference between the wealth of a billionaire and the wealth "
          "of others who worked as hard and as well comes from luck.", "Le", lambda w: w["Le"],
          sources="Frank 2016"),
    Axiom("LUCKUNDESERVED", "No one deserves what comes to them by luck.", "Lz", lambda w: w["Lz"],
          sources="cf. Rawls 1971"),
    Axiom("LUCKBAR", "If most of the difference between the wealth of a billionaire and that of others "
          "who worked as hard and as well comes from luck, and no one deserves what comes to them by "
          "luck, then no one deserves to own a billion dollars or more.", "Le ∧ Lz → ¬Az",
          lambda w: not (w["Le"] and w["Lz"]) or not w["Az"],
          proof="lean/AuditEcon2.lean: Billion.LUCKBAR"),
    Axiom("EFFORTDESERT", "People deserve reward only for their effort and for the risks and costs "
          "they take on, not for the value that their work happens to produce.", "Ej",
          lambda w: w["Ej"],
          sources="Sadurski 1985"),
    Axiom("EFFORTBAR", "If people deserve reward only for their effort and for the risks and costs "
          "they take on, then no one deserves to own a billion dollars or more: no one's effort, "
          "risks and costs are thousands of times those of others.", "Ej → ¬Az",
          lambda w: not w["Ej"] or not w["Az"],
          proof="lean/AuditEcon2.lean: Billion.EFFORTBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "BILLIONDESERVED": "no one deserves to own a billion dollars",
    "MERIT": "income is not a matter of desert",
    "BUILTFORTUNES": "most billion-dollar fortunes did not come from building firms that sell what people choose to buy",
    "EARNEDFORTUNE": "deserving one's market income does not reach a billion-dollar fortune",
    "LUCKYFORTUNES": "billion-dollar fortunes do not come mostly from luck",
    "LUCKUNDESERVED": "people can deserve what luck brings them",
    "LUCKBAR": "luck in a fortune does not take away desert for all of it",
    "EFFORTDESERT": "desert is not for effort alone",
    "EFFORTBAR": "effort, risks and costs can earn a billion dollars",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For desert: two answers to the effort
# argument (desert follows contribution; or effort and risk can be that great). Mankiw and Miller
# sit only on the version that denies that luck makes most of a fortune (a nested core). Against:
# one view, with the answers to the market argument as also lines (no source: those who drop it
# keep market desert). Dropping MERIT with it is the luck view (Frank 2016: market income is not
# deserved, much of it is luck; effort desert kept). The entitlement view also rejects desert for
# effort (a variant core, REJECTS): Hayek, Nozick and Rawls deny any pre-institutional desert,
# effort included (Round 3 holder sweep).
CORES = {frozenset(k): v for k, v in [
    ({"EFFORTDESERT", "LUCKYFORTUNES"}, "great fortunes can be deserved: desert follows the value "
                                        "one's work gives to others, not effort alone (Mankiw "
                                        "2013; cf. Miller 1999)"),
    ({"EFFORTDESERT"}, "great fortunes can be deserved: desert follows the value one's work gives "
                       "to others, not effort alone"),
    ({"EFFORTBAR"}, "great fortunes can be deserved, even if desert follows effort, risks and "
                    "costs: those of a founder can be that great"),
    ({"BILLIONDESERVED"}, "no one deserves to own a billion dollars"),
    ({"BILLIONDESERVED", "MERIT"}, "luck, not desert: people do not deserve their market "
                                   "income as such, since much of it comes from luck, and no "
                                   "one deserves a billion dollars (cf. Frank 2016)"),
    ({"BILLIONDESERVED", "MERIT", "EFFORTDESERT"}, "desert is the wrong test: no one deserves "
                                                   "market income as such, nor reward for effort "
                                                   "alone, so no one deserves a billion dollars, "
                                                   "which leaves open whether people are "
                                                   "entitled to great fortunes (cf. Hayek 1960; "
                                                   "Nozick 1974; Rawls 1971)"),
]}
REJECTS = {frozenset({"BILLIONDESERVED", "MERIT", "EFFORTDESERT"}): frozenset({"EFFORTDESERT"})}
# EARNEDFORTUNE before BUILTFORTUNES (Round 4 headline fairness): «no one deserves to own a
# billion dollars» leads with the version that grants that most fortunes were built by firms.
SIDE = {frozenset(k): v for k, v in [
    ({"LUCKYFORTUNES"}, "billion-dollar fortunes do not come mostly from luck"),
    ({"LUCKUNDESERVED"}, "people can deserve what luck brings them, e.g. the gains of a risk they "
                         "chose to take"),
    ({"LUCKBAR"}, "luck in a fortune does not take away desert for all of it"),
    ({"MERIT"}, "income is not a matter of desert: people may be entitled to what they gain "
                "without deserving it (cf. Rawls 1971; Nozick 1974)"),
    ({"EARNEDFORTUNE"}, "deserving one's market income does not reach a billion-dollar fortune"),
    ({"BUILTFORTUNES"}, "most billion-dollar fortunes come from inheritance, monopoly power or "
                        "favours from government (cf. Stiglitz 2012)"),
]}
ALSO = {frozenset({"EFFORTDESERT", "LUCKYFORTUNES"}): (SIDE[frozenset({"LUCKYFORTUNES"})],)}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
