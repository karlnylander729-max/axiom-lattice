"""The political and market debates of batch 2B (price gouging, experts or voters, compulsory voting,
nationalism and globalism): no atom defined yet.

Their atoms say what a government ought to ban or may do, who ought to have the final say on
political questions, and what a policy or an institution would bring about. The predicate layer has
no deontic operator for a government or a law, no predicates for prices, shortages, knowledge
tests, votes counted equally or supranational bodies, and no quantities or comparisons of
outcomes, so each atom stays a 0-ary predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_OUGHT = "'the government ought to' speaks of a government's duties: no deontic predicate for a government or a law"
_EFFECT = "a prediction about what a policy or an institution would do: no predicates for a policy's effects or for quantities"
_COMPARE = "compares how well groups choose or how much they know: no degree or comparison predicates"
SKIPPED = {
    # price gouging
    "Xd": _OUGHT,
    "Xu": "'far above their ordinary prices' compares amounts of money: no quantity predicates (wrong(a) takes an act, but the act needs prices)",
    "Yq": _EFFECT,
    "Ek": _EFFECT,
    "Lh": "'ought to go first to those who need them most' ranks people by need: no degree predicate and no deontic predicate for a distribution",
    "Zi": "'does no greater wrong than' compares degrees of wrong: no degree predicate",
    # experts or voters
    "Me": "'the final choice ought to rest with those who know most' speaks of who ought to hold political power: no predicate for political power or for degrees of knowledge",
    "Ky": "no predicate for a claim-right against an institution (as for Jz and Ly)",
    "Jx": _COMPARE,
    "Np": _COMPARE,
    "Op": "'the right way to share political power is whatever way leads to the best policies' ranks institutions by outcomes: no degree predicate",
    "Oy": "'an equal say' needs equal shares of political power: no quantity predicate",
    "Qo": _EFFECT,
    # compulsory voting
    "Be": "'permissible for the government ... to fine' speaks of an act of an institution: permissible(a) takes an act, but no predicate for a government's law",
    "Wl": "'a moral duty to vote in national elections' needs ought(x, a) with an act type for every citizen and election: no act-type terms",
    "Yj": _EFFECT,
    "Xy": _COMPARE,
    # nationalism and globalism
    "Zm": _OUGHT,
    "Zq": "'mainly when they share a national identity' is a tendency over people: no predicate for degrees of willingness",
    "Zu": _EFFECT,
    "Zy": "'equal moral worth' compares moral worth: no degree predicate (as for Yn)",
    "Eaa": "'a right to govern itself' needs rights of a group: no predicate for a right (as for Jd)",
}
