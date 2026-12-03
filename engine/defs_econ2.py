"""The economics debates of batch 2A (inheritance tax, billionaires and desert, rent control and
housing, automation and jobs): no atom defined yet.

Their atoms say what a government ought to do with inheritances, rents and machines, what people
deserve, and what a policy would bring about in an economy. The predicate layer has no
quantities, no predicates for a policy's effects and no deontic operator for a government, so
each atom stays a 0-ary predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_OUGHT = "'the government ought to' speaks of a government's duties: no deontic predicate for a government or a policy"
_EFFECT = "a prediction about what a policy would do to an economy: no predicates for a policy's effects or for quantities"
_DESERVE = "'deserve' relates a person to a reward by a ground: no predicate for desert of rewards"
SKIPPED = {
    # inheritance tax
    "Zt": _OUGHT,
    "Yi": "'make the differences in wealth larger in each new generation' is a trend in quantities: no quantity predicates",
    "Zx": _EFFECT,
    "Xs": "'ought not be taxed again' speaks of a government's duties about money: no deontic predicate for taxing",
    "Xx": "'most of the wealth ... was already taxed' is a proportion: no quantity predicates",
    # billionaires and desert
    "Az": _DESERVE,
    "Zl": "'most of those who own a billion dollars gained it by ...' is a proportion of causes: no quantity predicates",
    "Le": "'most of the difference ... comes from luck' compares amounts of wealth: no quantity predicates",
    "Lz": _DESERVE,
    "Ej": _DESERVE,
    # rent control and housing
    "Qn": _OUGHT,
    "Yo": "'a right to a secure home at a rent they can afford' needs rights as things a person has: no predicate for a right",
    "Yv": _EFFECT,
    "Zp": _EFFECT,
    "Qu": "'mainly because rules on the use of land stop building' compares causes of a price: no quantity predicates",
    # automation and jobs
    "Jq": _OUGHT,
    "Wj": "'ought to have a real chance to earn a living' speaks of what a society owes: no deontic predicate for chances",
    "Jv": "'are owed enough help' speaks of what a society owes: no deontic predicate for help",
    "Jl": "'earn much less for many years' compares amounts over time: no quantity predicates",
    "Wy": "'richer as a whole' compares totals of wealth: no quantity predicates",
    "Kn": "'a right to keep a job' needs rights as things a person has: no predicate for a right",
}
