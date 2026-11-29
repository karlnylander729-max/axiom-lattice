"""Find a finite model of the meaning postulates and save it as the
consistency witness (engine/postulate_model.json, checked by
test_meaning_postulates_have_a_model by direct evaluation).

Z3 with an uninterpreted sort often answers "unknown" once function
terms meet quantifiers. Here every quantifier is expanded over an
enumerated domain of n elements, so each size is a finite, decidable
problem. Run after changing postulates: uv run python -m engine.witness
"""
import itertools
import json
from pathlib import Path

import z3

from .atoms import postulate_sentences
from .logic import Bin, Eq, Func, Not, Pred, parse
from .solver import Z3_OP, Model

OUT = Path(__file__).parent / "postulate_model.json"


class Grounder:
    """Translate sentences to Z3 over a domain of n enumerated elements."""

    def __init__(self, n):
        self.sort, self.elems = z3.EnumSort(f"T{n}", [f"e{i}" for i in range(n)])
        self.preds, self.consts, self.funcs = {}, {}, {}

    def term(self, t, env):
        if isinstance(t, Func):
            sig = [self.sort] * (len(t.args) + 1)
            fn = self.funcs.setdefault(t.name, z3.Function(f"f!{t.name}", *sig))
            return fn(*[self.term(a, env) for a in t.args])
        if t.name in env:
            return env[t.name]
        return self.consts.setdefault(t.name, z3.Const(f"c!{t.name}", self.sort))

    def pred(self, f, env):
        if f.name not in self.preds:
            sig = [self.sort] * len(f.args) + [z3.BoolSort()]
            self.preds[f.name] = (len(f.args), z3.Function(f"p!{f.name}", *sig))
        fn = self.preds[f.name][1]
        return fn(*[self.term(t, env) for t in f.args]) if f.args else fn()

    def go(self, f, env):
        if isinstance(f, Pred):
            return self.pred(f, env)
        if isinstance(f, Eq):
            return self.term(f.left, env) == self.term(f.right, env)
        if isinstance(f, Not):
            return z3.Not(self.go(f.body, env))
        if isinstance(f, Bin):
            return Z3_OP[f.op](self.go(f.left, env), self.go(f.right, env))
        parts = [self.go(f.body, {**env, f.var: e}) for e in self.elems]
        return z3.And(parts) if f.kind == "forall" else z3.Or(parts)

    def table(self, m):
        """The model as JSON-ready tables."""
        ev = lambda x: str(m.eval(x, model_completion=True))
        tuples = lambda k: itertools.product(self.elems, repeat=k)
        holds = {p: [list(map(str, a)) for a in tuples(k) if z3.is_true(m.eval(fn(*a), model_completion=True))]
                 for p, (k, fn) in self.preds.items()}
        funcs = {f: [[list(map(str, a)), ev(fn(*a))] for a in tuples(fn.arity())] for f, fn in self.funcs.items()}
        return {"domain": [str(e) for e in self.elems], "names": {c: ev(z) for c, z in self.consts.items()},
                "arity": {p: k for p, (k, _) in self.preds.items()}, "holds": holds, "funcs": funcs}


def find(sentences, max_size=8):
    """(size, table) of the smallest model up to max_size, or (None, None)."""
    for n in range(1, max_size + 1):
        g, s = Grounder(n), z3.Solver()
        for p in sentences:
            s.add(g.go(parse(p), {}))
        if s.check() == z3.sat:
            return n, g.table(s.model())
    return None, None


def load(path=OUT):
    d = json.loads(Path(path).read_text())
    return Model(tuple(d["domain"]), d["names"], {p: {tuple(t) for t in ts} for p, ts in d["holds"].items()},
                 d["arity"], {f: {tuple(a): v for a, v in tab} for f, tab in d["funcs"].items()})


if __name__ == "__main__":
    ps = postulate_sentences()
    size, table = find(ps)
    assert table, "no model up to 8 elements"
    OUT.write_text(json.dumps(table, indent=0))
    failed = [p for p in ps if not load().satisfies(parse(p))]
    print(f"model with {size} elements; {len(ps)} postulates; failed by direct check: {failed}")
