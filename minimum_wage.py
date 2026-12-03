"""Minimum wage cluster: a living wage, what work ought to pay, poverty, lost
jobs and self-ownership.

Facts and values are separate claims: whether a living-wage minimum would
lift many families out of poverty (Ll) and whether it would cost many jobs
(Jo) are empirical; the bridges say what follows if they hold.

Imports SELFOWNERSHIP (atom Ow) from self-ownership (capitalism, drug laws,
immigration and the wealth tax share it). Run: uv run minimum_wage.py
"""
import selfownership
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster, split_label

SELFOWNERSHIP = next(a for a in selfownership.AXIOMS if a.id == "SELFOWNERSHIP")

ATOMS = atoms("Mf", "Yy", "Ll", "Jo", "Ow")

AXIOMS = [
    Axiom("LIVINGWAGE", "The government ought to set the minimum wage at a living wage.", "Mf",
          lambda w: w["Mf"],
          sources="cf. Pollin & Luce 1998"),
    Axiom("DECENTPAY", "Anyone who works forty hours a week ought to have enough money to meet the "
          "basic costs of living.", "Yy", lambda w: w["Yy"]),
    Axiom("LIFTPOVERTY", "A minimum wage set at a living wage would lift many low-paid working "
          "families out of poverty.", "Ll", lambda w: w["Ll"],
          sources="CBO 2019; contrary evidence: MaCurdy 2015"),
    Axiom("DECENTPAYLAW", "If anyone who works forty hours a week ought to have enough money to meet "
          "the basic costs of living, and a minimum wage set at a living wage would lift many "
          "low-paid working families out of poverty, the government ought to set the minimum wage "
          "at a living wage.", "Yy ∧ Ll → Mf", lambda w: not (w["Yy"] and w["Ll"]) or w["Mf"],
          proof="lean/AuditEcon.lean: Wage.DECENTPAYLAW"),
    Axiom("JOBLOSS", "A minimum wage set at a living wage would cost many low-paid workers their "
          "jobs or working hours.", "Jo", lambda w: w["Jo"],
          sources="Neumark & Wascher 2008; CBO 2019; contrary evidence on moderate rises: "
                  "Card & Krueger 1995; Cengiz, Dube, Lindner & Zipperer 2019"),
    Axiom("JOBLOSSBAR", "If a minimum wage set at a living wage would cost many low-paid workers "
          "their jobs or working hours, the government ought not set it at a living wage: it would "
          "harm many of the people it aims to help.", "Jo → ¬Mf",
          lambda w: not w["Jo"] or not w["Mf"],
          sources="Neumark & Wascher 2008",
          proof="lean/AuditEcon.lean: Wage.JOBLOSSBAR"),
    SELFOWNERSHIP,
    Axiom("OWNWAGE", "If each person completely owns their own labour, the government ought not set "
          "the minimum wage at a living wage: a person may sell their labour at any price they "
          "accept.", "Ow → ¬Mf", lambda w: not w["Ow"] or not w["Mf"],
          sources="cf. Nozick 1974",
          proof="lean/AuditEcon.lean: Wage.OWNWAGE"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "LIVINGWAGE": "the minimum wage ought not be set at a living wage",
    "DECENTPAY": "working forty hours a week gives no right to enough to live on",
    "LIFTPOVERTY": "a living-wage minimum would not lift many families out of poverty",
    "DECENTPAYLAW": "the government ought to top up low pay, not set wages by law",
    "JOBLOSS": "a living-wage minimum would not cost many jobs",
    "JOBLOSSBAR": "a living wage is worth the jobs it costs",
    "SELFOWNERSHIP": "no one completely owns their own labour",
    "OWNWAGE": "self-owners may still be bound by a minimum wage",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For a living wage: two answers to the
# lost-jobs argument (none lost, or worth it). Against: three answers to the case for it.
# Self-ownership is a SIDE core (an also line).
# Pollin & Luce take no stand on self-ownership, so they sit on the core itself, on both
# self-ownership versions; the lead one (SIDE order) rejects the bridge (Round 5: the Round 4
# nested core gave them a drop they never made; ENCODING_REVIEW.md «Round 5 fixes, Economics»).
CORES = {frozenset(k): v for k, v in [
    ({"JOBLOSS"}, "a living wage: a living-wage minimum would cost few jobs "
                  "(cf. Pollin & Luce 1998)"),
    ({"JOBLOSSBAR"}, "a living wage, even if it costs many jobs: the gains to those who keep "
                     "their jobs outweigh the losses"),
    ({"LIVINGWAGE", "LIFTPOVERTY"}, "no living-wage minimum: it would do little against poverty, "
                                    "since most low-paid workers are not in poor families "
                                    "(MaCurdy 2015)"),
    ({"LIVINGWAGE", "DECENTPAYLAW"}, "no living-wage minimum: the state, not employers, ought to "
                                     "make work pay, by tax credits or wage subsidies "
                                     "(Phelps 1997; cf. Friedman 1962)"),
    ({"LIVINGWAGE", "DECENTPAY"}, "no living-wage minimum: work as such gives no right to enough "
                                  "to live on, and people may sell their labour at any price they "
                                  "accept (cf. Nozick 1974)"),
]}
# OWNWAGE first, so among the versions of a living-wage view the bridge comes before
# self-ownership (export ranks versions by SIDE order).
SIDE = {frozenset(k): v for k, v in [
    ({"OWNWAGE"}, "self-owners may still be bound by a minimum wage"),
    ({"SELFOWNERSHIP"}, "no one completely owns their own labour"),
]}
# The evidence the living-wage view cites comes from moderate rises; its authors stay on this
# line, not on the view.
MODERATE = ("moderate rises in the minimum wage have cost few jobs "
            "(Card & Krueger 1995; Cengiz, Dube, Lindner & Zipperer 2019)")
ALSO = {frozenset({"JOBLOSS"}): (MODERATE,)}
REJECTS = {}
# Round 6 symmetry: the two practical «against» views also have the versions that reject
# self-ownership or its bridge, as the living-wage views do. Each is a nested core with no
# source (MaCurdy and Phelps take no stand on self-ownership) and a variant (REJECTS of its own
# extra), so Phelps 1997 read as rejecting self-ownership is not shown holding it. The Nozick
# view keeps both: its name asserts the premise.
for _core in ({"LIVINGWAGE", "LIFTPOVERTY"}, {"LIVINGWAGE", "DECENTPAYLAW"}):
    _name = split_label(CORES[frozenset(_core)])[0]
    for _premise in ("SELFOWNERSHIP", "OWNWAGE"):
        _key = frozenset(_core | {_premise})
        CORES[_key] = _name
        REJECTS[_key] = frozenset({_premise})
        ALSO[_key] = (SIDE[frozenset({_premise})],)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
