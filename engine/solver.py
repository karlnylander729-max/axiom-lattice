"""Z3 bridge: consequence, consistency, minimal conflicts, equivalence.

One uninterpreted sort Thing (never empty, as in classical logic).
Predicates become Z3 functions to Bool; constants become Thing constants;
function terms become uninterpreted Z3 functions to Thing; = is Z3 ==.
First-order consequence is undecidable, so every check is bounded by a
timeout. "proved" and "refuted" come only from an unsat answer; anything
else is "open". A countermodel is reported only after it is checked
again, outside Z3, on its finite domain.
"""
import itertools
import time
from dataclasses import dataclass, field

import z3

from .logic import Bin, Const, Eq, Func, Not, Pred, Quant, free_vars, parse, quantifier_depth

Z3_OP = {"and": z3.And, "or": z3.Or, "->": z3.Implies, "<->": lambda a, b: a == b}


@dataclass
class Model:
    """A finite structure: domain names, constant values, predicate extensions,
    function tables."""
    domain: tuple
    names: dict  # constant -> element
    holds: dict  # predicate -> set of argument tuples (0-ary: {()} if true)
    arity: dict  # predicate -> number of arguments
    funcs: dict = field(default_factory=dict)  # function -> {argument tuple: element}

    def value(self, t, env):
        if isinstance(t, Func):
            return self.funcs[t.name][tuple(self.value(a, env) for a in t.args)]
        return env[t.name] if t.name in env else self.names[t.name]

    def satisfies(self, f, env=None):
        env = env or {}
        if isinstance(f, Pred):
            return tuple(self.value(t, env) for t in f.args) in self.holds[f.name]
        if isinstance(f, Eq):
            return self.value(f.left, env) == self.value(f.right, env)
        if isinstance(f, Not):
            return not self.satisfies(f.body, env)
        if isinstance(f, Quant):
            each = (self.satisfies(f.body, {**env, f.var: d}) for d in self.domain)
            return all(each) if f.kind == "forall" else any(each)
        a, b = self.satisfies(f.left, env), self.satisfies(f.right, env)
        return {"and": a and b, "or": a or b, "->": not a or b, "<->": a == b}[f.op]

    def __str__(self):
        lines = [f"domain: {', '.join(self.domain)}"]
        lines += [f"{c} = {e}" for c, e in sorted(self.names.items())]
        for p, ext in sorted(self.holds.items()):
            if self.arity[p] == 0:
                lines.append(f"{p}: {'true' if ext else 'false'}")
            else:
                cells = sorted(_cell(t) for t in ext)
                lines.append(f"{p}: {', '.join(cells) or '(none)'}")
        for fn, table in sorted(self.funcs.items()):
            cells = sorted(f"{_cell(args)} -> {v}" for args, v in table.items())
            lines.append(f"{fn}: {', '.join(cells)}")
        return "\n".join(lines)


def _cell(t):
    return t[0] if len(t) == 1 else f"({', '.join(t)})"


@dataclass
class Result:
    status: str  # "proved", "refuted" or "open"
    support: tuple = ()  # premises used, minimal where Z3 could tell
    countermodel: Model = None
    notes: list = field(default_factory=list)


def sentence(s):
    """A closed formula from a string or a formula."""
    f = parse(s) if isinstance(s, str) else s
    if free_vars(f):
        raise ValueError(f"free variable(s) {sorted(free_vars(f))} in {s!r}")
    return f


class Translator:
    """Formulas to Z3 terms over one shared signature."""

    def __init__(self):
        self.thing = z3.DeclareSort("Thing")
        self.preds, self.consts, self.funcs = {}, {}, {}

    def pred(self, name, arity):
        if name not in self.preds:
            sorts = [self.thing] * arity + [z3.BoolSort()]
            self.preds[name] = (arity, z3.Function(f"p!{name}", *sorts))
        if self.preds[name][0] != arity:
            raise ValueError(f"{name} used with arity {self.preds[name][0]} and {arity}")
        return self.preds[name][1]

    def func(self, name, arity):
        if name not in self.funcs:
            sorts = [self.thing] * (arity + 1)
            self.funcs[name] = (arity, z3.Function(f"f!{name}", *sorts))
        if self.funcs[name][0] != arity:
            raise ValueError(f"function {name} used with arity {self.funcs[name][0]} and {arity}")
        return self.funcs[name][1]

    def term(self, t, env):
        if isinstance(t, Func):
            fn = self.func(t.name, len(t.args))
            return fn(*[self.term(a, env) for a in t.args])
        if isinstance(t, Const):
            return self.consts.setdefault(t.name, z3.Const(f"c!{t.name}", self.thing))
        return env[t.name]

    def formula(self, f, env=None):
        env = env or {}
        if isinstance(f, Pred):
            fn = self.pred(f.name, len(f.args))
            return fn(*[self.term(t, env) for t in f.args]) if f.args else fn()
        if isinstance(f, Eq):
            return self.term(f.left, env) == self.term(f.right, env)
        if isinstance(f, Not):
            return z3.Not(self.formula(f.body, env))
        if isinstance(f, Bin):
            return Z3_OP[f.op](self.formula(f.left, env), self.formula(f.right, env))
        v = z3.Const(f"v!{f.var}!{len(env)}", self.thing)
        body = self.formula(f.body, {**env, f.var: v})
        return (z3.ForAll if f.kind == "forall" else z3.Exists)([v], body)

    def model(self, m):
        """Read a Z3 model back as a finite Model."""
        universe = m.get_universe(self.thing) or [
            m.eval(z3.Const("e!any", self.thing), model_completion=True)]
        name = {str(e): f"e{i}" for i, e in enumerate(universe)}

        def ev(x):
            return m.eval(x, model_completion=True)
        names = {c: name[str(ev(z))] for c, z in self.consts.items()}
        holds, arities, funcs = {}, {}, {}
        for p, (arity, fn) in self.preds.items():
            arities[p] = arity
            holds[p] = {tuple(name[str(e)] for e in args)
                        for args in itertools.product(universe, repeat=arity)
                        if z3.is_true(ev(fn(*args)))}
        for f, (arity, fn) in self.funcs.items():
            funcs[f] = {tuple(name[str(e)] for e in args): name[str(ev(fn(*args)))]
                        for args in itertools.product(universe, repeat=arity)}
        return Model(tuple(name.values()), names, holds, arities, funcs)


class Checker:
    """Sentences behind on/off switches in one solver, plus a fixed extra."""

    def __init__(self, sentences, extra=None, timeout_ms=2000):
        self.tr = Translator()
        self.solver = z3.Solver()
        self.solver.set("timeout", timeout_ms)
        self.lits = [z3.Bool(f"s!{i}") for i in range(len(sentences))]
        for lit, s in zip(self.lits, sentences):
            self.solver.add(z3.Implies(lit, self.tr.formula(sentence(s))))
        if extra is not None:
            self.solver.add(self.tr.formula(extra))
        self.index = {str(lit): i for i, lit in enumerate(self.lits)}

    def check(self, idx):
        return self.solver.check(*[self.lits[i] for i in idx])

    def core(self):
        return sorted(self.index[str(lit)] for lit in self.solver.unsat_core())

    def shrink(self):
        """After an unsat check: (core reduced by deletion, minimal?)."""
        keep, exact = self.core(), True
        for i in list(keep):
            if i not in keep:
                continue
            trial = [j for j in keep if j != i]
            r = self.check(trial)
            if r == z3.unsat:
                core = set(self.core())
                keep = [j for j in trial if j in core]
            elif r == z3.unknown:
                exact = False
        return keep, exact

    def grow(self, idx):
        """Add sentences to a satisfiable set while it stays satisfiable."""
        idx = list(idx)
        for j in range(len(self.lits)):
            if j not in idx and self.check(idx + [j]) == z3.sat:
                idx.append(j)
        return idx


CHECK_BUDGET = 10 ** 6  # domain size ** quantifier depth, per sentence


def _countermodel(checker, premises, goal):
    """The model of premises and not-goal, if it checks out on its own.
    None if it fails, or if checking it would take more than CHECK_BUDGET steps."""
    m = checker.tr.model(checker.solver.model())
    every = [sentence(p) for p in premises] + [goal]
    if max(len(m.domain) ** quantifier_depth(f) for f in every) > CHECK_BUDGET:
        return None
    ok = all(m.satisfies(f) for f in every[:-1]) and not m.satisfies(goal)
    return m if ok else None


def prove(premises, goal, timeout_ms=2000):
    """Does goal follow from premises (proved), its negation (refuted), or neither?"""
    goal = sentence(goal)
    every = range(len(premises))
    pro = Checker(premises, Not(goal), timeout_ms)
    first = pro.check(every)
    if first == z3.unsat:
        return _supported("proved", premises, pro.shrink())
    con = Checker(premises, goal, timeout_ms)
    if con.check(every) == z3.unsat:
        return _supported("refuted", premises, con.shrink())
    if first != z3.sat:
        return Result("open", notes=["no answer within the timeout"])
    m = _countermodel(pro, premises, goal)
    notes = [] if m else ["Z3 model did not check out on its finite domain, or was too large to check"]
    return Result("open", countermodel=m, notes=notes)


def _supported(status, premises, shrunk):
    keep, exact = shrunk
    notes = [] if exact else ["support may not be minimal (timeouts)"]
    return Result(status, tuple(premises[i] for i in keep), notes=notes)


def consistent(sentences, timeout_ms=2000):
    """(True, model) | (False, minimal inconsistent subset) | (None, None)."""
    c = Checker(sentences, timeout_ms=timeout_ms)
    r = c.check(range(len(sentences)))
    if r == z3.sat:
        return True, c.tr.model(c.solver.model())
    if r == z3.unsat:
        return False, tuple(sentences[i] for i in c.shrink()[0])
    return None, None


def minimal_conflicts(sentences, limit=10, timeout_ms=2000, budget_ms=20000):
    """Minimal inconsistent subsets (MARCO), at most limit, within budget_ms.
    Sets whose minimality a timeout left unproved are not reported."""
    c = Checker(sentences, timeout_ms=timeout_ms)
    seeds = z3.Solver()
    found, stop = [], time.monotonic() + budget_ms / 1000
    while len(found) < limit and time.monotonic() < stop and seeds.check() == z3.sat:
        seed = _seed(seeds.model(), c.lits)
        r = c.check(seed)
        if r == z3.sat:
            outside = [c.lits[j] for j in range(len(c.lits)) if j not in c.grow(seed)]
            seeds.add(z3.Or(outside))
        elif r == z3.unsat:
            keep, exact = c.shrink()
            seeds.add(z3.Or([z3.Not(c.lits[j]) for j in keep]))
            if exact:
                found.append(tuple(sentences[j] for j in keep))
        else:
            seeds.add(z3.Or([z3.Not(c.lits[j]) for j in seed] +
                            [c.lits[j] for j in range(len(c.lits)) if j not in seed]))
    return found


def _seed(m, lits):
    """Indices the map model does not switch off (unassigned counts as on)."""
    return [i for i, lit in enumerate(lits) if not z3.is_false(m.eval(lit))]


def equivalent(a, b, timeout_ms=2000):
    """proved: a and b agree in every model; refuted: they disagree in every
    model; open: neither shown (a countermodel shows where they differ)."""
    return prove([], Bin("<->", sentence(a), sentence(b)), timeout_ms)


def consequences(premises, candidates, timeout_ms=2000):
    """{candidate: Result} for each candidate sentence."""
    return {c: prove(premises, c, timeout_ms) for c in candidates}
