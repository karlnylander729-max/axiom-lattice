"""Joint map of all clusters. Finds conflicts that span clusters, and
pairs of named views that cannot be held together. Run: uv run joint.py
"""
from itertools import combinations

import death
import action
import causation
import aesthetics
import composition
import epistemology
import ethics
import euthyphro
import finetuning
import freewill
import hedonism
import identity
import induction
import justice
import language
import laws
import libet
import lucas_penrose
import machine_minds
import mctaggart
import mathematics
import metaethics
import mind
import molinism
import modality
import persistence
import politics
import population
import moral_luck
import punishment
import reference
import theology
import science
import time_fatalism
import truth
import veil
import vagueness
import knowledge_analysis
import justification
import regress
import contextualism
import apriori
import credence
import disagreement
import sleeping_beauty
import double_effect
import virtue
import particularism
import ought_can
import normative
import meaning_of_life
import wellbeing
import capital
import animals
import abortion
import enhancement
import environment
import communitarianism
import selfownership
import capitalism
import law
import gender
import gender_categories
import race
import race_categories
import ideal
import properties
import forms
import sufficient_reason
import quantum
import spacetime
import time_travel
import coincidence
import metaontology
import transcendental
import continuum
import perception
import intentionality
import attitudes
import propositions
import semantic_content
import truth_theories
import rules
import saying_showing
import extended_mind
import other_minds
import aesthetic_experience
import newcomb
import selection
import science_values
import panpsychism
import idealism
import wager
import skeptic_responses
import logic
import foundations
import metaphilosophy
import survival
import hard_problem
import ontological
import moral_argument
import necessity
import interlevel
import conscious_beings
import practical_reason
import free_speech
import assisted_dying
import drug_laws
import immigration
import war
import giving
import guns
import affirmative
import minimum_wage
import wealth_tax
import basic_income
import trade
import healthcare
import climate
import surveillance
import policing
import inheritance
import billionaires
import rent_control
import automation
import gouging
import epistocracy
import compulsory_voting
import nationalism
import disobedience
import political_violence
import term_limits
import reparations
import school_choice
import public_theology
import social_media
import family_policy
import cancel_culture
from lattice import hitting_sets, joint_conflicts
from report import ordered

CLUSTERS = [freewill, mind, metaethics, theology, epistemology, time_fatalism, identity, mathematics, punishment, ethics, death, laws, moral_luck, science, language, justice, politics, action, composition, vagueness, aesthetics, finetuning, truth, causation, population, persistence, machine_minds, euthyphro, libet, lucas_penrose, veil, hedonism, reference, modality, induction, mctaggart, molinism,
            knowledge_analysis, justification, regress, contextualism, apriori, credence, disagreement, sleeping_beauty,
            double_effect, virtue, particularism, ought_can, normative, meaning_of_life, wellbeing, capital,
            animals, abortion, enhancement, environment,
            communitarianism, selfownership, capitalism, law, gender, gender_categories, race, race_categories, ideal,
            properties, forms, sufficient_reason, quantum, spacetime, time_travel, coincidence, metaontology, transcendental, continuum,
            perception, intentionality, attitudes, propositions, semantic_content, truth_theories, rules,
            saying_showing, extended_mind, other_minds, aesthetic_experience, newcomb, selection,
            science_values, panpsychism,
            idealism, wager, skeptic_responses, logic, foundations, metaphilosophy, survival,
            hard_problem, ontological, moral_argument, necessity, interlevel, conscious_beings, practical_reason,
            free_speech, assisted_dying, drug_laws, immigration,
            war, giving, guns, affirmative,
            minimum_wage, wealth_tax, basic_income, trade,
            healthcare, climate, surveillance, policing,
            inheritance, billionaires, rent_control, automation,
            gouging, epistocracy, compulsory_voting, nationalism,
            disobedience, political_violence, term_limits, reparations,
            school_choice, public_theology, social_media, family_policy, cancel_culture]
IDS = {c: frozenset(a.id for a in c.AXIOMS) for c in CLUSTERS}
ORDER = list(dict.fromkeys(a.id for c in CLUSTERS for a in c.AXIOMS))
BIT = {x: 1 << i for i, x in enumerate(ORDER)}


def mask(ids):
    """Bitmask of axiom ids (bit i = ORDER[i]): subset tests become one AND."""
    return sum(BIT[x] for x in ids)


MASK = {c: mask(IDS[c]) for c in CLUSTERS}


def spans(conflict):
    """Smallest group of clusters whose axioms cover the conflict. Only
    clusters that share an axiom with the conflict can be in it."""
    m = mask(conflict)
    candidates = [c for c in CLUSTERS if m & MASK[c]]
    for size in range(1, len(candidates) + 1):
        for group in combinations(candidates, size):
            if m & ~sum_masks(group) == 0:
                return [c.__name__ for c in group]


def sum_masks(group):
    """Union of the clusters' axiom masks."""
    union = 0
    for c in group:
        union |= MASK[c]
    return union


def essential(local, kept, dropped):
    """Kept axioms without which some dropped axiom could come back."""
    def consistent(s):
        return not any(c <= s for c in local)
    return frozenset(k for k in kept for d in dropped if consistent(kept - {k} | {d}))


def named_views(cluster, found):
    """(name, dropped ids, essential ids) for each named position."""
    local = [c for c in found if c <= IDS[cluster]]
    views = []
    for dropped in sorted(hitting_sets(local), key=lambda h: ordered(h, ORDER)):
        name = cluster.NAME(dropped)
        if name != "unnamed":
            views.append((name, dropped, essential(local, IDS[cluster] - dropped, dropped)))
    return views


def show_cross(found):
    cross = [c for c in found if not any(c <= IDS[k] for k in CLUSTERS)]
    print(f"\nCROSS-CLUSTER CONFLICTS ({len(cross)}): found in no single cluster")
    for c in sorted(cross, key=lambda c: (len(c), ordered(c, ORDER))):
        print(f"  [{' + '.join(spans(c))}]  {{ {ordered(c, ORDER)} }}")


def show_clashes(found, views):
    """Two views clash if their essential commitments are jointly inconsistent.
    Only conflicts inside the two clusters' axioms can matter for a pair."""
    print("\nNAMED VIEWS THAT CANNOT BE HELD TOGETHER")
    masks = [mask(c) for c in found]
    needs = {c: [(name, mask(need)) for name, _, need in views[c]] for c in CLUSTERS}
    for a, b in combinations(CLUSTERS, 2):
        outside = ~(MASK[a] | MASK[b])
        relevant = [m for m in masks if not m & outside]
        for name_a, name_b in clashing(needs[a], needs[b], relevant):
            print(f"  {name_a}  ✗  {name_b}")


def clashing(needs_a, needs_b, relevant):
    """Pairs of view names whose joined needs contain a relevant conflict."""
    for name_a, need_a in needs_a:
        for name_b, need_b in needs_b:
            both = need_a | need_b
            if any(m & both == m for m in relevant):
                yield name_a, name_b


def show_disagreements(found, by_cluster):
    """Per axiom: views that need it vs views (in other clusters) that drop it."""
    views = [(c, v) for c in CLUSTERS for v in by_cluster[c]]
    print("\nDIRECT DISAGREEMENTS: axioms some views need and others drop")
    for axiom in ORDER:
        need = {(c, v[0]) for c, v in views if axiom in v[2]}
        drop = {(c, v[0]) for c, v in views if axiom in v[1]}
        if not any(a != b for a, _ in need for b, _ in drop):
            continue
        print(f"\n  {axiom}")
        print("    needed by:  " + "; ".join(sorted({n for _, n in need})))
        print("    dropped by: " + "; ".join(sorted({n for _, n in drop})))


def check_names():
    """A shared atom or axiom name must mean the same thing in every cluster."""
    meaning = {}
    for c in CLUSTERS:
        items = list(c.ATOMS.items()) + [(a.id, a) for a in c.AXIOMS]
        for name, value in items:
            if meaning.setdefault(name, value) != value:
                raise SystemExit(f"{name} means two things: {meaning[name]!r} / {value!r}")


def report():
    check_names()
    found = joint_conflicts([(list(c.ATOMS), c.AXIOMS) for c in CLUSTERS])
    atoms = {a for c in CLUSTERS for a in c.ATOMS}
    from twins import bases
    by_id = {a.id: a for c in CLUSTERS for a in c.AXIOMS}
    n_base = sum(not b for b in bases([frozenset(k) for k in found], by_id))
    print(f"Joint map: {len(CLUSTERS)} clusters, {len(ORDER)} axioms, {len(atoms)} atoms, "
          f"{len(found)} conflicts ({n_base} base conflicts; the rest are variants that "
          f"reach a base conflict through stronger claims, see twins.py)")
    show_cross(found)
    views = {c: named_views(c, found) for c in CLUSTERS}
    show_clashes(found, views)
    show_disagreements(found, views)


if __name__ == "__main__":
    report()
