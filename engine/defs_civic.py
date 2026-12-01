"""Atom definitions for the everyday debates of applied ethics and politics: war, giving,
guns, affirmative action.

Conventions as in defs_acting: a war is an act (so it can be permissible), and
kills(a, y) reads "act a kills y". "Deliberately" is intends(x, a) for the agent
who does the act. No new meaning postulates.
"""

DEFS = {
    # --- war and pacifism ---
    "Wp": "exists w. war(w) and act(w) and permissible(w)",
    "Ki": ("forall x a y z. (person(x) and does(x, a) and attacker(y) and kills(a, y)"
           " and innocent(z) and saves(a, z) and (forall b. saves(b, z) -> kills(b, y)))"
           " -> permissible(a)"),
    "Wv": "forall w. war(w) -> exists y. civilian(y) and kills(w, y)",
    "Xb": ("exists x a y w. does(x, a) and intends(x, a) and kills(a, y) and civilian(y)"
           " and war(w) and part_of(a, w) and permissible(a)"),
}

SKIPPED = {
    "Ls": "'remains' needs an option still open at a time in a conflict; no predicate for that",
    "Vh": "'mass killing' needs a count of victims and 'another country' a location relation",
    # giving
    "Qk": "'at the cost of one's expensive clothes' compares a cost with a life; no degree predicate for costs",
    "Yw": "'at a low cost' and 'most effective' are quantities; no numeric predicates",
    "Yg": "'well-off' and 'distant' need an amount of wealth and a distance relation; no predicates for them",
    "Yh": "'share in causing' through institutions needs a relation of partial causation by rules",
    "Ym": "'the most good' compares amounts of good; no degree predicate",
    "Yn": "'counts as much' compares moral weight; no degree predicate",
    # guns
    "Ur": "no predicate for a claim-right (as for Bo and Rn)",
    "Uh": "'help protect a people against a government that turns tyrannical' needs a counterfactual about a future government",
    "Uy": "'more guns lead to more deaths' compares counts; no numeric predicates",
    "Ui": "'most private ownership' is a proportion; no quantity predicates",
    "Uf": "'make a person get a licence' needs a predicate for permission granted by the state",
    # affirmative action
    "Va": "'giving weight' to a property in a choice has no predicate",
    "Vq": "'best-qualified' compares qualifications; no degree predicate",
    "Vw": "'the effects of past injustice' on a group needs a relation between a group and a past wrong",
    "Vk": "'real chances to develop talents' needs a predicate for opportunity",
    "Vb": "'helps the applicants it favours' needs a relation between a policy and the outcomes of those it selects",
    "Vm": "'diverse' is a property of a collection's mix; no predicate for it",
}

POSTULATES = []

CONCEPTS = {}
