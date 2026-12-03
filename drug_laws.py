"""Drug laws cluster: whether drug use harms others, the harm principle,
addiction and free choice, the costs of punishing drug use, alcohol, and
self-ownership. The claims are about punishing users of drugs such as
cocaine or heroin; selling drugs is in the reasons.

Imports HARMPRINCIPLE (atom Zh) from free speech (assisted dying shares it)
and SELFOWNERSHIP (atom Ow) from self-ownership (capitalism and immigration
share it). Run: uv run drug_laws.py
"""
import free_speech
import selfownership
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

HARMPRINCIPLE = next(a for a in free_speech.AXIOMS if a.id == "HARMPRINCIPLE")
SELFOWNERSHIP = next(a for a in selfownership.AXIOMS if a.id == "SELFOWNERSHIP")

ATOMS = atoms("Qa", "Zh", "Qh", "Qe", "Qf", "Qg", "Ow")

AXIOMS = [
    Axiom("PUNISHUSE", "The law may punish adults for using drugs such as cocaine or heroin.",
          "Qa", lambda w: w["Qa"],
          sources="Wilson 1990"),
    HARMPRINCIPLE,
    Axiom("MAINLYUSER", "Using drugs such as cocaine or heroin harms mainly those who use them, not "
          "other people.", "Qh", lambda w: w["Qh"],
          sources="Husak 1992"),
    Axiom("DRUGLIBERTY", "If the government may limit liberty only to prevent harm to others, and "
          "using drugs harms mainly those who use them, the law may not punish adults for using "
          "drugs.", "Zh ∧ Qh → ¬Qa", lambda w: not (w["Zh"] and w["Qh"]) or not w["Qa"],
          sources="Mill 1859; Husak 1992",
          proof="lean/AuditLiberty.lean: Drugs.DRUGLIBERTY"),
    Axiom("ADDICTION", "Addiction takes away the free choice of those who are addicted to a drug.",
          "Qe", lambda w: w["Qe"],
          sources="Leshner 1997"),
    Axiom("ADDICTIONBAN", "If addiction takes away free choice, the law may punish adults for "
          "using drugs, to keep them from losing their freedom to addiction.", "Qe → Qa",
          lambda w: not w["Qe"] or w["Qa"],
          sources="cf. Mill 1859; Feinberg 1986",
          proof="lean/AuditLiberty.lean: Drugs.ADDICTIONBAN"),
    Axiom("PROHIBITIONCOSTS", "Punishing drug use does more harm than the drug use it prevents, "
          "through prison, criminal records, and the fear of arrest that keeps users from getting "
          "help.", "Qf", lambda w: w["Qf"],
          sources="Husak 2002; Hughes & Stevens 2010"),
    Axiom("COSTSLAW", "If punishing drug use does more harm than the drug use it prevents, the "
          "law may not punish adults for using drugs.", "Qf → ¬Qa",
          lambda w: not w["Qf"] or not w["Qa"],
          proof="lean/AuditLiberty.lean: Drugs.COSTSLAW"),
    Axiom("ALCOHOLLEGAL", "The law may not punish adults for drinking alcohol.", "¬Qg",
          lambda w: not w["Qg"]),
    Axiom("ALCOHOLPARITY", "Alcohol, counting its harm to users and to others, harms as much as "
          "drugs such as cocaine or heroin, so if the law may punish adults for using those drugs, "
          "it may punish them for drinking alcohol.", "Qa → Qg", lambda w: not w["Qa"] or w["Qg"],
          sources="Nutt, King & Phillips 2010",
          proof="lean/AuditLiberty.lean: Drugs.ALCOHOLPARITY"),
    SELFOWNERSHIP,
    Axiom("OWNBODY", "If each person completely owns their own body, the law may not punish "
          "adults for using drugs: what they put into their own bodies is theirs to choose.",
          "Ow → ¬Qa", lambda w: not w["Ow"] or not w["Qa"],
          sources="Szasz 1992",
          proof="lean/AuditLiberty.lean: Drugs.OWNBODY"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "PUNISHUSE": "the law may not punish adults for using drugs",
    "HARMPRINCIPLE": "harm to others is not the only ground for limiting liberty",
    "MAINLYUSER": "drug use also harms others, such as users' children",
    "DRUGLIBERTY": "even a small harm to others allows punishing drug use",
    "ADDICTION": "addiction leaves room for choice",
    "ADDICTIONBAN": "addiction calls for treatment, not punishment",
    "PROHIBITIONCOSTS": "punishing drug use prevents more harm than it causes",
    "COSTSLAW": "the law may punish drug use even if that does more harm than good",
    "ALCOHOLLEGAL": "the law may punish drinking alcohol too",
    "ALCOHOLPARITY": "alcohol differs from banned drugs",
    "SELFOWNERSHIP": "no one completely owns their own body",
    "OWNBODY": "owning one's body does not cover taking drugs",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. A prohibitionist's answers on costs, on alcohol and on self-ownership are SIDE cores (an also line).
CORES = {frozenset(k): v for k, v in [
    ({"PUNISHUSE", "ADDICTION"}, "the liberty view (decriminalization or legalization): adults "
                                 "may use drugs, and addiction leaves room for choice (Szasz 1992; Husak 1992)"),
    ({"PUNISHUSE", "ADDICTIONBAN"}, "the public health view: addiction takes away choice, but it "
                                    "calls for treatment, not punishment"),
    ({"MAINLYUSER"}, "prohibition within the harm principle: drug use harms others, such as "
                     "users' children, so the law may punish it"),
    ({"DRUGLIBERTY"}, "the harm to society view: drug use harms mainly its users, yet its smaller "
                      "harms to others, such as public costs, are enough for the law to punish it"),
    ({"HARMPRINCIPLE"}, "paternalism: the law may protect adults from harming themselves (Dworkin "
                        "1972; Conly 2013)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"PROHIBITIONCOSTS"}, "punishing drug use prevents more harm than it causes"),
    ({"COSTSLAW"}, "the law may punish drug use even if that does more harm than good"),
    ({"ALCOHOLLEGAL"}, "the law may punish drinking alcohol too"),
    ({"ALCOHOLPARITY"}, "alcohol differs from banned drugs"),
    ({"SELFOWNERSHIP"}, "no one completely owns their own body"),
    ({"OWNBODY"}, "owning one's body does not cover taking drugs"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
