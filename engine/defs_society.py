"""The debates of batch 3B (school choice and elite schools, theology in public life, social media
and children, marriage and family policy, cancel culture and accountability): no atom defined yet.

Their atoms say what a government or the law ought to do or may allow, what rights parents and
children have, and what a policy or a practice brings about. The predicate layer has no deontic
operator for a government or a law, no predicates for schools, vouchers, platforms, accounts,
marriages or benefits as institutions, and no quantities or comparisons of outcomes, so each atom
stays a 0-ary predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_OUGHT = "'the government ought to' speaks of a government's duties: no deontic predicate for a government or a law"
_LAW = "'permissible for the law to allow' speaks of what a law may allow: permissible(a) takes an act, but no predicate for a law"
_EFFECT = "a prediction about what a policy or a practice would do: no predicates for a policy's effects or for quantities"
_RIGHT = "no predicate for a claim-right against an institution (as for Jz and Ky)"
SKIPPED = {
    # shared
    "Vj": _RIGHT + "; 'within limits that protect the children from serious harm' needs a degree of harm",
    "He": "'favour none of the views of the good life' quantifies over views and needs a predicate for a law favouring a view: none",
    # school choice and elite schools
    "Nu": _OUGHT,
    "Jh": "'learn more, on average, than they would have learned' compares amounts of learning across counterfactual cases: no degree predicate",
    "Jr": _EFFECT,
    "Oq": _LAW,
    "Ou": "'better chances ... than pupils of the same ability get' compares chances: no degree or probability predicate",
    # theology in public life
    "Qq": "'support a law ... for theological reasons alone' needs predicates for supporting a law and for the reasons one acts on: none",
    "Qy": "'reasons that every reasonable citizen can accept' quantifies over citizens and reasons, and 'ought to be supported' has no agent: no deontic predicate without an agent",
    "Tn": "'asking ... wrongs those whose most basic reasons are theological' needs wrongs(x, y) for a demand and a person: no such predicate",
    "Vx": "'permissible for a country to have an established church' speaks of an act of a country: permissible(a) takes an act, but no predicate for a country's law",
    "Xw": _OUGHT,
    # social media and children
    "Yk": _OUGHT,
    "Zd": "'one of the main causes of the rise' ranks causes of a trend: no degree predicate for causes",
    "Caa": "'a duty to protect children' is a duty of an institution: no deontic predicate for a government",
    "Cab": "'can keep ... without leaving them cut off' is a claim about what parents are able to bring about over time: no predicate for such outcomes",
    "Cac": "'can be enforced only by' speaks of all possible ways of enforcing a rule: no predicates for rules or their enforcement",
    "Cad": _RIGHT,
    # marriage and family policy
    "Cae": _OUGHT,
    "Caf": "'marriage itself makes parents more likely to stay together' is a causal claim about likelihoods: no probability predicate",
    "Cag": _EFFECT,
    "Cah": _OUGHT,
    "Cai": "'ought to be shared by all citizens' speaks of who ought to carry a cost: no predicate for costs or shares",
    # cancel culture and accountability
    "Cak": "'it is sometimes permissible to press an employer to fire someone' needs an act type for pressing and for firing: no act-type terms",
    "Cal": "'permissible for anyone to refuse to work with' needs act types for refusing to deal with someone: no act-type terms",
    "Cam": "'keeps many people from saying what they think' is a tendency over people: no predicate for degrees",
    "Can": "'the law ought to forbid' speaks of a law's duties: no deontic predicate for a law",
    "Cao": "'no one's job ought to depend on' has no agent for the ought: no deontic predicate without an agent",
}
