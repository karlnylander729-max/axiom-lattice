"""First-order formulas over one sort: AST, parser, printer, checks.

Surface syntax (lowest precedence first):
  A <-> B   (left-associative)
  A -> B    (right-associative)
  A or B,  A and B,  not A
  forall x. A,  exists x y. A   (the body extends as far right as it can)
  P(t1, ..., tn),  p (a 0-ary predicate),  t1 = t2,  t1 != t2,  (A)
The symbols ↔ → ∨ ∧ ¬ ∀ ∃ ≠ are accepted for the words and for !=.
t1 != t2 is not (t1 = t2).
A term is a variable (one lowercase letter, then digits: x, y2), a
constant (any other name: we, god, the_actual_world) or a function
term f(t1, ..., tn) (uninterpreted; values are things).
"""
import re
from dataclasses import dataclass

VAR = re.compile(r"[a-z][0-9]*$")
TOKEN = re.compile(r"\s*(<->|->|!=|[↔→∨∧¬∀∃≠=(),.]|[A-Za-z_][A-Za-z0-9_]*)")
SYMBOLS = {"↔": "<->", "→": "->", "∨": "or", "∧": "and", "¬": "not",
           "∀": "forall", "∃": "exists", "≠": "!="}
KEYWORDS = {"not", "and", "or", "forall", "exists"}
PREC = {"<->": 1, "->": 2, "or": 3, "and": 4}


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Const:
    name: str


@dataclass(frozen=True)
class Func:
    """A function term f(t1, ..., tn), n >= 1."""
    name: str
    args: tuple


@dataclass(frozen=True)
class Eq:
    left: object  # a term
    right: object  # a term


@dataclass(frozen=True)
class Pred:
    name: str
    args: tuple = ()


@dataclass(frozen=True)
class Not:
    body: object


@dataclass(frozen=True)
class Bin:
    op: str  # one of PREC
    left: object
    right: object


@dataclass(frozen=True)
class Quant:
    kind: str  # "forall" or "exists"
    var: str
    body: object


def term(name):
    return Var(name) if VAR.match(name) else Const(name)


# --- parser ---------------------------------------------------------------

def tokens(text):
    out, pos, text = [], 0, text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError(f"bad formula at {text[pos:]!r}")
        out.append(SYMBOLS.get(m.group(1), m.group(1)))
        pos = m.end()
    return out


def parse(text):
    """Parse the surface syntax into a formula."""
    p = _Parser(tokens(text))
    f = p.iff()
    if p.peek() is not None:
        raise ValueError(f"unexpected {p.peek()!r} in {text!r}")
    return f


class _Parser:
    def __init__(self, toks):
        self.toks, self.i = toks, 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def take(self, want=None):
        tok = self.peek()
        if tok is None or (want and tok != want):
            raise ValueError(f"expected {want or 'more input'}, got {tok!r}")
        self.i += 1
        return tok

    def iff(self):
        left = self.implies()
        while self.peek() == "<->":
            self.take()
            left = Bin("<->", left, self.implies())
        return left

    def implies(self):
        left = self.disj()
        if self.peek() == "->":
            self.take()
            return Bin("->", left, self.implies())
        return left

    def disj(self):
        left = self.conj()
        while self.peek() == "or":
            self.take()
            left = Bin("or", left, self.conj())
        return left

    def conj(self):
        left = self.unary()
        while self.peek() == "and":
            self.take()
            left = Bin("and", left, self.unary())
        return left

    def unary(self):
        tok = self.peek()
        if tok == "not":
            self.take()
            return Not(self.unary())
        if tok in ("forall", "exists"):
            return self.quant()
        if tok == "(":
            self.take()
            f = self.iff()
            self.take(")")
            return f
        return self.atom()

    def quant(self):
        kind, names = self.take(), []
        while self.peek() != ".":
            name = self.take()
            if not VAR.match(name):
                raise ValueError(f"{name!r} is not a variable (x, y, z1, ...)")
            names.append(name)
        self.take(".")
        if not names:
            raise ValueError(f"{kind} binds no variable")
        body = self.iff()
        for name in reversed(names):
            body = Quant(kind, name, body)
        return body

    def atom(self):
        """P(terms), p, or t1 = t2 / t1 != t2."""
        name = self.name()
        args = self.args() if self.peek() == "(" else ()
        if self.peek() not in ("=", "!="):
            return Pred(name, args)
        left = Func(name, args) if args else term(name)
        op = self.take()
        eq = Eq(left, self.term())
        return eq if op == "=" else Not(eq)

    def args(self):
        self.take("(")
        out = [self.term()]
        while self.peek() == ",":
            self.take()
            out.append(self.term())
        self.take(")")
        return tuple(out)

    def term(self):
        name = self.name()
        return Func(name, self.args()) if self.peek() == "(" else term(name)

    def name(self):
        tok = self.take()
        if tok in KEYWORDS or not (tok[0].isalpha() or tok[0] == "_"):
            raise ValueError(f"expected a name, got {tok!r}")
        return tok


# --- printer --------------------------------------------------------------

def prec(f):
    if isinstance(f, Bin):
        return PREC[f.op]
    return {Quant: 0, Not: 5, Pred: 6, Eq: 6}[type(f)]


def needs_parens(parent, child, right=False):
    """True if child, printed under parent, needs brackets to parse back."""
    if isinstance(child, Quant):
        return True
    if isinstance(parent, Not):
        return prec(child) < prec(parent)
    cp, pp = prec(child), prec(parent)
    same_side = right == (parent.op != "->")  # the side that needs brackets
    return cp < pp or (cp == pp and same_side)


def show_term(t):
    if isinstance(t, Func):
        return f"{t.name}({', '.join(show_term(a) for a in t.args)})"
    return t.name


def show(f):
    """The formula in the ASCII surface syntax; parse(show(f)) == f."""
    if isinstance(f, Pred):
        if not f.args:
            return f.name
        return f"{f.name}({', '.join(show_term(a) for a in f.args)})"
    if isinstance(f, Eq):
        return f"{show_term(f.left)} = {show_term(f.right)}"
    if isinstance(f, Quant):
        return f"{f.kind} {f.var}. {show(f.body)}"
    if isinstance(f, Not) and isinstance(f.body, Eq):
        return f"{show_term(f.body.left)} != {show_term(f.body.right)}"
    if isinstance(f, Not):
        return f"not {_child(f, f.body)}"
    return f"{_child(f, f.left)} {f.op} {_child(f, f.right, True)}"


def _child(parent, child, right=False):
    text = show(child)
    return f"({text})" if needs_parens(parent, child, right) else text


# --- structure ------------------------------------------------------------

def term_vars(t):
    if isinstance(t, Func):
        return frozenset().union(*(term_vars(a) for a in t.args))
    return frozenset([t.name]) if isinstance(t, Var) else frozenset()


def term_consts(t):
    if isinstance(t, Func):
        return set().union(*(term_consts(a) for a in t.args))
    return {t.name} if isinstance(t, Const) else set()


def terms_of(f):
    """The argument terms of an atomic formula."""
    return f.args if isinstance(f, Pred) else (f.left, f.right)


def free_vars(f):
    if isinstance(f, (Pred, Eq)):
        return frozenset().union(*(term_vars(a) for a in terms_of(f)))
    if isinstance(f, Not):
        return free_vars(f.body)
    if isinstance(f, Bin):
        return free_vars(f.left) | free_vars(f.right)
    return free_vars(f.body) - {f.var}


def _bound_and_free(f):
    """Every variable name that occurs in f, bound or free."""
    if isinstance(f, (Pred, Eq)):
        return set(free_vars(f))
    if isinstance(f, Quant):
        return {f.var} | _bound_and_free(f.body)
    if isinstance(f, Not):
        return _bound_and_free(f.body)
    return _bound_and_free(f.left) | _bound_and_free(f.right)


def quantifier_depth(f):
    """The deepest nesting of quantifiers in f."""
    if isinstance(f, (Pred, Eq)):
        return 0
    if isinstance(f, Quant):
        return 1 + quantifier_depth(f.body)
    if isinstance(f, Not):
        return quantifier_depth(f.body)
    return max(quantifier_depth(f.left), quantifier_depth(f.right))


def fresh(name, taken):
    i = 1
    while f"{name[0]}{i}" in taken:
        i += 1
    return f"{name[0]}{i}"


def substitute_term(s, var, t):
    """Term s with term t for the variable var."""
    if isinstance(s, Func):
        return Func(s.name, tuple(substitute_term(a, var, t) for a in s.args))
    return t if s == Var(var) else s


def substitute(f, var, t):
    """f with term t for the free variable var; renames bound variables
    that would capture a variable of t."""
    if isinstance(f, Pred):
        return Pred(f.name, tuple(substitute_term(a, var, t) for a in f.args))
    if isinstance(f, Eq):
        return Eq(substitute_term(f.left, var, t), substitute_term(f.right, var, t))
    if isinstance(f, Not):
        return Not(substitute(f.body, var, t))
    if isinstance(f, Bin):
        return Bin(f.op, substitute(f.left, var, t), substitute(f.right, var, t))
    if f.var == var or var not in free_vars(f.body):
        return f
    if f.var in term_vars(t):
        new = fresh(f.var, _bound_and_free(f.body) | {var} | term_vars(t))
        body = substitute(f.body, f.var, Var(new))
        return Quant(f.kind, new, substitute(body, var, t))
    return Quant(f.kind, f.var, substitute(f.body, var, t))


def _uses(f):
    """Every (predicate name, arity) occurrence in f."""
    if isinstance(f, Pred):
        return [(f.name, len(f.args))]
    if isinstance(f, Eq):
        return []
    if isinstance(f, (Not, Quant)):
        return _uses(f.body)
    return _uses(f.left) + _uses(f.right)


def _term_fn_uses(t):
    if not isinstance(t, Func):
        return []
    return [(t.name, len(t.args))] + [u for a in t.args for u in _term_fn_uses(a)]


def _fn_uses(f):
    """Every (function name, arity) occurrence in f."""
    if isinstance(f, (Pred, Eq)):
        return [u for a in terms_of(f) for u in _term_fn_uses(a)]
    if isinstance(f, (Not, Quant)):
        return _fn_uses(f.body)
    return _fn_uses(f.left) + _fn_uses(f.right)


def _arities(uses, kind):
    found = {}
    for name, arity in uses:
        if found.setdefault(name, arity) != arity:
            raise ValueError(f"{kind} {name} used with arity {found[name]} and {arity}")
    return found


def predicates_used(f):
    """Map name -> arity. Raise ValueError if one name has two arities."""
    return _arities(_uses(f), "predicate")


def functions_used(f):
    """Map function name -> arity. Raise ValueError if one name has two arities."""
    return _arities(_fn_uses(f), "function")


def constants(f):
    if isinstance(f, (Pred, Eq)):
        return set().union(*(term_consts(a) for a in terms_of(f)))
    if isinstance(f, (Not, Quant)):
        return constants(f.body)
    return constants(f.left) | constants(f.right)


def _signature_problems(uses, signature, kind):
    problems = []
    for name, arity in dict.fromkeys(uses):
        if name not in signature:
            problems.append(f"unknown {kind} {name}")
        elif signature[name] != arity:
            problems.append(f"{name} takes {signature[name]} argument(s), given {arity}")
    return problems


def check(f, signature, functions=None):
    """Problems with f as a sentence over signature {name: arity} and
    functions {name: arity}; [] if none."""
    problems = _signature_problems(_uses(f), signature, "predicate")
    problems += _signature_problems(_fn_uses(f), functions or {}, "function")
    for var in sorted(free_vars(f)):
        problems.append(f"free variable {var}")
    return problems
