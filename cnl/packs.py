"""Logic packs: named, removable premises (LANGUAGE.md, "logic as premises").

Each pack maps a compiled problem to FOL premises. Schemas are instantiated
only for the content terms and "most" atoms the problem contains, so every
instance is a premise you can see.
"""
from engine.logic import Bin, Eq, Func, Not, Pred, Quant, Var, substitute, substitute_term
from cnl.atlas_english import _and, close

BELIEVE = "rationally_believe"


def _at(c, w):
    """Formula of content record c at world term w."""
    term, free, wv, phi, tree = c
    return substitute(phi, wv, w)


def _iff(a, b):
    return Bin("<->", a, b)


def _imp(a, b):
    return Bin("->", a, b)


def _gq(name, free):
    return Pred(name, tuple(Var(v) for v in free))


def most(comp):
    """Logic of most/many/few/generic atoms. most(R,B): |R and B| > |R and not B|
    (finite domains); many(R,B): many R are B; few(R,B): few R are B;
    gen(R,B): R are generally B. Only sound schemas."""
    out, items = [], list(comp.most.values())
    for name, x, r, b, free in items:
        m = _gq(name, free)
        if name.startswith(("most", "many")):
            out.append(close(free, Bin("->", m, Quant("exists", x, _and(r, b)))))
        if name.startswith("most"):
            every = _and(Quant("exists", x, r), Quant("forall", x, Bin("->", r, b)))
            out.append(close(free, Bin("->", every, m)))
    for i, (n1, x, r1, b1, f1) in enumerate(items):
        for n2, x2, r2, b2, f2 in items[i + 1:] + items[:i]:
            if f1 == f2 and n1.rstrip("0123456789") == n2.rstrip("0123456789"):
                out += _pair(n1, n2, x, (r1, b1), (substitute(r2, x2, Var(x)),
                                                    substitute(b2, x2, Var(x))), f1)
    return out


def _pair(n1, n2, x, rb1, rb2, free):
    (r1, b1), (r2, b2) = rb1, rb2
    m1, m2, kind = _gq(n1, free), _gq(n2, free), n1.rstrip("0123456789")
    same = Quant("forall", x, Bin("<->", r1, r2))
    up = Quant("forall", x, Bin("->", _and(r1, b1), b2))
    down = Quant("forall", x, Bin("->", _and(r1, b2), b1))
    if kind == "most":
        return [close(free, Bin("->", _and(same, m1, m2), Quant("exists", x, _and(r1, b1, b2)))),
                close(free, Bin("->", _and(same, up, m1), m2))]
    if kind == "many":
        return [close(free, Bin("->", _and(same, up, m1), m2))]
    if kind == "few":
        return [close(free, Bin("->", _and(same, down, m1), m2))]
    clash = Quant("forall", x, Bin("->", _and(r1, b1), Not(b2)))
    return [close(free, Bin("->", _and(same, clash), Not(_and(m1, m2))))]


def _closed_each(comp, make):
    return [close(c[1] + ["u"], make(c[0], _at(c, Var("u")), Var("u")))
            for c in comp.contents.values()]


def _known(t, w, pred="know", who="k"):
    return Pred(pred, (Var(who), t, w))


def pack_factivity(comp):
    return _closed_each(comp, lambda t, p, w: Quant("forall", "k", _imp(_known(t, w), p)))


def pack_truth(comp):
    return _closed_each(comp, lambda t, p, w: _iff(Pred("true", (t, w)), p))


def pack_falsity(comp):
    return _closed_each(comp, lambda t, p, w: _iff(Pred("false", (t, w)), Not(p)))


def pack_gaps(comp):
    """Truth and falsity only one way: a statement may be neither."""
    return _closed_each(comp, lambda t, p, w: _and(_imp(Pred("true", (t, w)), p),
                                                   _imp(Pred("false", (t, w)), Not(p))))


def pack_comprehension(comp):
    """Every content term is a statement and a proposition."""
    return _closed_each(comp, lambda t, p, w: _and(Pred("statement", (t, w)),
                                                   Pred("proposition", (t, w))))


def _with_parts(comp, make):
    out = []
    for name, (ta, tb) in comp.parts.items():
        t, free = comp.contents[name][:2]
        out.append(close(free + ["u"], make(t, ta, tb, Var("u"))))
    return out


def pack_distribution(comp):
    """Knowing a conjunction is knowing each conjunct."""
    return _with_parts(comp, lambda t, a, b, w: Quant("forall", "k", _imp(
        _known(t, w), _and(_known(a, w), _known(b, w)))))


def pack_conjunction(comp):
    """Rational belief is closed under conjunction."""
    return _with_parts(comp, lambda t, a, b, w: Quant("forall", "k", _imp(
        _and(_known(a, w, BELIEVE), _known(b, w, BELIEVE)), _known(t, w, BELIEVE))))


def pack_transparency(comp):
    """Knowing that X is true is knowing X."""
    out = []
    for name, x in comp.about.items():
        t, free = comp.contents[name][:2]
        out.append(close(free + ["u"], Quant("forall", "k", _imp(
            _known(t, Var("u")), _known(x, Var("u"))))))
    return out


def pack_consistency(comp):
    """No one rationally believes what cannot be true."""
    def make(t, p, w):
        c = next(c for c in comp.contents.values() if c[0] == t)
        v = Var("v")
        possible = Quant("exists", "v", _and(Pred("access", (w, v)), _at(c, v)))
        return Quant("forall", "k", _imp(_known(t, w, BELIEVE), possible))
    return _closed_each(comp, make)


def pack_aggregation(comp):
    """Believing of every F that it is G is believing that every F is G."""
    out = []
    for t, free, wv, phi, tree in comp.contents.values():
        if tree[0] != "Pred" or tree[1][0][0] != "Every" or phi.__class__ is not Quant:
            continue
        for u, ufree, _, _, utree in comp.contents.values():
            if _instance_of(utree, tree, comp) and len(ufree) == 1:
                out.append(_aggregate(t, free, wv, phi, u, ufree[0]))
    return out


def _instance_of(utree, tree, comp):
    (f, (np, vp)), (_, (every, vp2)) = utree, tree
    return f == "Pred" and np[0] == "That" and vp == vp2 and \
        np[1][0][0].rsplit("_", 1)[0] == comp.head(every[1][0])


def _aggregate(t, free, wv, phi, u, y):
    x, r = phi.var, phi.body.left
    each = Quant("forall", x, _imp(r, _known(substitute_term(u, y, Var(x)), Var(wv), BELIEVE)))
    return close(free + [wv], Quant("forall", "k", _imp(each, _known(t, Var(wv), BELIEVE))))


def frame(*conds):
    w, v, z = Var("a"), Var("b"), Var("c")
    acc = lambda p, q: Pred("access", (p, q))
    table = {"T": close(["a"], acc(w, w)),
             "4": close(["a", "b", "c"], _imp(_and(acc(w, v), acc(v, z)), acc(w, z))),
             "B": close(["a", "b"], _imp(acc(w, v), acc(v, w)))}
    return lambda comp: [table[c] for c in conds]


def pack_d(comp):
    """Deontic seriality: some world is ideal relative to each world (under
    DILEMMAS: relative to each world and each norm)."""
    if comp.dilemmas:
        return [close(["n", "a"], Quant("exists", "b", Pred("ideal", (Var("n"), Var("a"), Var("b")))))]
    return [Quant("forall", "a", Quant("exists", "b", Pred("ideal", (Var("a"), Var("b")))))]


def pack_agglomeration(comp):
    """Under DILEMMAS: any two norms are jointly met by some norm, so what is
    required separately is required together (and, with D, no dilemmas)."""
    n, m, a, b = (Var(x) for x in "nmab")
    ideal = lambda r: Pred("ideal", (r, a, b))
    meet = Func("meet", (n, m))  # the norm that asks what n and m both ask
    return [close(["n", "m", "a", "b"], _imp(ideal(meet), _and(ideal(n), ideal(m))))]


def pack_nomic(comp):
    """What the laws of nature allow is metaphysically possible, and the actual
    world obeys its own laws."""
    a, b = Var("a"), Var("b")
    return [close(["a", "b"], _imp(Pred("nomic", (a, b)), Pred("access", (a, b)))),
            close(["a"], Pred("nomic", (a, a)))]


def pack_success(comp):
    """The closest A-worlds are A-worlds."""
    return _closed_each(comp, lambda t, p, w: Quant("forall", "v", _imp(
        Pred("closest", (w, t, Var("v"))), substitute(p, w.name, Var("v")))))


def pack_centering(comp):
    """If A is true at w, w is the one closest A-world."""
    def make(t, p, w):
        v = Var("v")
        return _imp(p, _and(Pred("closest", (w, t, w)), Quant("forall", "v", _imp(
            Pred("closest", (w, t, v)), Eq(v, w)))))
    return _closed_each(comp, make)


def pack_stalnaker(comp):
    """At most one closest A-world, and one exists when A is possible."""
    def make(t, p, w):
        v, z = Var("v"), Var("z")
        c = next(c for c in comp.contents.values() if c[0] == t)
        unique = close(["v", "z"], _imp(_and(Pred("closest", (w, t, v)),
                                             Pred("closest", (w, t, z))), Eq(v, z)))
        possible = Quant("exists", "v", _and(Pred("access", (w, v)), _at(c, v)))
        return _and(unique, _imp(possible, Quant("exists", "v", Pred("closest", (w, t, v)))))
    return _closed_each(comp, make)


def pack_arithmetic(comp):
    """One is a number, successors of numbers are numbers, and induction
    for every one-variable content the problem contains."""
    from engine.logic import Const, Func
    one, n, w = Const("one"), Var("n"), Var("u")
    num = lambda t: Pred("number", (t, w))
    out = [close(["u"], num(one)),
           close(["u", "n"], _imp(num(n), num(Func("succ", (n,)))))]
    for t, free, wv, phi, tree in comp.contents.values():
        if len(free) != 1:
            continue
        for psi in (phi, Not(phi)):
            at = lambda term: substitute(substitute(psi, wv, w), free[0], term)
            step = Quant("forall", "n", _imp(_and(num(n), at(n)), at(Func("succ", (n,)))))
            out.append(close(["u"], _imp(_and(at(one), step),
                                         Quant("forall", "n", _imp(num(n), at(n))))))
    return out


def pack_degrees(comp):
    """'more A than' is a strict order: irreflexive and transitive."""
    x, y, z, w = (Var(v) for v in "xyzu")
    out = []
    for p in comp.comparatives:
        more = lambda a, b: Pred(p, (a, b, w))
        out.append(close(["u", "x"], Not(more(x, x))))
        out.append(close(["u", "x", "y", "z"], Bin("->", _and(more(x, y), more(y, z)), more(x, z))))
    return out


def pack_time(comp):
    """'earlier' is a strict order: irreflexive and transitive."""
    a, b, c = Var("a"), Var("b"), Var("c")
    e = lambda p, q: Pred("earlier", (p, q))
    return [close(["a"], Not(e(a, a))),
            close(["a", "b", "c"], Bin("->", _and(e(a, b), e(b, c)), e(a, c)))]


def pack_acts(comp):
    """An act type that is wrong is forbidden to everyone; one that is
    permissible is permitted to everyone."""
    out = []
    for t, free, xv, wv, phi in list(comp.acts.values()):
        for adj, op in (("wrong", "Forb"), ("permissible", "Perm")):
            m = comp.modal(op, None, Var(wv), lambda v: substitute(phi, wv, v))
            out.append(close(free + [wv], Bin("->", Pred(adj, (t, Var(wv))),
                                              Quant("forall", xv, m))))
    return out


def pack_explanation(comp):
    """Nothing explains or grounds itself, and neither relation runs both ways."""
    a, b, w = Var("a"), Var("b"), Var("u")
    out = []
    for rel in ("because", "in_virtue_of"):
        r = lambda p, q: Pred(rel, (p, q, w))
        out += [close(["u", "a"], Not(r(a, a))),
                close(["u", "a", "b"], Bin("->", r(a, b), Not(r(b, a))))]
    return out


PACKS = {
    "MOST": most, "FACTIVITY": pack_factivity, "DISTRIBUTION": pack_distribution,
    "TRANSPARENCY": pack_transparency, "TRUTH": pack_truth, "FALSITY": pack_falsity,
    "GAPS": pack_gaps, "COMPREHENSION": pack_comprehension, "CONJUNCTION": pack_conjunction,
    "AGGREGATION": pack_aggregation, "CONSISTENCY": pack_consistency,
    "T": frame("T"), "S4": frame("T", "4"), "S5": frame("T", "4", "B"), "D": pack_d,
    "SUCCESS": pack_success, "CENTERING": pack_centering, "STALNAKER": pack_stalnaker,
    "ARITHMETIC": pack_arithmetic,
    "DEGREES": pack_degrees, "TIME": pack_time, "ACTS": pack_acts,
    "EXPLANATION": pack_explanation,
    "RUSSELLIAN": lambda comp: [],  # acts at compile time: see Compiler.content
    "DILEMMAS": lambda comp: [],    # acts at compile time: see Compiler.norm_relative
    "AGGLOMERATION": pack_agglomeration, "NOMIC": pack_nomic,
}


def pack_premises(comp, names):
    return [f for name in names for f in PACKS[name](comp)]
