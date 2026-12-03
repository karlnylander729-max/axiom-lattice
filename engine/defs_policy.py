"""The policy debates with disputed facts (universal healthcare, climate policy, surveillance,
policing and prisons): no atom defined yet.

Their atoms say what a government has a duty or a right to do, compare the outcomes of whole
systems (costs, waits, crime, harm from warming), or forecast the future. The predicate layer has
no predicates for a government's duties, for taxes, for systems of healthcare or policing, or
for quantities and comparisons of outcomes, so each atom stays a 0-ary predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_DUTY = "'has a duty to' speaks of a government's duties: no predicate for a government or a duty of an institution"
_COMPARE = "compares the outcomes of whole systems: no quantity or comparison predicates for outcomes"
SKIPPED = {
    # universal healthcare
    "Ld": _DUTY,
    "Ly": "no predicate for a claim-right to a service (as for Ur, Bo and Rn)",
    "Oe": "'the same chances in life for the same talents and effort' needs measures of talent, effort and chances: no quantity predicate",
    "Yz": _COMPARE,
    "Wx": _COMPARE,
    # climate policy
    "Zk": _DUTY,
    "Yl": "'counts as much' compares moral weight over times: no degree predicate (as for Yn)",
    "Zo": _COMPARE + " (harm later against cost now)",
    "Yd": "a forecast that compares wealth across times: no quantity predicates",
    "Zw": "'most able to pay' and 'most of the cost' are quantities: no degree predicates",
    "Yt": _DUTY,
    "Zs": "'in proportion to their emissions' is a quantity: no numeric predicates",
    "Ei": "'most of the emissions since 1850' is a quantity over countries and times: no numeric predicates",
    # surveillance and privacy
    "Jj": "'permissible for the government to collect records' speaks of a government's powers: no predicate for a government",
    "Jz": "no predicate for a claim-right against an institution",
    "Jp": "'prevents many attacks that watching only suspects would miss' is a counterfactual count: no numeric predicates",
    "Ju": "'loses nothing of value' quantifies over losses of value: no predicate for a loss",
    "Xq": "'will in time be used against' is a prediction about how officials use records: no predicate for that",
    # policing and prisons
    "Qt": "'the main aim of prison' needs a predicate for the aim of an institution",
    "Vc": _COMPARE + " (crime under two kinds of prison)",
    "At": "'ought to move money to' speaks of a government's budget: no predicate for a government or a budget",
    "Eu": _COMPARE + " (crime prevented per amount of money)",
    "My": "'more police lead to less violent crime' compares counts: no numeric predicates",
}
