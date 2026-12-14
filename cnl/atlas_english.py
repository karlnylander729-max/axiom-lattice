"""Atlas English: parse with GF, compile the tree to first-order logic.

- Every predicate takes a world argument last; the actual world is WACT.
  "it is necessary/possible that" quantify over accessible worlds,
  "obligatory/permitted/forbidden" over ideal worlds, and "if it were the
  case that A, then it would be the case that B" over the closest A-worlds.
- Quantifier scope follows surface order.
- "that N" picks the nearest accessible referent whose head noun is N.
  Accessibility follows DRT: an indefinite in the restrictor of "every" or
  in the antecedent of "if" binds into the rest with universal force
  (donkey sentences); in an argument, a top-level indefinite in a premise
  becomes a discourse referent for later sentences.
- A that-clause, or "the statement that A", is a content term: one function
  per clause, applied to the clause's free variables (de re belief).
- "most" is an atom plus schemas; logic packs (packs.py) add the rest.
"""
import hashlib
import re
from pathlib import Path

from engine.logic import Bin, Const, Eq, Func, Not, Pred, Quant, Var, show, substitute
from cnl.gfrun import run
from cnl.lexicon import ENTRIES

GRAMMAR = Path(__file__).parent / "gf" / "AtlasEng.gf"
SEP = "@@@"
WACT = Const("wact")
POSITIVE = {"NegV1": "UseV1", "NegV2": "ComplV2", "NegVS": "ComplVS", "NegV3": "ComplV3",
            "IsNotA": "IsA", "IsNotAP": "IsAP", "IsNotCN": "IsCN", "IsNotIdent": "IsIdent"}
NUM = {"one_Num": 1, "two_Num": 2, "three_Num": 3}
# operator -> (relation, quantifier, relation runs backwards in time)
MODAL = {"Nec": ("access", "forall", False), "Poss": ("access", "exists", False),
         "Oblig": ("ideal", "forall", False), "Perm": ("ideal", "exists", False),
         "Forb": ("ideal", "exists", False),
         "Past": ("earlier", "exists", True), "Fut": ("earlier", "exists", False),
         "AlwaysPast": ("earlier", "forall", True), "AlwaysFut": ("earlier", "forall", False),
         "NomNec": ("nomic", "forall", False), "NomPoss": ("nomic", "exists", False)}
VPMODAL = {"Ought": "Oblig", "Permitted": "Perm", "Forbidden": "Forb", "Can": "Poss"}
GQ = {"Most": "most", "Many": "many", "Few": "few", "Generic": "gen"}
CLX = ("UseCl", "IfX", "EitherX", "EitherX3")
VARIABLE = re.compile(r"\b[xwn]\d+\b")


class Unresolved(Exception):
    """An anaphor ("that N") with no accessible referent."""


def _tokens(text):
    words = text.strip().rstrip(".").replace(",", " , ").split()
    capital = {w for f, c, lin in ENTRIES for w in re.findall(r'"([A-Z]\w*)"', lin)}
    if words[0] not in capital:
        words[0] = words[0].lower()
    return " ".join(words)


def display(tokens):
    s = tokens.replace(" , ", ", ")
    return s[0].upper() + s[1:] + "."


def use_grammar(path):
    """Parse with another compiled copy of the grammar (private to a process)."""
    global GRAMMAR
    GRAMMAR = Path(path)


def _batch(commands):
    out = run(GRAMMAR, [c for cmd in commands for c in (cmd, f'ps "{SEP}"')],
              cwd=GRAMMAR.parent)
    return [chunk.strip() for chunk in out.split(SEP)[:len(commands)]]


def parse_all(sentences):
    """Each sentence -> list of tree strings (empty if no parse)."""
    chunks = _batch([f'p "{_tokens(s)}"' for s in sentences])
    return [[l for l in c.splitlines() if l and not l.startswith("The parser")]
            for c in chunks]


def linearize_all(trees):
    return [display(c) for c in _batch([f"l {t}" for t in trees])]


def read_tree(text):
    """'F (G a) b' -> ('F', (('G', (('a', ()),)), ('b', ()))) ."""
    toks = re.findall(r"[()]|[^\s()]+", text)

    def node(i):
        if toks[i] == "(":
            t, i = app(i + 1)
            return t, i + 1
        return (toks[i], ()), i + 1

    def app(i):
        head, args = toks[i], []
        i += 1
        while i < len(toks) and toks[i] != ")":
            a, i = node(i)
            args.append(a)
        return (head, tuple(args)), i

    return app(0)[0]


def _name(fun):
    return fun.rsplit("_", 1)[0]


def _leaf(t):
    return _name(t[0])


def _and(*fs):
    out = fs[-1]
    for f in reversed(fs[:-1]):
        out = Bin("and", f, out)
    return out


def _words(t):
    """A readable key for a subtree: its lexical items in order."""
    return "_".join(re.findall(r"'([a-z0-9_]+)_[A-Z][A-Za-z0-9]*'", repr(t)))


def var_order(f, bound=(), out=None):
    """Free variables of f in order of first occurrence."""
    out = [] if out is None else out
    if isinstance(f, Quant):
        return var_order(f.body, bound + (f.var,), out)
    if isinstance(f, (Not,)):
        return var_order(f.body, bound, out)
    if isinstance(f, Bin):
        var_order(f.left, bound, out)
        return var_order(f.right, bound, out)
    terms = f.args if isinstance(f, Pred) else (f.left, f.right)
    for t in terms:
        _term_vars(t, bound, out)
    return out


def _term_vars(t, bound, out):
    if isinstance(t, Var) and t.name not in bound and t.name not in out:
        out.append(t.name)
    if isinstance(t, Func):
        for a in t.args:
            _term_vars(a, bound, out)


def close(names, f):
    for v in reversed(names):
        f = Quant("forall", v, f)
    return f


def close_exists(names, f):
    for v in reversed(names):
        f = Quant("exists", v, f)
    return f


class Compiler:
    """One per problem: "most" atoms, content terms and referents are shared."""

    def __init__(self, discourse=False, russellian=False, dilemmas=False):
        self.russellian = russellian  # names contribute only their bearer
        self.dilemmas = dilemmas      # "ought" is relative to one of many norms
        self.given = []      # clauses that restrict "necessary"/"possible"/"can"
        self.n = 0
        self.scope = []      # (head noun, term) of accessible referents
        self.most = {}       # key -> (atom name, var, restrictor, scope, free vars)
        self.acts = {}       # key -> (term, free vars, agent var, world var, formula)
        self.comparatives = set()
        self.contents = {}   # name -> (term, free vars, world var, formula, tree)
        self.parts = {}      # content name -> terms of its two conjuncts
        self.about = {}      # content name -> the term X of "X is true"
        self.ctx = None      # None | "lift" | "exist" | "discourse"
        self.lifted = []
        self.discourse = discourse

    def fresh(self, p="x"):
        self.n += 1
        return f"{p}{self.n}"

    def opaque(self, fn):
        saved, self.ctx = self.ctx, None
        out = fn()
        self.ctx = saved
        return out

    def lifting(self, restrictor, body):
        """DRT: indefinites in the restrictor stay accessible in the body."""
        saved, mark = self.ctx, len(self.scope)
        self.ctx = "lift"
        self.lifted.append([])
        r = restrictor()
        vs = self.lifted.pop()
        self.ctx = None
        b = body()
        self.ctx = saved
        del self.scope[mark:]
        return vs, r, b

    # --- claims and clauses -------------------------------------------------
    def claim(self, t, premise=False):
        f, a = t
        if f in ("If", "SoIf", "OnlyIf"):
            vs, ant, con = self.lifting(lambda: self.conj(a[0], WACT),
                                        lambda: self.conj(a[1], WACT))
            return close(vs, Bin("->", ant, con))
        if f == "So":
            return self.opaque(lambda: self.conj(a[0], WACT))
        if f == "Iff":
            return self.opaque(lambda: Bin("<->", self.conj(a[0], WACT), self.conj(a[1], WACT)))
        self.ctx = "discourse" if premise and self.discourse else None
        out = self.conj(a[0], WACT)
        self.ctx = None
        return out

    def conj(self, t, w):
        f, a = t
        if f == "One":
            return self.cl(a[0], w)
        if f in ("Either", "Either3"):
            return self.opaque(lambda: self.disjoin(a, w))
        return self.existential(lambda: _and(self.cl(a[0], w), self.conj(a[1], w)))

    def existential(self, fn):
        """DRT: an indefinite stays accessible to the rest of its conjunction or
        clause; its existential quantifier goes around the whole of it."""
        if self.ctx is not None:
            return fn()
        mark = len(self.scope)
        self.ctx = "exist"
        self.lifted.append([])
        out = fn()
        vs = self.lifted.pop()
        self.ctx = None
        del self.scope[mark:]
        return close_exists(vs, out)

    def disjoin(self, cls, w):
        out = self.cl(cls[-1], w)
        for c in reversed(cls[:-1]):
            out = Bin("or", self.cl(c, w), out)
        return out

    def cl(self, t, w):
        f, a = t
        if f == "Pred":
            return self.np(a[0], w, lambda x: self.vp(a[1], w, x))
        if f == "BothCl":
            return self.existential(lambda: _and(self.cl(a[0], w), self.cl(a[1], w)))
        if f in MODAL:
            return self.opaque(lambda: self.modal(f, a[0], w))
        if f == "CF":
            return self.opaque(lambda: self.counterfactual(a, w))
        if f == "NotCl":
            return self.opaque(lambda: Not(self.clx(a[0], w)))
        if f == "Given":
            return self.given_that(a, w)
        if f in ("Because", "InVirtue"):
            rel = "because" if f == "Because" else "in_virtue_of"
            return _and(self.cl(a[0], w), self.cl(a[1], w),
                        Pred(rel, (self.content(a[1]), self.content(a[0]), w)))
        if f == "ItIsA":
            return Pred(_leaf(a[0]), (self.content(a[1]), w))
        p = Pred(_leaf(a[0]), (w,))
        return p if f == "DocTrue" else Not(p)

    def given_that(self, a, w):
        """given that B, A: B holds, and the alethic modals of A range over B-worlds."""
        b = self.opaque(lambda: self.cl(a[1], w))
        self.given.append(a[1])
        out = self.cl(a[0], w)
        self.given.pop()
        return _and(b, out)

    def restriction(self, v):
        saved, self.given = self.given, []
        out = [self.opaque(lambda g=g: self.cl(g, v)) for g in saved]
        self.given = saved
        return out

    def modal(self, f, t, w, body_at=None):
        rel, kind, back = MODAL[f]
        v = Var(self.fresh("w"))
        acc = Pred(rel, (v, w) if back else (w, v))
        if rel == "access" and self.given:
            acc = _and(acc, *self.restriction(v))
        if rel == "ideal" and self.dilemmas:
            return self.norm_relative(f, acc, kind, v, body_at(v) if body_at else self.clx(t, v))
        body = body_at(v) if body_at else self.clx(t, v)
        out = Quant(kind, v.name, Bin("->", acc, body) if kind == "forall" else _and(acc, body))
        return Not(out) if f == "Forb" else out

    def norm_relative(self, f, acc, kind, v, body):
        """DILEMMAS: ought = some norm requires it; permitted = every norm allows it;
        forbidden = some norm requires its negation. Agglomeration then fails."""
        n = self.fresh("n")
        acc = Pred("ideal", (Var(n),) + acc.args)
        if f == "Oblig":
            return Quant("exists", n, Quant("forall", v.name, Bin("->", acc, body)))
        allowed = Quant("forall", n, Quant("exists", v.name, _and(acc, body)))
        return Not(allowed) if f == "Forb" else allowed

    def clx(self, t, w):
        f, a = t
        if f == "UseCl":
            return self.cl(a[0], w)
        if f == "IfX":
            vs, ant, con = self.lifting(lambda: self.cl(a[0], w), lambda: self.cl(a[1], w))
            return close(vs, Bin("->", ant, con))
        return self.opaque(lambda: self.disjoin(a, w))  # EitherX, EitherX3

    def counterfactual(self, a, w):
        c, v = self.content(a[0]), Var(self.fresh("w"))
        return Quant("forall", v.name, Bin("->", Pred("closest", (w, c, v)), self.cl(a[1], v)))

    # --- noun phrases ---------------------------------------------------------
    def np(self, t, w, k):
        f, a = t
        if f == "UsePN":
            return k(Const(_leaf(a[0])))
        if f in ("That", "ThatN2", "Succ"):
            noun = _leaf(a[0])
            ref = next((r for h, r in reversed(self.scope) if h == noun), None)
            if ref is None:
                raise Unresolved(f"'that {noun}' has no accessible referent")
            return k(Func("succ", (ref,)) if f == "Succ" else ref)
        if f == "StatementThat":
            return k(self.content(a[0]))
        if f == "Gerund":
            return k(self.act(a[0]))
        if f in ("The", "Only"):
            return self.opaque(lambda: self.the(a[0], w, k) if f == "The" else self.only(a[0], w, k))
        if f in ("AtLeast", "AtMost", "Exactly"):
            return self.opaque(lambda: self.count(f, NUM[a[0][0]], a[1], w, k))
        if f == "Every":
            return self.every(a[0], w, k)
        if f == "Some":
            return self.some(a[0], w, k)
        return self.opaque(lambda: self.quant(f, a[0], w, k))

    def every(self, cn, w, k):
        x = self.fresh()

        def restrictor():
            self.scope.append((self.head(cn), Var(x)))
            return self.cn(cn, w, Var(x))
        vs, r, b = self.lifting(restrictor, lambda: k(Var(x)))
        return close([x] + vs, Bin("->", r, b))

    def some(self, cn, w, k):
        if self.ctx is None:
            return self.existential(lambda: self.some(cn, w, k))
        if self.ctx == "discourse":
            ref = Const(f"d{self.n + 1}_{self.head(cn)}")
            self.n += 1
        else:
            ref = Var(self.fresh())
        self.scope.append((self.head(cn), ref))
        if self.ctx in ("lift", "exist"):
            self.lifted[-1].append(ref.name)
        return _and(self.cn(cn, w, ref), k(ref))

    def bind(self, cn, w, k):
        """(variable, restrictor, scope), the variable visible to anaphora."""
        x = self.fresh()
        self.scope.append((self.head(cn), Var(x)))
        r, body = self.cn(cn, w, Var(x)), k(Var(x))
        self.scope.pop()
        return x, r, body

    def quant(self, q, cn, w, k):
        if q in ("Both", "Neither"):
            inner = self.every(cn, w, k) if q == "Both" else self.quant("No", cn, w, k)
            return _and(self.exactly(2, cn, w), inner)
        if q in GQ:
            x, r, body = self.bind(cn, w, k)
            return self.gq_atom(GQ[q], x, r, body)
        return self.negated(q, cn, w, k)

    def negated(self, q, cn, w, k):
        """no / not every, with DRT donkey anaphora from the restrictor."""
        x = self.fresh()

        def restrictor():
            self.scope.append((self.head(cn), Var(x)))
            return self.cn(cn, w, Var(x))
        vs, r, b = self.lifting(restrictor, lambda: k(Var(x)))
        if q == "No":
            return Not(close_exists([x] + vs, _and(r, b)))
        return Not(close([x] + vs, Bin("->", r, b)))

    def at_least(self, n, cn, w, k):
        xs, parts = [], []
        for _ in range(n):
            x, r, body = self.bind(cn, w, k)
            xs.append(x)
            parts.append(_and(r, body))
        parts += [Not(Eq(Var(a), Var(b))) for i, a in enumerate(xs) for b in xs[i + 1:]]
        f = _and(*parts)
        for x in reversed(xs):
            f = Quant("exists", x, f)
        return f

    def count(self, q, n, cn, w, k):
        if q == "AtLeast":
            return self.at_least(n, cn, w, k)
        at_most = Not(self.at_least(n + 1, cn, w, k))
        return at_most if q == "AtMost" else _and(self.at_least(n, cn, w, k), at_most)

    def exactly(self, n, cn, w):
        true = lambda x: Eq(x, x)
        return _and(self.at_least(n, cn, w, true), Not(self.at_least(n + 1, cn, w, true)))

    def the(self, cn, w, k):
        """Russell: exactly one CN, and it is k."""
        x, r, body = self.bind(cn, w, k)
        y = self.fresh()
        unique = Quant("forall", y, Bin("->", substitute(r, x, Var(y)), Eq(Var(y), Var(x))))
        return Quant("exists", x, _and(r, unique, body))

    def only(self, cn, w, k):
        """only CNs VP: whatever VPs is a CN."""
        x, r, body = self.bind(cn, w, k)
        return Quant("forall", x, Bin("->", body, r))

    def gq_atom(self, kind, x, r, body):
        """most/many/few/generic (R, B) as an atom over its free variables;
        the MOST pack gives its logic."""
        free = [v for v in var_order(_and(r, body)) if v != x]
        text = show(Quant("forall", x, _and(r, body)))
        order = list(dict.fromkeys(VARIABLE.findall(text)))
        key = kind + VARIABLE.sub(lambda m: f"z{order.index(m.group())}", text)
        if key not in self.most:
            self.most[key] = (f"{kind}{len(self.most) + 1}", x, r, body, free)
        return Pred(self.most[key][0], tuple(Var(v) for v in free))

    # --- nouns and verbs --------------------------------------------------------
    def head(self, t):
        f, a = t
        if f in ("UseN", "OfN2"):
            return _leaf(a[0])
        return self.head(a[1] if f == "Mod" else a[0])

    def cn(self, t, w, x):
        f, a = t
        if f == "UseKind":
            return self.kind(a[0], w, x)
        if f == "RelVP":
            return _and(self.kind(a[0], w, x), self.vp(a[1], w, x))
        if f == "OtherThan":  # "that N" here cannot be the N being described
            own = [e for e in self.scope if e[1] == x]
            self.scope = [e for e in self.scope if e[1] != x]
            other = self.np(a[1], w, lambda y: Not(Eq(x, y)))
            self.scope += own
            return _and(self.kind(a[0], w, x), other)
        return _and(self.kind(a[0], w, x), self.slash(a[1], w, x))

    def kind(self, t, w, x):
        """"thing" is the universal noun: it adds no condition."""
        f, a = t
        if f == "UseN":
            noun = _leaf(a[0])
            return Eq(x, x) if noun == "thing" else Pred(noun, (x, w))
        if f == "OfN2":
            return self.np(a[1], w, lambda y: Pred(_leaf(a[0]), (x, y, w)))
        return _and(Pred(_leaf(a[0]), (x, w)), self.kind(a[1], w, x))

    def slash(self, t, w, x):
        f, (np, v) = t
        if f == "SlashV2":
            return self.np(np, w, lambda y: Pred(_leaf(v), (y, x, w)))
        return self.opaque(lambda: Not(self.np(np, w, lambda y: Pred(_leaf(v), (y, x, w)))))

    def vp(self, t, w, x):
        f, a = t
        if f in POSITIVE:
            return self.opaque(lambda: Not(self._vp(POSITIVE[f], a, w, x)))
        return self._vp(f, a, w, x)

    def _vp(self, f, a, w, x):
        name = _leaf(a[0]) if a and not a[0][1] else None
        if f in ("UseV1", "IsA", "IsAP"):
            return Pred(name, (x, w))
        if f == "ComplV2":
            return self.np(a[1], w, lambda y: Pred(name, (x, y, w)))
        if f == "Passive":
            return self.np(a[1], w, lambda y: Pred(name, (y, x, w)))
        if f == "ComplV3":
            return self.np(a[1], w, lambda y: self.np(a[2], w, lambda z: Pred(name, (x, y, z, w))))
        if f == "ComplVS":
            return Pred(name, (x, self.content(a[1]), w))
        if f == "IsCN":
            return self.kind(a[0], w, x)
        if f == "IsPN":
            return Eq(x, Const(name))
        if f == "MoreA":
            self.comparatives.add(f"more_{name}")
            return self.np(a[1], w, lambda y: Pred(f"more_{name}", (x, y, w)))
        if f == "IsIdent":
            return self.np(a[0], w, lambda y: Eq(x, y))
        if f == "BothVP":
            return self.existential(lambda: _and(self.vp(a[0], w, x), self.vp(a[1], w, x)))
        if f == "EitherVP":
            return self.opaque(lambda: Bin("or", self.vp(a[0], w, x), self.vp(a[1], w, x)))
        if f == "InOrderTo":
            return _and(self.vp(a[0], w, x), Pred("in_order_to", (x, self.act(a[1]), w)))
        if f == "Cannot":
            return self.opaque(lambda: Not(self.modal("Poss", None, w,
                                                      lambda v: self.vp(a[0], v, x))))
        if f in VPMODAL:
            return self.opaque(lambda: self.modal(VPMODAL[f], None, w,
                                                  lambda v: self.vp(a[0], v, x)))
        if f == "AdvVP":
            return _and(self.vp(a[1], w, x), Pred(f"{name}__{_words(a[1])}", (x, w)))
        return self.clx(a[0], w)  # SuchThat

    def content(self, cl):
        """A clause as a structured proposition: one function per clause shape,
        applied to the referents taken out of it. Variables ("that bystander")
        are always taken out, so de re content is f(x). Names are taken out
        only under the RUSSELLIAN pack; by default (Fregean) a name stays
        part of the content, so "Hesperus ..." and "Phosphorus ..." differ."""
        terms = []
        shape = self.abstract(cl, terms)
        wv = self.fresh("w")
        compile_ = self.clx if cl[0] in CLX else self.cl
        phi = self.opaque(lambda: compile_(cl, Var(wv)))
        name = f"that_{_words(shape)}_{hashlib.sha1(repr(shape).encode()).hexdigest()[:4]}"
        term = Func(name, tuple(terms)) if terms else Const(name)
        key = show(Pred("k", (term,)))
        if key not in self.contents:
            free = var_order(Pred("k", tuple(terms))) if terms else []
            self.contents[key] = (term, free, wv, phi, cl)
            self.record_structure(key, cl)
        return term

    def act(self, vp):
        """An act type ("lying") as a term: one function per VP shape."""
        terms = []
        shape = self.abstract(vp, terms)
        xv, wv = self.fresh(), self.fresh("w")
        phi = self.opaque(lambda: self.vp(vp, Var(wv), Var(xv)))
        name = f"act_{_words(shape)}_{hashlib.sha1(repr(shape).encode()).hexdigest()[:4]}"
        term = Func(name, tuple(terms)) if terms else Const(name)
        key = show(Pred("k", (term,)))
        if key not in self.acts:
            free = var_order(Pred("k", tuple(terms))) if terms else []
            self.acts[key] = (term, free, xv, wv, phi)
        return term

    def abstract(self, t, terms):
        """t with each singular noun phrase replaced by "_"; their terms go to terms."""
        f, a = t
        if f in ("That", "ThatN2", "Succ") or (f == "UsePN" and self.russellian):
            terms.append(self.np(t, WACT, lambda x: x))
            return ("_", ())
        if f == "StatementThat":
            terms.append(self.content(a[0]))
            return ("_", ())
        return (f, tuple(self.abstract(x, terms) for x in a))

    def record_structure(self, name, cl):
        """What the DISTRIBUTION, CONJUNCTION and TRANSPARENCY packs need."""
        f, a = cl
        if f == "BothCl":
            self.parts[name] = (self.content(a[0]), self.content(a[1]))
        if f == "Pred" and a[1] == ("IsA", (("true_A", ()),)) and a[0][0] in ("That", "UsePN"):
            self.about[name] = self.np(a[0], WACT, lambda t: t)


def compile_problem(premise_trees, hypothesis_tree, packs=(), discourse=False):
    """(premises plus the pack premises they need, hypothesis)."""
    from cnl.packs import pack_premises
    comp = Compiler(discourse, russellian="RUSSELLIAN" in packs, dilemmas="DILEMMAS" in packs)
    premises = [comp.claim(read_tree(t), premise=True) for t in premise_trees]
    hyp = comp.claim(read_tree(hypothesis_tree))
    return premises + pack_premises(comp, ("MOST",) + tuple(packs)), hyp


def compile_set(trees, packs=()):
    """Independent claims sharing one compiler: (formulas, pack premises)."""
    from cnl.packs import pack_premises
    comp = Compiler(russellian="RUSSELLIAN" in packs, dilemmas="DILEMMAS" in packs)
    formulas = [comp.claim(read_tree(t)) for t in trees]
    return formulas, pack_premises(comp, ("MOST",) + tuple(packs))


def compile_tree(text):
    return Compiler().claim(read_tree(text))
