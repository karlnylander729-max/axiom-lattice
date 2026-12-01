"""The everyday liberty debates (free speech, assisted dying, drug laws, immigration): no atom defined yet.

Their atoms say what the law or the government may do, what harms whom, and how debate and
public life work. The predicate layer has no predicates for a law, a ban, a government's
powers, speech or a platform, so each atom stays a 0-ary predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_LAW = "'the law may ban' speaks of a government's powers: no predicate for a law or a ban"
SKIPPED = {
    # free speech
    "Zh": "the harm principle limits a government's powers: no predicate for a government or for limiting liberty",
    "Za": _LAW,
    "Zb": "'harms the people it targets' needs speech acts aimed at groups: no predicate for speech or a target",
    "Zc": "'tend in time to win out in open debate' is a trend over a population of views: no predicates for debate or trends",
    "Zg": "'would in time be used to silence' is a prediction about how officials use a law: no predicate for a law's use",
    "Ze": "'permissible to remove posts' speaks of what a private company may do with its platform: no predicate for a platform or a post",
    "Zf": "'the main place of public debate' compares where debate happens: no quantity or place-of-debate predicate",
    # assisted dying
    "Ya": _LAW,
    "Yb": "'under pressure to end their lives' is a counterfactual about choices under a law: no predicate for a law's effects",
    "Yf": "'always wrong, even when asked' needs intentional killing as an act-type over all persons and requests: no predicate for intending a death",
    "Yu": "'no care can relieve without ending their lives' quantifies over kinds of care and their effects: no predicate for care",
    "Ye": "'not in itself worse' compares the intrinsic weight of two act-types: no degree predicate for act-types",
    # drug laws
    "Qa": "'the law may punish' speaks of a government's powers: no predicate for a law or a penalty",
    "Qh": "'harms mainly those who use them' compares harms to users and to others: no quantity predicates",
    "Qe": "'takes away free choice' needs a causal relation between a state and a faculty: no predicate for addiction",
    "Qf": "'does more harm than it prevents' compares totals of harm: no quantity predicates",
    "Qg": "'the law may punish' speaks of a government's powers: no predicate for a law or a penalty",
    # immigration
    "Ja": "'may refuse to let in' speaks of a country's rights over its territory: no predicate for a country's powers",
    "Jb": "'is a human right' needs rights as things a person has: no predicate for a right",
    "Jg": "'deserves the advantages of birth' needs desert of a kind of advantage: no predicate for advantages of birth",
    "Jd": "'a right to choose who joins it' needs rights of a group: no predicate for a right",
    "Je": "'more weight to the interests of' compares weights: no degree predicate",
    "Jf": "'makes the lowest-paid worse off' is a causal claim about a market: no quantity predicates",
}
