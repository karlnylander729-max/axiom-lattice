"""The economics debates (minimum wage, wealth tax, universal basic income, free trade and
protection): no atom defined yet.

Their atoms say what a government ought to do with wages, taxes and trade, and what a policy
would bring about in an economy. The predicate layer has no quantities, no predicates for a
policy's effects and no deontic operator for a government, so each atom stays a 0-ary
predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_OUGHT = "'the government ought to' speaks of a government's duties: no deontic predicate for a government or a policy"
_EFFECT = "a prediction about what a policy would do to an economy: no predicates for a policy's effects or for quantities"
SKIPPED = {
    # minimum wage
    "Mf": _OUGHT,
    "Yy": "'ought to have enough to meet the basic costs of living' needs amounts of money: no quantity predicates",
    "Ll": _EFFECT,
    "Jo": _EFFECT,
    # wealth tax
    "Wu": _OUGHT,
    "Xv": "'far more power over politics' compares degrees of power: no degree predicate",
    "Zv": "'the part of all wealth ... keeps growing' is a trend in a proportion: no quantity predicates",
    "Zr": _EFFECT,
    "Zn": "'ought not be taxed again' speaks of a government's duties about money: no deontic predicate for taxing",
    "Xf": "'most of the wealth ... comes from taxed income' is a proportion: no quantity predicates",
    # universal basic income
    "Uo": _OUGHT,
    "Yr": "'ought to have enough money to live on' needs amounts of money: no quantity predicates",
    "Al": "'within a few decades, machines will do so much of the work' is a forecast about quantities: no quantity predicates",
    "Jt": _EFFECT,
    "Eb": "'ought to contribute something in return' needs exchange between a person and a society: no predicate for reciprocity",
    "Kz": _EFFECT,
    # free trade and protection
    "Zz": _OUGHT,
    "Jy": _EFFECT,
    "En": "'can grow strong enough to compete only if protected' is a counterfactual about an industry: no predicate for an industry's growth",
    "Oz": "'richer as a whole' compares totals of wealth: no quantity predicates",
    "Zj": "'a right to buy goods from whoever they choose' needs rights as things a person has: no predicate for a right",
}
