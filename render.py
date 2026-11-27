"""Formula strings as logical structure: parse, evaluate, render as English.

Grammar (lowest precedence first): A → B (right-associative), A ∨ B,
A ∧ B, ¬A, (A), atom. Rendering keeps atoms as [Name] so each can be
expanded into its dictionary text.
"""
import re

TOKEN = re.compile(r"\s*(→|∨|∧|¬|\(|\)|[A-Za-z]+)")


def tokens(formula):
    out, pos = [], 0
    formula = formula.strip()
    while pos < len(formula):
        m = TOKEN.match(formula, pos)
        if not m:
            raise ValueError(f"bad formula at {formula[pos:]!r}")
        out.append(m.group(1))
        pos = m.end()
    return out


def parse(formula):
    """Return a tree: ("atom", name) | ("not", t) | (op, left, right)."""
    toks = tokens(formula)
    tree, rest = _implies(toks)
    if rest:
        raise ValueError(f"trailing tokens {rest} in {formula!r}")
    return tree


def _implies(toks):
    left, toks = _or(toks)
    if toks and toks[0] == "→":
        right, toks = _implies(toks[1:])
        return ("implies", left, right), toks
    return left, toks


def _binary(toks, symbol, name, lower):
    left, toks = lower(toks)
    while toks and toks[0] == symbol:
        right, toks = lower(toks[1:])
        left = (name, left, right)
    return left, toks


def _or(toks):
    return _binary(toks, "∨", "or", _and)


def _and(toks):
    return _binary(toks, "∧", "and", _not)


def _not(toks):
    if toks and toks[0] == "¬":
        inner, toks = _not(toks[1:])
        return ("not", inner), toks
    if toks and toks[0] == "(":
        inner, toks = _implies(toks[1:])
        if not toks or toks[0] != ")":
            raise ValueError("missing )")
        return inner, toks[1:]
    return ("atom", toks[0]), toks[1:]


def evaluate(tree, world):
    kind = tree[0]
    if kind == "atom":
        return world[tree[1]]
    if kind == "not":
        return not evaluate(tree[1], world)
    a, b = evaluate(tree[1], world), evaluate(tree[2], world)
    return {"and": a and b, "or": a or b, "implies": (not a) or b}[kind]


def english(tree, text=lambda name: f"[{name}]"):
    """Structured English. `text` maps an atom name to how it is shown."""
    kind = tree[0]
    if kind == "atom":
        return text(tree[1])
    if kind == "not":
        return f"it is not the case that {_wrap(tree[1], text)}"
    if kind == "implies":
        return f"if {_wrap(tree[1], text)}, then {_wrap(tree[2], text)}"
    parts = [_wrap(t, text) for t in _chain(tree, kind)]
    return f" {kind} ".join(parts)


def _chain(tree, kind):
    """Flatten A and B and C (same connective) into one list."""
    if tree[0] != kind:
        return [tree]
    return _chain(tree[1], kind) + _chain(tree[2], kind)


def _wrap(tree, text):
    inner = english(tree, text)
    return inner if tree[0] in ("atom", "not") else f"({inner})"


def atoms_in(tree):
    if tree[0] == "atom":
        return {tree[1]}
    return set().union(*(atoms_in(t) for t in tree[1:]))
