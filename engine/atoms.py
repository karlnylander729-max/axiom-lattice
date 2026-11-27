"""The bridge between the atlas and the predicate layer.

Atom definitions, meaning postulates and contested concepts come from
the defs_*.py modules (one per group of subfields). Each module defines:
- DEFS: {atom name: sentence over primitive predicates};
- POSTULATES: [(name, sentence, reason)]: meaning postulates about
  primitives (never a restatement of an atlas axiom);
- CONCEPTS: {concept name: [(label, variable, formula with that free
  variable)]}: competing definitions of a contested concept;
- SKIPPED: {atom name: why it has no definition yet}.
lift() turns an atlas formula (propositional over atoms) into a
first-order sentence by putting each atom's definition in its place;
an atom without a definition stays a 0-ary predicate.
"""
import importlib
import pkgutil
from pathlib import Path

import render
from .logic import Bin, Not, Pred, parse

GROUPS = sorted(m.name for m in pkgutil.iter_modules([str(Path(__file__).parent)])
                if m.name.startswith("defs_"))


def _merge():
    defs, postulates, concepts, skipped = {}, [], {}, {}
    for name in GROUPS:
        mod = importlib.import_module(f"engine.{name}")
        clash = set(defs) & set(mod.DEFS)
        assert not clash, f"atoms defined twice: {clash}"
        defs.update(mod.DEFS)
        postulates += mod.POSTULATES
        concepts.update(mod.CONCEPTS)
        skipped.update(mod.SKIPPED)
    return defs, postulates, concepts, skipped


DEFS, POSTULATES, CONCEPTS, SKIPPED = _merge()
_OPS = {"and": "and", "or": "or", "implies": "->"}


def atom_formula(atom):
    return parse(DEFS[atom]) if atom in DEFS else Pred(atom, ())


def lift(formula):
    """First-order sentence for an atlas formula string."""
    def go(t):
        if t[0] == "atom":
            return atom_formula(t[1])
        if t[0] == "not":
            return Not(go(t[1]))
        return Bin(_OPS[t[0]], go(t[1]), go(t[2]))
    return go(render.parse(formula))


def postulate_sentences():
    return [p for _, p, _ in POSTULATES]
