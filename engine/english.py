"""Controlled English for formulas.

A gloss is a template with numbered slots: {"free": "{0} is free",
"causes": "{0} causes {1}"}. A predicate without a gloss prints as
P(a, b). A function term uses a gloss of the same kind ("the Gödel
sentence of {0}") or prints as f(a). Every compound part except a negation or an atom is put in
brackets, so each sentence has exactly one reading. A quantifier's
scope is the bracket or the "if ..., then ..." that follows it.
"""
from .logic import Bin, Eq, Func, Not, Pred, Quant, Var

QUANTIFIER = {"forall": "every thing {} is such that {}",
              "exists": "some thing {} is such that {}"}


def english(f, glosses):
    if isinstance(f, Pred):
        return _atom(f, glosses)
    if isinstance(f, Eq):
        return _same(f, glosses, "is")
    if isinstance(f, Not) and isinstance(f.body, Eq):
        return _same(f.body, glosses, "is not")
    if isinstance(f, Not):
        return f"it is not the case that {_wrap(f.body, glosses)}"
    if isinstance(f, Quant):
        body = f.body
        text = english(body, glosses)
        if isinstance(body, Bin) and body.op != "->":
            text = f"({text})"
        return QUANTIFIER[f.kind].format(f.var, text)
    if f.op == "->":
        return f"if {_wrap(f.left, glosses)}, then {_wrap(f.right, glosses)}"
    if f.op == "<->":
        return f"{_wrap(f.left, glosses)} if and only if {_wrap(f.right, glosses)}"
    parts = [_wrap(p, glosses) for p in _chain(f, f.op)]
    return f" {f.op} ".join(parts)


def _term(t, glosses):
    if isinstance(t, Func):
        args = [_term(a, glosses) for a in t.args]
        if t.name in glosses:
            return glosses[t.name].format(*object_form(glosses[t.name], args))
        return f"{t.name}({', '.join(args)})"
    return t.name if isinstance(t, Var) else t.name.replace("_", " ")


def _same(f, glosses, verb):
    return f"{_term(f.left, glosses)} {verb} the same thing as {_term(f.right, glosses)}"


IRREGULAR = {"is": "are", "has": "have", "does": "do", "was": "were"}


def agree(template, first):
    """Plural verb after the subject 'we': '{0} is free' -> '{0} are free'."""
    head, sep, rest = template.partition(" ")
    if first != "we" or head != "{0}" or not rest:
        return template
    verb, space, tail = rest.partition(" ")
    if verb in IRREGULAR:
        verb = IRREGULAR[verb]
    elif verb.endswith(("ches", "shes", "sses", "xes")):
        verb = verb[:-2]
    elif verb.endswith("s") and not verb.endswith("ss"):
        verb = verb[:-1]
    return f"{head} {verb}{space}{tail}"


def object_form(template, args):
    """'we' in an object place reads 'us': '{0} is available to {1}' -> 'available to us'.
    A place is a subject place when it opens the template or follows 'that '."""
    def subject(k):
        at = template.find("{%d}" % k)
        return at == 0 or template[:at].endswith("that ")
    return ["us" if a == "we" and not subject(k) else a for k, a in enumerate(args)]


def _atom(f, glosses):
    args = [_term(t, glosses) for t in f.args]
    if f.name in glosses:
        return agree(glosses[f.name], args[0] if args else "").format(*object_form(glosses[f.name], args))
    return f"{f.name}({', '.join(args)})" if args else f.name


def _chain(f, op):
    """Flatten A and B and C (one connective) into one list."""
    if not isinstance(f, Bin) or f.op != op:
        return [f]
    return _chain(f.left, op) + _chain(f.right, op)


def _wrap(f, glosses):
    text = english(f, glosses)
    return text if isinstance(f, (Pred, Eq, Not)) else f"({text})"
