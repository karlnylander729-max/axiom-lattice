"""The debates of batch 3A (civil disobedience, political violence and protest, term and age
limits for leaders, reparations): no atom defined yet.

Their atoms say when breaking a law or using force in protest is permissible, what the law of a
democracy ought to do about its leaders, what a government owes for past wrongs, and what
protests, term limits, old age or past injustice bring about. The predicate layer has no deontic
operator for a government or a law, no act types for kinds of protest, no predicates for terms
of office, public opinion or a country's wealth, and no quantities or comparisons of outcomes,
so each atom stays a 0-ary predicate; SKIPPED says why.
"""

DEFS = {}
CONCEPTS = {}
POSTULATES = []

_PERMIT = "'it is sometimes morally permissible for citizens (protesters) to ...' quantifies over act types of a kind of protest: permissible(a) takes one act, and there are no act-type terms"
_OUGHT = "'the law of a democracy ought to' speaks of what a law ought to say: no deontic predicate for a government or a law"
_EFFECT = "a statement about what protests, laws or old age bring about: no predicates for public opinion, policy change or quantities"
_OWE = "'owes reparations (repair)' speaks of a debt of an institution to a group: owes(x, y, z) takes things, but no terms for a country's wrongs, its descendants or its debts"
SKIPPED = {
    # civil disobedience
    "Qw": _PERMIT,
    "Ff": "'a moral duty to obey every one of its laws' needs ought(x, a) with an act type per law: no act-type terms",
    "If": "'gives no one a moral duty to obey it' needs ought(x, a) with an act type per law, and 'seriously unjust' is a degree word",
    "Jm": "compares how soon injustices ended with and without lawbreaking: a counterfactual over history, with no predicates for it",
    "No": _EFFECT,
    "Oh": _PERMIT,
    # political violence and protest
    "Or": _PERMIT,
    "Ql": _PERMIT,
    "Qz": _EFFECT,
    "Um": _EFFECT,
    # term and age limits
    "Vu": _OUGHT,
    "Vy": _OUGHT,
    "Xz": "'tend to' is a tendency over leaders: no predicate for degrees or tendencies",
    "Yx": "compares how well people lead at different ages: no degree or comparison predicates",
    "Baa": _EFFECT,
    "Bab": "'only the voters ought to judge whether a candidate is fit' speaks of who ought to judge: no deontic predicate for a body of voters",
    # reparations
    "Bac": _OWE,
    "Bad": _OWE,
    "Bae": "'owes repair for a wrong done before they were born' needs times of birth and of wrongs: no time terms for persons",
    "Baf": "'much of the wealth ... comes from' is a quantity: no predicates for amounts of wealth or their sources",
    "Bag": "compares how much two policies repair: no degree or comparison predicates",
}
