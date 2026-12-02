"""Atom definitions for metaphysics, mind and philosophy of religion.

Conventions:
- the_actual_world is the actual world. "Possible" means true at a world
  accessible from it. Possible items (computers, travellers, zombies) are
  things in the domain; exists_at(x, w) says where a thing exists. A
  claim about what actually exists uses exists_at(x, the_actual_world).
- Propositions, events and acts are things that hold at worlds:
  holds_at(a, w) says that act a is done, or event a happens, at w.
- x = y is identity (built into the logic). _same(x, y) below is
  identity; "two" or "another" is x != y.
- Function terms (primitives.FUNCTIONS): that_knows(x, p) and
  that_believes(x, p) are propositions that hold at worlds, so "we can
  know p" is knowing p at a possible world and God's past belief is a
  fact the past can fix; godel_sentence(s) is the Gödel sentence of s.
- Free will follows lean/NoChoice.lean: the_past is the actual past (a
  proposition), our laws are the laws that hold actually, and an
  available act leads to the worlds where it is done.
- Theism follows lean/Theology.lean: a feasible world is one available to
  a God-like being; maximal greatness is God-likeness with existence in
  every world accessible from the world in question.
- "God" is never a constant: a definition about God quantifies over an
  actual God-like being (_god), so it either says that one exists or is
  conditional on one existing. Rejecting God's existence leaves no referent.
"""

A = "the_actual_world"


def _our_laws(w):
    return f"(forall l9. (law(l9) and holds_at(l9, {A}) -> holds_at(l9, {w})))"


def _can_falsify(x, p):
    """Some act available to x guarantees that p does not hold."""
    return (f"(exists b9. (act(b9) and available(b9, {x}) and "
            f"(forall w9. (world(w9) and holds_at(b9, w9) -> not holds_at({p}, w9)))))")


def _about_past(t):
    """Every world with our past agrees with the actual world on t."""
    return (f"(forall w8. (world(w8) and holds_at(the_past, w8) -> "
            f"(holds_at({t}, w8) <-> holds_at({t}, {A}))))")


def _same(x, y):
    return f"({x} = {y})"


def _phys_dup(w, v):
    """w and v agree on every physical proposition and every physical thing."""
    return (f"((forall p8. (physical(p8) -> (holds_at(p8, {w}) <-> holds_at(p8, {v})))) and "
            f"(forall x8. (physical(x8) -> (exists_at(x8, {w}) <-> exists_at(x8, {v})))))")


def _conscious_at(w):
    """Some phenomenally conscious mental state exists at w."""
    return f"(exists s8. (state(s8) and mental(s8) and conscious(s8) and exists_at(s8, {w})))"


def _same_org(x, y):
    """x and y share every functional property (fine-grained organization)."""
    return f"(forall f8. (functional(f8) -> (instance({x}, f8) <-> instance({y}, f8))))"


def _pchar(c, s):
    """c is the phenomenal character of state s: an intrinsic property of a conscious state."""
    return f"(conscious({s}) and property({c}) and intrinsic({c}, {s}))"


def _godlike(g):
    """Omnipotent, omniscient and wholly good (never acting wrongly)."""
    return (f"((forall a7. (act(a7) -> able({g}, a7))) and "
            f"(forall p7. (true(p7) -> knows({g}, p7))) and good({g}) and "
            f"not (exists a7. (does({g}, a7) and wrong(a7))))")


def _god(g):
    """g is an actual God-like being."""
    return f"(exists_at({g}, {A}) and {_godlike(g)})"


def _max_great(b, w):
    return f"({_godlike(b)} and (forall v7. (accessible({w}, v7) -> exists_at({b}, v7))))"


def _feasible(w, g):
    """w is a world that the God-like being g can bring about."""
    return f"(world({w}) and available({w}, {g}))"


def _has_evil(w):
    """Some suffering or wrongdoing happens at w."""
    return f"(exists e7. ((pain(e7) or wrong(e7)) and holds_at(e7, {w})))"


def _ccf(c):
    """c is a counterfactual of creaturely freedom: a conditional about a free creature."""
    return f"(conditional({c}) and (exists x7. (creature(x7) and free(x7) and about({c}, x7))))"


def _differs(c, e):
    """c makes a counterfactual difference to e: in the close worlds without c, no e."""
    return (f"(forall w6. (world(w6) and close(w6, {A}) and not holds_at({c}, w6) -> "
            f"not holds_at({e}, w6)))")


def _univ(u):
    return f"(property({u}) and general({u}))"


def _transcendent(u):
    """A universal in no place: no instance of it is located anywhere."""
    return f"({_univ(u)} and not (exists p6 x6. (instance(x6, {u}) and located(x6, p6))))"


def _meaningful(s):
    return f"(exists m6. means({s}, m6))"


def _bivalent(s):
    false = f"(exists n6. (opposite(n6, {s}) and true(n6)))"
    return f"((true({s}) or {false}) and not (true({s}) and {false}))"


def _contingent(e):
    """Possibly e holds and possibly it does not."""
    return (f"((exists w5. (accessible({A}, w5) and holds_at({e}, w5))) and "
            f"(exists w5. (accessible({A}, w5) and not holds_at({e}, w5))))")


def _integrated(x):
    """x has information intrinsic to the whole that no proper part has."""
    return (f"(exists i5. (information(i5) and intrinsic(i5, {x}) and not (exists y5. "
            f"(part_of(y5, {x}) and not part_of({x}, y5) and intrinsic(i5, y5)))))")


def _god_belief_fixes(a, g):
    """g's belief that a holds wherever a holds: infallibility (if g believes a, then a)."""
    return f"(forall w4. (world(w4) and holds_at(that_believes({g}, {a}), w4) -> holds_at({a}, w4)))"


def _can_know(x, p):
    """x can know p: at some possible world, x knows p."""
    return f"(exists w4. (accessible({A}, w4) and holds_at(that_knows({x}, {p}), w4)))"


def _math(p):
    return f"(mathematical({p}) and statement({p}))"


def _formal_system(s):
    return f"(system({s}) and formal({s}))"


def _consistent(s):
    """Possibly, everything s proves is true."""
    return f"(exists w3. (accessible({A}, w3) and (forall p3. (proves({s}, p3) -> holds_at(p3, w3)))))"


def _ours(s):
    """s is our mathematical reasoning: we can know exactly the mathematical statements s proves."""
    return f"(forall p4. ({_math('p4')} -> ({_can_know('we', 'p4')} <-> proves({s}, p4))))"


def _sufficient_cause(c, e):
    return f"(causes({c}, {e}) and sufficient({c}, {e}))"


def _traveller(x):
    """x is a time traveller: located at a time, x travels to an earlier time."""
    return (f"(exists t3 u3. (time(t3) and time(u3) and before(u3, t3) and located({x}, t3) and "
            f"travels({x}, u3)))")


def _kills_grandfather(a, x):
    """Act a kills a grandfather of x before x's father was conceived."""
    return (f"(act({a}) and exists g3 f3 c3. (grandfather(g3, {x}) and father(f3, {x}) and "
            f"conception(c3, f3) and kills({a}, g3) and before({a}, c3)))")


def leeway(x):
    """x could have done otherwise: for an act x does, some other act was available
    to x in that same situation, and doing it rules the first act out."""
    return (f"exists a s. (does({x}, a) and situation(s) and context(s, a) and exists b. "
            f"(act(b) and available(b, {x}) and context(s, b) and "
            f"(forall w. (world(w) and holds_at(b, w) -> not holds_at(a, w)))))")

def reasons_responsive(x):
    """x acts, and each of x's acts comes from a mechanism that would refrain given a
    sufficient reason: at some possible world with that reason, the mechanism runs
    and the act is not done (Fischer and Ravizza)."""
    return (f"exists a. does({x}, a) and forall a. (does({x}, a) -> exists m. (mechanism(m) and "
            f"derives(a, m) and exists w r n. (accessible({A}, w) and opposite(n, a) and reason(r, n) "
            f"and sufficient(r, n) and holds_at(r, w) and holds_at(m, w) and not holds_at(a, w))))")


def _thinkable(x):
    """Someone can think of x: some (possible) thinker understands it."""
    return f"(exists z7. understands(z7, {x}))"


_NO_CHOICE_PAST_LAWS = (
    f"(holds_at(the_past, {A}) and forall x. not (exists b. (act(b) and available(b, x) and "
    f"(forall w. (world(w) and holds_at(b, w) -> not (holds_at(the_past, w) and {_our_laws('w')}))))))")

_FISSION = ("person(o) and person(l) and person(r) and continuous(l, o) and "
            f"continuous(r, o) and not {_same('l', 'r')}")

DEFS = {
    # --- free will and fatalism (lean/NoChoice.lean) ----------------------
    "D": (f"forall w. (world(w) and holds_at(the_past, w) and {_our_laws('w')} -> "
          f"(forall p. (holds_at(p, w) <-> holds_at(p, {A}))))"),
    "Kp": ("forall x a. (available(a, x) and act(a) -> "
           "(forall w. (world(w) and holds_at(a, w) -> holds_at(the_past, w))))"),
    "Kl": (f"forall x a. (available(a, x) and act(a) -> "
           f"(forall w. (world(w) and holds_at(a, w) -> {_our_laws('w')})))"),
    "L": leeway("we"),
    "Ul": (f"(exists a. does(we, a)) and forall a. (does(we, a) -> not ({_NO_CHOICE_PAST_LAWS} and "
           f"(forall w. (world(w) and holds_at(the_past, w) and {_our_laws('w')} -> holds_at(a, w)))))"),
    "Fx": f"forall x e. (event(e) and before(now, e) and holds_at(e, {A}) -> not {_can_falsify('x', 'e')})",
    "Rr": ("forall a. (does(we, a) -> exists m. (mechanism(m) and derives(a, m) and "
           f"exists w r n. (accessible({A}, w) and opposite(n, a) and reason(r, n) and sufficient(r, n) and "
           "holds_at(r, w) and holds_at(m, w) and not holds_at(a, w))))"),
    "G": ("exists x e. (agent(x) and causes(x, e) and "
          "not (exists c. (event(c) and causes(c, e) and reduces(x, c))))"),
    "Ht": (f"forall s a. (statement(s) and about(s, a) and act(a) and does(we, a) and before(now, a) "
           f"and true(s) -> "
           f"{_about_past('s')})"),
    "Bi": (f"forall s e. (statement(s) and {_meaningful('s')} and about(s, e) and event(e) and "
           f"before(now, e) and {_contingent('e')} -> {_bivalent('s')})"),
    "Gb": f"forall s. (statement(s) and {_meaningful('s')} -> {_bivalent('s')})",
    "Fk": (f"exists g. ({_god('g')} and forall a. (act(a) and before(now, a) and holds_at(a, {A}) -> "
           f"(knows(g, a) and holds_at(that_believes(g, a), {A}) and "
           f"{_god_belief_fixes('a', 'g')})))"),
    "Hb": f"forall g a. ({_god('g')} and act(a) and does(we, a) -> {_about_past('that_believes(g, a)')})",
    # --- laws, causation, necessity, sufficient reason --------------------
    "Hl": ("(exists l. law(l)) and forall l. (law(l) -> "
           "(exists e. summarizes(l, e)) and not (exists e. governs(l, e)))"),
    "Gv": "exists l e. (law(l) and happens(e) and governs(l, e))",
    "Cf": f"forall c e. (event(c) and event(e) -> (causes(c, e) <-> {_differs('c', 'e')}))",
    "Pe": f"exists c e b. (event(c) and event(e) and backup(b, c) and causes(c, e) and not {_differs('c', 'e')})",
    "Na": "forall c e. (causes(c, e) -> necessitates(c, e))",
    "Pr": (f"forall c d e. ({_sufficient_cause('c', 'e')} and causes(d, e) and d != c -> "
           "sufficient(d, e))"),
    "O": ("forall b x. (behaviour(b, x) and (exists m. (mental(m) and causes(m, b))) -> "
          f"exists c d. (c != d and {_sufficient_cause('c', 'b')} and {_sufficient_cause('d', 'b')}))"),
    "Kk": f"{_can_know('we', 'causes_necessitate_effects')}",
    "K": ("forall e. (physical(e) and (exists c. causes(c, e)) -> "
          "exists p. (physical(p) and causes(p, e) and sufficient(p, e)))"),
    "Pd": "forall f. (fact(f) -> exists e. explains(e, f))",
    "Xn": "forall e f. (fact(f) and explains(e, f) -> (forall w. (world(w) and holds_at(e, w) -> holds_at(f, w))))",
    "Cu": f"exists f. (fact(f) and holds_at(f, {A}) and exists w. (accessible({A}, w) and not holds_at(f, w)))",
    "Nb": f"exists x. (concrete(x) and forall w. (accessible({A}, w) -> exists_at(x, w)))",
    "Qr": (f"exists e x y. (measures(x, y) and outcome(e) and consequence(e, x) and holds_at(e, {A}) "
           "and not (exists c. (before(c, e) and determines(c, e))))"),
    # --- composition, coincidence, persistence, time ----------------------
    "Oc": "exists x y. (part_of(y, x) and not part_of(x, y))",
    "Rs": "exists a b. not (exists x. (part_of(a, x) and part_of(b, x)))",
    "Ab": "human(we) and animal(we)",
    "So": "thinks(we) and not material(we)",
    "Se": "exists s l. (statue(s) and lump(l) and clay(l) and constitutes(l, s))",
    "St": f"forall s l. (statue(s) and lump(l) and clay(l) and constitutes(l, s) -> {_same('s', 'l')})",
    "Sm": ("exists s l. (statue(s) and lump(l) and clay(l) and constitutes(l, s) and "
           f"(exists w. (accessible({A}, w) and holds_at(the_squashing, w) and exists_at(l, w))) and "
           f"not (exists w. (accessible({A}, w) and holds_at(the_squashing, w) and exists_at(s, w))))"),
    "Wb": ("(forall x w v. (world(w) and world(v) and exists_at(x, w) and exists_at(x, v) -> "
           "(forall p. (holds_at(p, w) <-> holds_at(p, v))))) and "
           "(exists x y w v. (exists_at(x, w) and exists_at(y, v) and resembles(y, x) and "
           "not (forall p. (holds_at(p, w) <-> holds_at(p, v)))))"),
    "Lr": "forall w. (world(w) -> concrete(w))",
    "Tp": ("forall x. (persists(x) -> exists y z t u. (time(t) and time(u) and before(t, u) and "
           "part_of(y, x) and part_of(z, x) and located(y, t) and not located(y, u) and "
           "located(z, u) and not located(z, t)))"),
    "Pz": "forall x. (real(x) and concrete(x) -> located(x, now))",
    "Et": ("exists x t. (time(t) and before(now, t) and real(x) and concrete(x) and "
           "located(x, t) and not located(x, now))"),
    "Tr": "exists t. (time(t) and real(t))",
    "Gk": (f"{_traveller('the_traveller')} and exists a. ({_kills_grandfather('a', 'the_traveller')} "
           "and available(a, the_traveller))"),
    "Gu": (f"{_traveller('the_traveller')} and (exists g y. (grandfather(g, the_traveller) and "
           f"parent(g, y))) and not (exists a w. ({_kills_grandfather('a', 'the_traveller')} and "
           f"world(w) and (forall p. (fact(p) and holds_at(p, {A}) -> holds_at(p, w))) and "
           "holds_at(a, w)))"),
    "Tt": ("exists x t u. (time(t) and time(u) and before(u, t) and located(x, t) and "
           "travels(x, u))"),
    "Ss": ("(exists p. (point(p) and place(p))) and forall p x. (point(p) and place(p) and "
           "material(x) and located(x, p) -> not depends(p, x))"),
    "Wh": "exists x p q. (place(p) and place(q) and not overlaps(p, q) and located(x, p) and located(x, q))",
    "Hp": "exists x. heap(x)",
    "Sh": ("exists x y g. (heap(y) and not heap(x) and grain(g) and part_of(g, y) and "
           "not part_of(g, x) and (forall z. (part_of(z, x) -> part_of(z, y))) and "
           f"(forall z. (grain(z) and part_of(z, y) and not part_of(z, x) -> {_same('z', 'g')})))"),
    # --- universals and properties ---------------------------------------
    "Px": "exists x. property(x)",
    "Ua": f"exists u. {_univ('u')}",
    "Uu": f"exists u. ({_univ('u')} and not (exists x. instance(x, u)))",
    "Ub": f"exists u. {_transcendent('u')}",
    "Fs": f"forall u. ({_transcendent('u')} -> instance(u, u))",
    "To": "exists u. (property(u) and individual(u))",
    "Cy": "forall u. (property(u) -> set(u) and (forall x. (instance(x, u) <-> member(x, u))))",
    "Hk": (f"exists f g. (property(f) and property(g) and not {_same('f', 'g')} and "
           "(forall x. (instance(x, f) <-> instance(x, g))))"),
    "Z": "exists f. (fact(f) and not natural(f))",
    # --- personal identity, survival, death ------------------------------
    "Ps": f"forall x y. (person(x) and continuous(y, x) -> {_same('x', 'y')})",
    "Fi": f"exists o l r. ({_FISSION})",
    "Ib": f"exists o l r. ({_FISSION} and {_same('o', 'l')} and {_same('o', 'r')})",
    "Tu": ("person(the_scanned) and copy(the_replica, the_scanned) and "
           "continuous(the_replica, the_scanned)"),
    "Tv": _same("the_scanned", "the_replica"),
    "Ed": ("forall x. (subject(x) and dies(x) -> exists t. (time(t) and "
           "(forall u. (time(u) and before(t, u) -> not located(x, u)))))"),
    # --- mind: consciousness, supervenience, function --------------------
    "Q": f"exists s c. {_pchar('c', 's')}",
    "Rh": ("forall s t. (conscious(s) and conscious(t) and "
           "(forall p. (represents(s, p) <-> represents(t, p))) -> "
           f"(forall c. ({_pchar('c', 's')} <-> {_pchar('c', 't')})))"),
    "Iv": ("exists s t c d. ((forall p. (represents(s, p) <-> represents(t, p))) and "
           f"{_pchar('c', 's')} and not {_pchar('c', 't')} and {_pchar('d', 't')})"),
    "Pg": (f"(exists s p. (mental(s) and state(s) and content(p, s))) and "
           f"forall s. (mental(s) and state(s) and (exists p. content(p, s)) -> "
           f"exists c. ({_pchar('c', 's')} and (forall t. ({_pchar('c', 't')} -> "
           f"(forall p. (content(p, t) <-> content(p, s)))))))"),
    "Uc": (f"exists s p. (mental(s) and state(s) and content(p, s) and not (exists c. {_pchar('c', 's')}) "
           "and not (exists t. (conscious(t) and derives(p, t))))"),
    "N": (f"exists w v s. (world(w) and world(v) and {_phys_dup('w', 'v')} and mental(s) and "
          "state(s) and exists_at(s, w) and not exists_at(s, v))"),
    "Aq": (f"{_conscious_at(A)} and exists w. (accessible({A}, w) and {_phys_dup('w', A)} and "
           f"not {_conscious_at('w')})"),
    "Dp": f"forall f g. (property(f) and mental(f) and property(g) and physical(g) -> not {_same('f', 'g')})",
    "C": "exists m b x. (mental(m) and behaviour(b, x) and causes(m, b))",
    "Cw": ("(exists a. does(we, a)) and forall a. (does(we, a) -> "
           "exists c. (event(c) and mental(c) and conscious(c) and causes(c, a)))"),
    "Fn": "forall m. (mental(m) and (state(m) or property(m)) -> functional(m))",
    "Og": f"forall x y. (conscious(x) and not state(x) and {_same_org('x', 'y')} -> conscious(y))",
    "Bs": (f"exists c b h. (computer(c) and brain(b) and human(h) and part_of(b, h) and "
           f"{_same_org('c', 'b')})"),
    "Kd": ("exists c p. (computer(c) and program(p) and runs(c, p) and conscious(c) and "
           "(forall t. (computer(t) and runs(t, p) -> conscious(t))))"),
    "Iu": f"forall x. (conscious(x) <-> {_integrated('x')})",
    "Di": f"forall x p. (computer(x) and program(p) and runs(x, p) -> not {_integrated('x')})",
    "Uk": ("forall c b h. (computer(c) and brain(b) and human(h) and part_of(b, h) and "
           f"{_same_org('c', 'b')} -> conscious(c))"),
    "Aa": (f"exists x p. (computer(x) and exists_at(x, {A}) and program(p) and exists_at(p, {A}) and "
           "runs(x, p) and conscious(x))"),
    "Ai": "exists c p q. (computer(c) and program(p) and runs(c, p) and understands(c, q))",
    "Bu": f"exists x. (insect(x) and exists_at(x, {A}) and conscious(x))",
    "Vp": f"exists x. (plant(x) and exists_at(x, {A}) and conscious(x))",
    "Fu": f"exists x. (fish(x) and exists_at(x, {A}) and conscious(x))",
    "Ke": f"exists x. (cat(x) and exists_at(x, {A}) and conscious(x))",
    "Nw": f"exists x. (newborn(x) and human(x) and exists_at(x, {A}) and conscious(x))",
    "Ce": "forall x. (conscious(x) and not state(x) -> animal(x) and exists c. (cortex(c) and part_of(c, x)))",
    "Hf": ("forall x s. (instance(x, s) and state(s) and mental(s) and conscious(s) -> "
           "exists t. (thought(t) and instance(x, t) and about(t, s)))"),
    "Ph": "forall x. (physical(x) and basic(x) and concrete(x) -> conscious(x))",
    # --- Lucas-Penrose (lean/AuditMind.lean) ------------------------------
    "Mc": f"exists s. ({_formal_system('s')} and {_consistent('s')} and {_ours('s')})",
    "Oa": f"exists s. ({_formal_system('s')} and {_ours('s')})",
    "Gs": f"forall s. ({_formal_system('s')} and {_ours('s')} -> {_can_know('we', 'godel_sentence(s)')})",
    "Ud": f"exists p. ({_math('p')} and true(p) and not {_can_know('we', 'p')})",
    # --- belief and content ----------------------------------------------
    "Ba": "(exists x p. believes(x, p)) and (exists x p. desires(x, p))",
    "Fy": "theory(folk_psychology) and not true(folk_psychology)",
    "Rk": ("forall x p. (believes(x, p) <-> exists r. (internal(r, x) and stores(x, r) and "
           "content(p, r)))"),
    "Nx": ("believes(chess_program, queen_out_early) and not (exists r. (stores(chess_program, r) "
           "and content(queen_out_early, r)))"),
    "Dj": ("forall x p. (believes(x, p) <-> exists d. (pattern(d) and disposition(x, d) and "
           "about(d, p)))"),
    "Hj": ("forall x p. (believes(x, p) <-> exists s. (state(s) and instance(x, s) and "
           "conscious(s) and content(p, s)))"),
    "Bz": ("exists x p. (person(x) and paralysed(x) and believes(x, p) and "
           "not (exists d b. (disposition(x, d) and behaviour(b, x) and about(d, b))))"),
    # --- extended mind ----------------------------------------------------
    "Kq": ("(exists b. (brain(b) and part_of(b, otto) and coupled(ottos_notebook, b))) and "
           "reliable(ottos_notebook) and available(ottos_notebook, otto) and "
           "consults(otto, ottos_notebook) and trusts(otto, ottos_notebook)"),
    "Xm": ("forall e. (entry(e) and part_of(e, ottos_notebook) -> "
           "exists p. (content(p, e) and believes(otto, p)))"),
    "Ng": ("forall s. (cognitive(s) and state(s) -> exists p. (content(p, s) and "
           "not (exists c. (convention(c) and derives(p, c))) and "
           "not (exists t q. (state(t) and content(q, t) and derives(p, q)))))"),
    "Nn": ("forall m p. (mark(m) and part_of(m, ottos_notebook) and content(p, m) -> "
           "exists c. (convention(c) and derives(p, c)))"),
    # --- levels -------------------------------------------------------------
    "Vd": (f"forall h. (property(h) and higher_level(h) -> exists l. (property(l) and "
           f"lower_level(l) and {_same('h', 'l')}))"),
    "Ms": ("exists h l k. (property(h) and higher_level(h) and lower_level(l) and lower_level(k) "
           f"and not {_same('l', 'k')} and realizes(l, h) and realizes(k, h))"),
    # --- perception -----------------------------------------------------------
    "Hn": ("exists h v x. (experience(h, x) and experience(v, x) and indistinguishable(h, v) and "
           "not (exists o. (perceives(x, o) and about(h, o))) and "
           "(exists o. (perceives(x, o) and about(v, o))))"),
    "Ck": ("forall h v x. (experience(h, x) and experience(v, x) and indistinguishable(h, v) and "
           "not (exists o. (perceives(x, o) and about(h, o))) and "
           "(exists o. (perceives(x, o) and about(v, o))) -> "
           "(forall k. (kind(k) and basic(k) -> (instance(h, k) <-> instance(v, k)))))"),
    "Nk": "forall x e o. (experience(e, x) and perceives(x, o) and about(e, o) -> part_of(o, e))",
    # --- God, creation, evil (lean/Theology.lean) ------------------------
    "Y": f"exists g. (exists_at(g, {A}) and {_godlike('g')})",
    "Mb": f"exists b. {_max_great('b', A)}",
    "Go": f"exists w. (accessible({A}, w) and exists b. {_max_great('b', 'w')})",
    "Gz": f"exists w. (accessible({A}, w) and not (exists b. {_max_great('b', 'w')}))",
    "V": _has_evil(A),
    "Ne": (f"exists e. ((pain(e) or wrong(e)) and holds_at(e, {A}) and "
           "not (exists x a. (human(x) and chooses(x, a) and causes(a, e))))"),
    "Bc": (f"exists g. ({_god('g')} and {_feasible(A, 'g')} and "
           f"forall v. ({_feasible('v', 'g')} -> not better(v, {A})))"),
    "Fe": f"forall g. ({_god('g')} -> forall w. (accessible({A}, w) -> {_feasible('w', 'g')}))",
    "Bw": (f"exists v. (accessible({A}, v) and not {_has_evil('v')} and "
           f"(forall w. (world(w) and {_has_evil('w')} -> better(v, w))))"),
    "Gr": (f"exists e. ((pain(e) or wrong(e)) and holds_at(e, {A}) and forall g. ({_god('g')} -> "
           f"exists v. ({_feasible('v', 'g')} and better(v, {A}) and not holds_at(e, v))))"),
    "Fa": ("forall e. ((pain(e) or wrong(e)) and holds_at(e, the_actual_world) and "
           "not (exists x a. (human(x) and chooses(x, a) and causes(a, e))) -> "
           "exists x a. (creature(x) and not human(x) and free(x) and chooses(x, a) and causes(a, e)))"),
    "Nr": ("exists x. (person(x) and not believes(x, that_god_exists) and "
           "not resists(x, that_god_exists))"),
    "Dg": "exists x. designs(x, this_universe)",
    "Bm": ("forall f. (fact(f) and moral(f) and not (exists a. (attitude(a) and depends(f, a))) -> "
           "(forall w. (world(w) -> holds_at(f, w))) and not (exists g. (grounds(g, f) and not moral(g))))"),
    "Es": ("forall e. (knows(we, e) -> not supports(e, that_god_exists) and "
           "not (exists n. (opposite(n, that_god_exists) and supports(e, n))))"),
    "Gg": f"exists g. (understands(we, g) and not (exists x. (better(x, g) and {_thinkable('x')})))",
    "Eo": f"forall x. (understands(we, x) and not real(x) -> exists y. (better(y, x) and {_thinkable('y')}))",
    "Xi": "exists i. (island(i) and real(i) and not (exists j. (island(j) and better(j, i))))",
    # --- Molinism ---------------------------------------------------------
    "Cc": f"exists c. ({_ccf('c')} and true(c))",
    "Mk": (f"exists g. ({_god('g')} and (exists c. ({_ccf('c')} and knows(g, c))) and "
           f"forall c. ({_ccf('c')} and true(c) -> knows(g, c)))"),
    "Tw": (f"forall g w. ({_god('g')} and {_feasible('w', 'g')} -> exists a x. (act(a) and wrong(a) "
           "and holds_at(a, w) and creature(x) and free(x) and chooses(x, a)))"),
    "Fw": (f"exists g w. ({_god('g')} and {_feasible('w', 'g')} and (exists a x. (act(a) and "
           "not wrong(a) and holds_at(a, w) and creature(x) and free(x) and chooses(x, a))) and "
           "not (exists a x. (act(a) and wrong(a) and holds_at(a, w) and creature(x) and free(x) and "
           "chooses(x, a))))"),
    "Gd": f"forall c. ({_ccf('c')} and true(c) -> exists g. grounds(g, c))",
    "Hc": f"forall c. ({_ccf('c')} and true(c) -> {_about_past('c')})",
}

SKIPPED = {
    # free will and fatalism
    "R": "normative: moral responsibility is a basic normative notion",
    "S": "source freedom ('the way responsibility needs') is the contested notion itself; see CONCEPTS['free will']",
    "Cg": "'control over an outcome' has no primitive; it is what the concepts of free will dispute",
    # laws, causation, necessity
    "Id": "Humean ideas of necessary connection: a basic thesis about the origin of concepts",
    "Ww": "difference-making in the wide sense (some other facts kept the same): no primitive for holding facts fixed",
    "Th": "transfer of a conserved quantity: no primitive for physical quantities",
    "Od": "genuine overdetermination needs each cause to occur without the other in some world and still bring the effect about: no primitive for a cause occurring at a world",
    "Io": "Humean impressions: a basic thesis about the origin of concepts",
    "Rw": "'whether x rotates' would need rotating at a world; relations to other things at a world need world-relative relations, which holds_at(p, w) does not give",
    "Hh": "haecceitistic difference between worlds: basic thesis about modality",
    "Gy": "a claim about general relativity's equations; no primitive for them",
    # time, persistence, composition
    "As": "A-properties (pastness, presentness) as objective features: basic thesis",
    "Uv": "what goods we know of, and whether a good would justify God in allowing an evil: no primitive for either",
    "Ot": "whether God's knowledge is in time: no primitive for being in or outside time",
    "Xa": "incompatible A-properties of an event: A-properties have no primitive (see As)",
    "Tg": "normative (rational relief)",
    "Ch": "change in intrinsic properties needs time-indexed instantiation (a function such as stage(x, t) would take the perdurantist side)",
    "Sc": "change needs time-indexed instantiation (see Ch)",
    "Ve": "vague composition: 'whether things compose' is not a term",
    "Sb": "higher-order vagueness: no primitive for borderline cases",
    "Cl": "the truth of one cutoff statement 'n grains make a heap': the first-order layer is classical, so it cannot keep this apart from Sh",
    # modality and metaontology
    "Pw": "a methodological thesis about modal theorizing",
    "Ef": "a methodological thesis about ersatz worlds",
    "Hu": "a semantic thesis about de re modal statements",
    "Hv": "metaontological thesis about languages and their answers",
    "Qv": "metaontological thesis about meanings of 'exists'",
    "Ey": "metaontological thesis about trivial inferences",
    "Ev": "a thesis about observation and existence questions",
    "Mv": "'universe' is a name (a constant), not a predicate: equality can count, but there are no universes to count",
    # properties
    "Ir": "instantiation regress: needs a relation applied to a thing and a property",
    "Rm": "primitive resemblance: basic thesis",
    # mind
    "Sz": "a thesis about the form of physical truths",
    "Xh": "ideal conceivability and a priori entailment: no primitives",
    "Mm": "intrinsic natures that physics does not describe: basic thesis",
    "Qm": "a thesis about the explanation of judgments",
    "Qj": "normative (reason to believe)",
    "Qx": "a thesis about phenomenal concepts and their explanation",
    "Ny": "radical emergence: basic thesis",
    "Kj": "experience combination: basic thesis",
    "Pm": "phenomenal principle: needs appearance of qualities to a subject",
    "Tx": "transparency: needs qualities shown on introspection",
    "Sj": "sense data: 'directly conscious of' has no primitive",
    "Vs": "a thesis about which relation can state inter-level dependence",
    "Vz": "a thesis about which relation can state inter-level dependence",
    "Vn": "a thesis about which relation can state inter-level dependence",
    "Nz": "'not functional roles' for moral properties: thesis outside this group",
    "Lb": "empirical timing of the readiness potential",
    "Vt": "empirical: veto of a started act",
    "Fr": "empirical: fish behaviour under injury",
    "Bx": "empirical: neuron counts",
    "Om": "functional parity with biological memory is the thesis itself",
    "Tl": "a theory of content: 'fixed by' history and function",
    "Il": "a theory of content: inferential role",
    "Ii": "a theory of content: best interpretation",
    "Pt": "content as primitive: basic thesis",
    "Hw": "Swampman: thought experiment about content without history",
    "Sq": "content sharing across different beliefs: thesis",
    "Dy": "determinacy of meaning: basic thesis",
    "Ue": "uploading scenario: survival through destruction and emulation",
    "Ug": "uploading scenario: gradual replacement",
    # survival and death
    "Mt": "normative (what matters)",
    "On": "how many persons exist before a fission: multiple occupancy needs persons that share stages, and stages have no primitive",
    "Bv": "having the same brain: no primitive for brains",
    "Db": "normative",
    "Pb": "normative",
    "Ig": "normative",
    "Hx": "timing of death's harm: thesis",
    # theology
    "Bg": "normative",
    "Ee": "normative",
    "Wa": "expected value is numeric",
    "Ft": "empirical: fine-tuning has no primitive",
}

POSTULATES = [
    ("actual world", f"world({A}) and actual({A})",
     "the_actual_world names the actual world"),
    ("truth", f"forall p. (true(p) <-> holds_at(p, {A}))",
     "truth simpliciter is truth at the actual world"),
    ("knowledge is factive", "forall x p. (knows(x, p) -> true(p))",
     "what is known is true"),
    ("accessibility relates worlds", "forall w v. (accessible(w, v) -> world(w) and world(v))",
     "accessibility is a relation between worlds"),
    ("S5 reflexive", "forall w. (world(w) -> accessible(w, w))",
     "metaphysical possibility obeys S5 (Lean builds S5 into Theism)"),
    ("S5 symmetric", "forall w v. (accessible(w, v) -> accessible(v, w))",
     "metaphysical possibility obeys S5"),
    ("S5 transitive", "forall w v u. (accessible(w, v) and accessible(v, u) -> accessible(w, u))",
     "metaphysical possibility obeys S5"),
    ("available acts can be done",
     "forall x a. (act(a) and available(a, x) -> exists w. (world(w) and holds_at(a, w)))",
     "an available act leads to some world (NoChoice: every action leads somewhere)"),
    ("doing is actual", f"forall x a. (does(x, a) -> act(a) and holds_at(a, {A}))",
     "what an agent does is an act, and it is actually done"),
    ("acts are events", "forall a. (act(a) -> event(a))",
     "an act is an event"),
    ("acts are behaviour", "forall x a. (does(x, a) -> behaviour(a, x))",
     "an act an agent does is behaviour of that agent (Lean: actBehaviour)"),
    ("effect is the converse of cause", "forall x y. (effect_of(x, y) <-> causes(y, x))",
     "primitives: 'x is an effect of y' says that y causes x"),
    ("later is the converse of earlier", "forall x y. (later(x, y) <-> before(y, x))",
     "primitives: 'x is later than y' says that y is earlier than x"),
    ("smaller is the converse of larger", "forall x y. (smaller(x, y) <-> larger(y, x))",
     "primitives: 'x is smaller than y' says that y is larger than x"),
    ("include is the converse of part", "forall x y. (includes(x, y) <-> part_of(y, x))",
     "primitives: 'x includes y' says that y is part of x"),
    ("offspring is the converse of parent", "forall x y. (offspring(x, y) <-> parent(y, x))",
     "primitives: 'x is an offspring of y' says that y is a parent of x"),
    ("the supernatural is not natural", "forall x. (supernatural(x) -> not natural(x))",
     "primitives: 'supernatural' means beyond nature; it leaves open whether anything is"),
    ("the past is actual", f"holds_at(the_past, {A})",
     "the_past names the actual past"),
    ("animals are material", "forall x. (animal(x) -> material(x))",
     "an animal is a material organism"),
    ("animals have parts",
     "forall x. (animal(x) -> exists y. (cell(y) and part_of(y, x) and not part_of(x, y)))",
     "an animal is made of cells"),
    ("lumps have parts",
     "forall x. (lump(x) -> exists y. (part_of(y, x) and not part_of(x, y)))",
     "a lump of stuff is made of smaller bits"),
    ("conscious states make conscious beings",
     "forall x s. (instance(x, s) and state(s) and mental(s) and conscious(s) -> conscious(x))",
     "whatever is in a conscious mental state is conscious"),
    ("conscious beings have conscious states",
     "forall x. (conscious(x) and not state(x) -> "
     "exists s. (state(s) and mental(s) and conscious(s) and instance(x, s)))",
     "a conscious being is in some conscious mental state"),
    ("functional facts follow physical duplication",
     f"forall w v x. ({_phys_dup('w', 'v')} and functional(x) -> (exists_at(x, w) <-> exists_at(x, v)))",
     "a functional role is a pattern of physical causes and effects, so physical "
     "duplicates are functional duplicates (Lean: dupOrg)"),
    ("the proposition that x knows p",
     "forall x p. (true(that_knows(x, p)) <-> knows(x, p))",
     "primitives.FUNCTIONS: that_knows(x, p) is true just when x knows p"),
    ("the proposition that x believes p",
     "forall x p. (true(that_believes(x, p)) <-> believes(x, p))",
     "primitives.FUNCTIONS: that_believes(x, p) is true just when x believes p"),
    ("Gödel: a consistent formal system does not prove its Gödel sentence",
     f"forall s. ({_formal_system('s')} and {_consistent('s')} -> not proves(s, godel_sentence(s)))",
     "Gödel's first incompleteness theorem (Lean MathPart.godelUnprovable); both sides of "
     "the Lucas-Penrose debate accept it"),
    ("Gödel: the Gödel sentence of a consistent formal system is a true mathematical statement",
     f"forall s. ({_formal_system('s')} and {_consistent('s')} -> "
     f"{_math('godel_sentence(s)')} and true(godel_sentence(s)))",
     "Gödel 1931 (Lean MathPart.godelTrue); both sides of the Lucas-Penrose debate accept it"),
]


CONCEPTS = {
    "free will": [
        ("leeway: could have done otherwise", "x", leeway("x")),
        ("ultimacy: acts not necessitated by an unchosen past and laws", "x",
         f"exists a. does(x, a) and forall a. (does(x, a) -> not (forall w. (world(w) and "
         f"holds_at(the_past, w) and {_our_laws('w')} -> holds_at(a, w))))"),
        ("reasons-responsiveness: the acting mechanism would refrain given a sufficient reason", "x",
         reasons_responsive("x")),
        ("agent causation: the agent itself causes its acts", "x",
         "agent(x) and forall a. (does(x, a) -> causes(x, a))"),
        ("acting from one's will: what one does, one wills", "x",
         "agent(x) and forall a. (does(x, a) -> wills(x, a))"),
    ],
    "person": [
        ("psychological view: a thinker whose identity over time consists in psychological "
         "continuity", "x", "thinks(x) and forall y. ((y = x) <-> continuous(y, x))"),
        ("animalism: a human animal", "x", "human(x) and animal(x)"),
        ("soul view: an immaterial thinker", "x", "thinks(x) and not material(x)"),
    ],
    "physical": [
        ("identity: is itself physical (the base notion, not analysed further)", "x", "physical(x)"),
        ("supervenience: exists wherever the physical facts are the same",
         "x", f"forall w v. (world(w) and world(v) and {_phys_dup('w', 'v')} -> "
              "(exists_at(x, w) <-> exists_at(x, v)))"),
        ("realization: realized by something physical", "x",
         "exists y. (physical(y) and realizes(y, x))"),
    ],
    "God": [
        ("classical theism: omnipotent, omniscient, wholly good, necessary and uncreated", "x",
         f"{_godlike('x')} and (forall w. (world(w) -> exists_at(x, w))) and "
         "not (exists y. creates(y, x))"),
        ("perfect being: nothing is or could be better", "x",
         f"forall w. (accessible({A}, w) -> not (exists y. (exists_at(y, w) and better(y, x))))"),
        ("maximal greatness: God-like and existing in every possible world", "x",
         _max_great("x", A)),
        ("designer: the one who designed this universe", "x", "designs(x, this_universe)"),
        ("limited god: wholly good but not able to do everything", "x",
         "good(x) and not (exists a. (does(x, a) and wrong(a))) and "
         "not (forall a. (act(a) -> able(x, a)))"),
    ],
    "cause": [
        ("difference-making: without it, the effect would not happen", "c",
         f"exists e. (holds_at(c, {A}) and holds_at(e, {A}) and {_differs('c', 'e')})"),
        ("production: an actual sufficient condition", "c",
         f"exists e. (holds_at(c, {A}) and holds_at(e, {A}) and sufficient(c, e))"),
        ("necessary connection: necessitates its effect", "c", "exists e. necessitates(c, e)"),
        ("lawful regularity: a law summarizes both it and its effect", "c",
         "exists e l. (law(l) and summarizes(l, c) and summarizes(l, e) and holds_at(c, "
         f"{A}) and holds_at(e, {A}))"),
    ],
    "conscious being": [
        ("higher-order thought: has thoughts about its own conscious states", "x",
         "exists s t. (instance(x, s) and mental(s) and thought(t) and instance(x, t) and about(t, s))"),
        ("integrated information: has information that no proper part has", "x", _integrated("x")),
        ("phenomenal: feels an intrinsic quality of one of its mental states", "x",
         "exists s c. (instance(x, s) and mental(s) and property(c) and intrinsic(c, s)"
         " and feels(x, c))"),
        ("cortical: an animal with a cortex", "x",
         "animal(x) and exists c. (cortex(c) and part_of(c, x))"),
    ],
    "property": [
        ("universal: one and the same in all its instances", "u",
         "general(u) and forall x. (instance(x, u) -> intrinsic(u, x))"),
        ("trope: a particular quality of exactly one thing", "u",
         "individual(u) and exists x. (instance(x, u) and intrinsic(u, x) and"
         " forall y. (instance(y, u) -> y = x))"),
        ("class: the set of its instances", "u",
         "set(u) and forall x. (instance(x, u) <-> member(x, u))"),
    ],
}
