"""Atom definitions for the knowing group: epistemology, language, logic,
mathematics, science and aesthetics.

Conventions:
- A belief is a proposition p that a subject x believes: believes(x, p).
  x has a justified belief in p when x believes p and x possesses
  something that justifies p: owns(x, j) and justifies(j, p).
- A priori knowledge: knowledge justified by reflection, not by anything
  empirical (reflection(r), not empirical(r), justifies(r, p)).
- A sentence s and its negation n: opposite(n, s); s is false when some
  negation of s is true (as in defs_being). "s is true" is a sentence t
  with ascribes(t, being_true, s). Truth at a world is holds_at(s, w);
  true(s) is holding at the actual world.
- Having a property: instance(x, q).
- "Other than" is rendered by a proper-part or differing-relation
  condition and "exactly one" by agreement in what holds; both were
  written before the logic had '='. They say no more than the text.
- Names of particular propositions, sentences and theories are
  constants (not_biv, picture_theory, ...).
"""

# --- shared pieces ----------------------------------------------------------


def jb(x, p):
    """x has a justified belief in p."""
    return f"(believes({x}, {p}) and exists j9. (justifies(j9, {p}) and owns({x}, j9)))"


def apk(x, p):
    """x knows p a priori: knows it, justified by reflection, not by experience."""
    return (f"(knows({x}, {p}) and exists r9. (reflection(r9) and not empirical(r9) "
            f"and justifies(r9, {p})))")


def reflectively_justifiable(p):
    """p is true and reflection alone could justify it (knowable a priori)."""
    return f"(true({p}) and exists r9. (reflection(r9) and not empirical(r9) and justifies(r9, {p})))"


def best(t):
    """t is one of our best scientific theories."""
    return (f"(theory({t}) and scientific({t}) and accept(we, {t}) and "
            f"not exists t9. (theory(t9) and scientific(t9) and better(t9, {t})))")


def f(template, *args):
    return template.format(*args)


MS = "(mathematical({0}) and statement({0}))"          # a mathematical statement
AE = "(aesthetic({0}) and experience({0}, {1}))"        # {0}: an aesthetic experience of {1}
SENSIBLE = "(exists q9. (property(q9) and perceives({0}, q9)))"
PERCEPTUAL = ("(believes(we, {0}) and exists y9. (ordinary(y9) and about({0}, y9) "
              "and perceives(we, y9)))")
WE_JUSTIFIED_NOT_BIV = "(justifies({0}, not_biv) and owns(we, {0}))"
REAL_UNIVERSE = "(structure({0}) and real({0}) and exists x9. (set(x9) and part_of(x9, {0})))"
OBVIOUS_INDEXICAL = ("(expression({0}) and obvious({0}) and "
                     "exists c9 y9. (context(c9, y9) and needs({0}, c9)))")
CONTEXT_NEEDING = "(expression({0}) and exists c9 y9. (context(c9, y9) and needs({0}, c9)))"
SHIFTS = ("(exists u9 v9 p9. (instance(u9, {0}) and instance(v9, {0}) and content(p9, u9) "
          "and not content(p9, v9)))")
SPEAKER = "(human({0}) and uses({0}, {1}) and word({1}))"
MEANING_STRUCTURE = ("(structure({0}) and forall x9. ((part_of(x9, {0}) and not part_of({0}, x9)) "
                     "-> exists w9. (expression(w9) and means(w9, x9))))")
GODLIKE = ("((forall a7. (act(a7) -> able({0}, a7))) and (forall p7. (true(p7) -> knows({0}, p7))) "
           "and good({0}) and not (exists a7. (does({0}, a7) and wrong(a7))))")  # = defs_being._godlike
TRANSPARENT = ("forall t s w. (ascribes(t, being_true, s) -> ((holds_at(t, w) <-> holds_at(s, w)) "
               "and forall n m. ((opposite(n, t) and opposite(m, s)) -> "
               "(holds_at(n, w) <-> holds_at(m, w)))))")
NEC = "(forall w9. (world(w9) -> holds_at({0}, w9)))"
REVISABLE = ("exists a9 e9. (revises(a9, {0}) and rational(a9) and empirical(e9) "
             "and reason(e9, a9))")
NON_EPISTEMIC_REASON = ("exists v9. (not epistemic(v9) and (moral(v9) or practical(v9) "
                        "or social(v9)) and reason(v9, {0}))")
SCI_HYP = "(hypothesis({0}) and scientific({0}))"
ACT_TYPE = "(kind({0}) and forall a9. (instance(a9, {0}) -> act(a9)))"
DISTINCTIVE = ("(forall e9. ((exists o9. experience(e9, o9)) -> "
               "(aesthetic(e9) <-> instance(e9, {0}))))")

# --- definitions --------------------------------------------------------------

DEFS = {
    # epistemology, regress, knowledge analysis
    "Kw": "exists p y. (knows(we, p) and about(p, y) and external(y) and ordinary(y))",
    "X": "knows(we, not_biv)",
    "W": "exists r p. (epistemic(r) and normative(r) and reason(r, p) and proposition(p))",
    "Js": f"exists p. {jb('we', 'p')}",
    "Fj": f"exists x p. ({jb('x', 'p')} and not true(p))",
    "Fo": f"exists x p. ({jb('x', 'p')} and not exists q. (believes(x, q) and reason(q, p)))",
    "Hr": f"forall x p. ({jb('x', 'p')} -> exists r. (owns(x, r) and reason(r, p)))",
    "Ob": "forall x r p. ((believes(x, p) and reason(r, p)) -> believes(x, r))",
    "Cr": (f"exists x p s. ({jb('x', 'p')} and system(s) and part_of(p, s) and owns(x, s) "
           "and justifies(s, p) and not (exists b. (basic(b) and justifies(b, p))) and "
           "forall q. (part_of(q, s) -> (believes(x, q) and exists r. (part_of(r, s) "
           "and supports(r, q)))))"),
    "Iy": (f"exists x p c. ({jb('x', 'p')} and chain(c) and not finite(c) and not repeats(c) "
           "and owns(x, c) and justifies(c, p) and forall r. (part_of(r, c) -> exists r2. "
           "(part_of(r2, c) and reason(r2, r))))"),
    "Gl": (f"exists x p q. ({jb('x', 'p')} and true(p) and lucky(p) and infers(x, p, q) "
           f"and {jb('x', 'q')} and not true(q))"),
    "Br": (f"exists x p. ({jb('x', 'p')} and true(p) and lucky(p) and "
           "forall q. (infers(x, p, q) -> true(q)))"),
    "Jk": f"forall x p. (knows(x, p) <-> ({jb('x', 'p')} and true(p)))",
    "Nl": (f"forall x p. (knows(x, p) <-> ({jb('x', 'p')} and true(p) and "
           "forall q. (infers(x, p, q) -> true(q))))"),
    # the further condition c applies to x's believing p (that_believes(x, p)), so it can
    # depend on the knower as well as the proposition (e.g. x's justification for p)
    "An": ("exists c. forall x p. (knows(x, p) <-> (believes(x, p) and true(p) and "
           "applies(c, that_believes(x, p))))"),
    "Ks": "state(knowing) and mental(knowing)",
    # justification
    "Ji": ("forall x y p. (((forall q. ((exists r. (reflection(r) and owns(x, r) and justifies(r, q))) "
           "<-> (exists r. (reflection(r) and owns(y, r) and justifies(r, q))))) and believes(x, p) "
           f"and believes(y, p)) -> ({jb('x', 'p')} <-> {jb('y', 'p')}))"),
    "Rl": (f"forall x p. (believes(x, p) -> ({jb('x', 'p')} <-> exists q. (process(q) and "
           "reliable(q) and causes(q, p))))"),
    "Nd": ("forall v d. ((demon(d) and deceives(d, v) and forall e. (experience(e, v) <-> "
           "experience(e, we))) -> forall p. ((believes(v, p) and believes(we, p)) -> "
           f"({jb('v', 'p')} <-> {jb('we', 'p')})))"),
    "Cv": ("forall x q p. ((clairvoyant(x) and process(q) and reliable(q) and skill(q, x) and "
           "causes(q, p) and believes(x, p) and not exists r. (owns(x, r) and reason(r, q))) -> "
           f"not {jb('x', 'p')})"),
    "Yc": f"exists x p. ((child(x) or animal(x)) and {jb('x', 'p')})",
    # skeptic responses
    "Jn": f"exists j. {f(WE_JUSTIFIED_NOT_BIV, 'j')}",
    "Xk": (f"exists j p. ({f(WE_JUSTIFIED_NOT_BIV, 'j')} and depends(j, p) and "
           f"{f(PERCEPTUAL, 'p')} and {jb('we', 'p')})"),
    "Xj": (f"exists j. ({f(WE_JUSTIFIED_NOT_BIV, 'j')} and not exists p. (depends(j, p) "
           f"and {f(PERCEPTUAL, 'p')}))"),
    "Xe": ("(exists e. (experience(e, we) and supports(e, not_biv) and not supports(e, biv))) "
           f"and not exists p. ({f(PERCEPTUAL, 'p')} and supports(p, not_biv))"),
    "Xr": ("exists q. (process(q) and reliable(q) and justifies(q, not_biv) and "
           "not exists e. supports(e, not_biv))"),
    "Xt": ("exists r. (practical(r) and reason(r, not_biv) and "
           "not exists e. supports(e, not_biv))"),
    # a priori
    "Ap": f"exists p. {apk('we', 'p')}",
    "Gw": f"exists p. (about(p, geometry) and about(p, space) and {apk('we', 'p')})",
    "Py": f"exists p. (philosophical(p) and {apk('we', 'p')})",
    "Pa": ("forall t c. ((thought(t) and owns(we, t) and content(c, t)) -> "
           f"exists p. (about(p, t) and about(p, c) and {apk('we', 'p')}))"),
    "Wt": apk("we", "water_thoughts_need_water"),
    "Aw": reflectively_justifiable("water_exists"),
    "Ea": reflectively_justifiable("externalism"),
    "Im": f"forall p. (statement(p) -> {f(REVISABLE, 'p')})",
    "Xl": f"forall p. ((statement(p) and law(p) and about(p, logic)) -> {f(REVISABLE, 'p')})",
    "Hy": ("forall x c. ((concept(c) and learns(x, c)) -> exists h. (hypothesis(h) and "
           "tests(x, h) and uses(h, c)))"),
    "Ni": "exists c. (concept(c) and innate(c))",
    # mathematics, foundations, continuum
    "Km": f"exists p. ({f(MS, 'p')} and knows(we, p))",
    "Tm": f"exists p. ({f(MS, 'p')} and true(p))",
    "Ao": "exists x. (abstract(x) and mathematical(x) and not statement(x))",
    "Fg": f"game(mathematics) and forall p. ({f(MS, 'p')} -> not exists x. about(p, x))",
    "La": "forall p. ((theorem(p) and about(p, arithmetic)) -> consequence(p, logic))",
    "Lo": "proves(logic, infinitely_many_things_exist)",
    "Ko": f"forall p. (({f(MS, 'p')} and true(p)) -> exists r y. (proves(r, p) and builds(r, y)))",
    "Nt": "forall x. (((mathematical(x) or number(x)) and not statement(x)) -> set(x))",
    "Us": ("(forall n. (number(n) -> exists s. (structure(s) and place(n) and part_of(n, s)))) "
           f"and forall p. ({f(MS, 'p')} -> exists s. (structure(s) and about(p, s)))"),
    "Wo": "exists x. (fact(x) and forall n. (number(n) -> determines(x, n)))",
    "Uw": (f"exists v. ({f(REAL_UNIVERSE, 'v')} and forall w. ({f(REAL_UNIVERSE, 'w')} "
           "-> forall p. (holds_at(p, w) <-> holds_at(p, v))))"),
    "Mw": (f"exists v w. ({f(REAL_UNIVERSE, 'v')} and {f(REAL_UNIVERSE, 'w')} and "
           "holds_at(ch, v) and not holds_at(ch, w))"),
    "Cz": (f"(forall v. ({f(REAL_UNIVERSE, 'v')} -> holds_at(ch, v))) or "
           f"(forall v. ({f(REAL_UNIVERSE, 'v')} -> not holds_at(ch, v)))"),
    "Sk": "concept(set_of_reals) and exact(set_of_reals)",
    # science
    "Su": (f"forall t. ({best('t')} -> (successful(t) and exists p. (predicts(t, p) "
           "and true(p))))"),
    "Ix": f"forall t. ({best('t')} -> needs(t, mathematics))",
    "Ie": ("forall p e. ((knows(we, e) and explains(p, e) and not exists q. (explains(q, e) "
           "and better(q, p))) -> exists j. justifies(j, p))"),
    "Ij": "forall i. ((inference(i) and instance(i, induction)) -> exists j. justifies(j, i))",
    "Nj": "exists j. (justifies(j, induction) and not depends(j, induction))",
    "Mq": "forall m. ((method(m) and uses(philosophy, m)) -> (scientific(m) and natural(m)))",
    # science and values
    "Ha": "exists x h. (scientist(x) and hypothesis(h) and (accept(x, h) or rejects(x, h)))",
    "Pu": ("exists h. (hypothesis(h) and research(h) and forall x y. ((accept(x, h) and "
           "not true(h)) -> not harms(x, y)))"),
    "Lv": (f"(exists h. {f(SCI_HYP, 'h')}) and forall h. ({f(SCI_HYP, 'h')} -> "
           f"{f(NON_EPISTEMIC_REASON, 'h')})"),
    "Vl": f"exists h. ({f(SCI_HYP, 'h')} and {f(NON_EPISTEMIC_REASON, 'h')})",
    "Tz": ("exists h c t k. (chemical(c) and hypothesis(h) and about(h, c) and threshold(t) "
           "and sufficient(t, h) and bad(k) and cost(k, h) and depends(t, k))"),
    # selection
    "Gj": "exists g. (gene(g) and affect(natural_selection, g))",
    "Ok": "exists o. (organism(o) and affect(natural_selection, o))",
    "Ru": "forall x. (affect(natural_selection, x) -> exists y. (copy(y, x) and exact(y)))",
    "Gh": ("forall g e. ((gene(g) and causes(g, e) and reproduction(e)) -> exists h. "
           "(gene(h) and connected(g, h) and depends(e, h)))"),
    "Ox": ("exists g. (gene(g) and spreads(g) and forall o. ((organism(o) and carries(o, g)) "
           "-> lowers(g, o)))"),
    # quantum
    "Wq": ("forall s x q. ((system(s) and instance(x, wave_function) and about(x, s) and "
           "property(q) and physical(q) and instance(s, q)) -> describes(x, q))"),
    "Dq": ("forall x y. (measures(x, y) -> exists o. (outcome(o) and output(o, x) and "
           "determinate(o) and not exists o2 o3. (outcome(o2) and outcome(o3) and "
           "output(o2, x) and output(o3, x) and opposite(o2, o3))))"),
    "Hq": ("forall x. (particle(x) -> exists l. (located(x, l) and exact(l) and "
           "not exists y. (instance(y, wave_function) and describes(y, l))))"),
    "We": ("forall y. (instance(y, wave_function) -> ((exists x i. (agent(x) and "
           "(information(i) or attitude(i)) and owns(x, i) and describes(y, i))) and "
           "not exists s. (state(s) and physical(s) and describes(y, s))))"),
    "Os": ("forall s. ((system(s) and describes(quantum_mechanics, s)) -> exists x. "
           "(state(x) and physical(x) and real(x) and instance(s, x)))"),
    "Bq": "forall o r. ((outcome(o) and assigns(quantum_mechanics, r, o)) -> chance(o, r))",
    # credence, disagreement, sleeping beauty
    "Fc": ("exists t. (threshold(t) and forall x p. (believes(x, p) <-> exists r. "
           "(credence(x, p, r) and larger(r, t))))"),
    "Cb": ("forall x. (rational(x) -> exists w. (world(w) and forall p. (believes(x, p) "
           "-> holds_at(p, w))))"),
    "Cj": ("forall x p q c. ((rational(x) and believes(x, p) and believes(x, q) and "
           "forall w. (holds_at(c, w) <-> (holds_at(p, w) and holds_at(q, w)))) -> believes(x, c))"),
    "Bb": ("forall x p r. (credence(x, p, r) -> exists q. (believes(x, q) and about(q, p) "
           "and about(q, r)))"),
    "Mg": ("exists x y p. (peer(x, y) and epistemic(p) and believes(x, p) and denies(y, p) "
           "and about(p, peer_disagreement))"),
    "Nv": "not exists e. (gains(sleeping_beauty, e) and new(e) and about(e, the_coin))",
    # propositions
    "Qi": ("forall x y. (((forall p. (says(y, p) -> believes(x, p))) and says(y, snow_is_white)) "
           "-> believes(x, snow_is_white))"),
    "Po": ("exists p. (proposition(p) and exists x. (believes(x, p) or asserts(x, p) "
           "or doubts(x, p)))"),
    "Wz": ("forall p q. ((proposition(p) and proposition(q) and forall w. (world(w) -> "
           "(holds_at(p, w) <-> holds_at(q, w)))) -> forall x. ((believes(x, p) <-> believes(x, q)) "
           "and (knows(x, p) <-> knows(x, q)))) and forall p. (proposition(p) -> "
           "(set(p) and forall w. (member(w, p) <-> (world(w) and holds_at(p, w)))))"),
    "Hi": (f"exists x p q. (proposition(p) and proposition(q) and {f(NEC, 'p')} and "
           f"{f(NEC, 'q')} and believes(x, p) and not believes(x, q))"),
    "Sn": ("forall p. (proposition(p) -> (abstract(p) and structure(p) and "
           "(exists x. (part_of(x, p) and not part_of(p, x))) and forall x. ((part_of(x, p) and "
           "not part_of(p, x)) -> exists w. (expression(w) and means(w, x)))))"),
    "Uq": ("forall p. (proposition(p) -> (abstract(p) and not exists x. (part_of(x, p) "
           "and not part_of(p, x))))"),
    "Ux": (f"forall s n. (({f(MEANING_STRUCTURE, 's')} and nature(n, s)) -> not exists y. "
           "(determines(n, y) and represents(s, y)))"),
    "Lg": ("exists g. (group(g) and not finite(g) and (exists p. member(p, g)) and "
           "forall p. (member(p, g) -> (proposition(p) and understands(we, p)))) and "
           "forall p. ((proposition(p) and understands(we, p)) -> exists x. (part_of(x, p) "
           "and not part_of(p, x) and understands(we, x)))"),
    "Aj": (f"(forall p. (proposition(p) -> {f(ACT_TYPE, 'p')})) and exists p r. "
           "(proposition(p) and rose(r) and about(p, r))"),
    "Ta": (f"forall x. ((act(x) or {f(ACT_TYPE, 'x')}) -> (not proposition(x) "
           "and not statement(x)))"),
    # truth and logic
    # Self-reference (Lean Truth.Lm: selfRef): every property has a sentence that
    # ascribes it to itself. The untruth instance is redundant, but Z3 needs it.
    "Lm": ("(forall q. exists k. (sentence(k) and ascribes(k, q, k))) and "
           "(exists k. (sentence(k) and ascribes(k, untruth, k))) and exists l t. "
           "(sentence(l) and statement(l) and opposite(l, t) and ascribes(t, being_true, l) and "
           "exists m. means(l, m))"),
    "Ts": TRANSPARENT,
    "Rv": ("(forall s. (sentence(s) -> exists t. (sentence(t) and ascribes(t, untruth, s)))) and "
           "forall t s. (ascribes(t, untruth, s) -> (true(t) <-> not true(s)))"),
    "El": ("forall s w. ((sentence(s) and world(w)) -> (holds_at(s, w) or exists n. "
           "(opposite(n, s) and holds_at(n, w))))"),
    "Ec": ("forall s n. (opposite(n, s) -> forall w. ((world(w) and holds_at(s, w) and "
           "holds_at(n, w)) -> forall q. (sentence(q) -> holds_at(q, w))))"),
    "Xc": "exists s n. (opposite(n, s) and true(s) and true(n))",
    "Co": "forall s. (statement(s) -> (true(s) <-> exists x. (fact(x) and corresponds(s, x))))",
    "Nf": "exists x. (fact(x) and not positive(x))",
    "Dh": f"({TRANSPARENT}) and not substantive(being_true)",
    "Eh": ("forall s. (statement(s) -> (true(s) <-> exists i. (inquiry(i) and perfect(i) "
           "and complete(i) and accept(i, s))))"),
    "Tc": ("forall s t. ((sentence(s) and sentence(t) and forall w. (world(w) -> "
           "(holds_at(s, w) <-> holds_at(t, w)))) -> forall m. (means(s, m) <-> means(t, m)))"),
    "Kb": ("forall p. (true(p) -> exists u v x. (actual(u) and accessible(u, v) and "
           "finite(x) and exists_at(x, v) and holds_at(that_knows(x, p), v)))"),
    "Uz": "exists p. true(conjunction_of(p, nobody_knows(p)))",  # p, and no finite knower knows p
    # reference and language
    "Ex": ("exists t c e. (thought(t) and owns(we, t) and content(c, t) and environment(e, we) "
           "and depends(c, e))"),
    "Ds": ("forall n x. (name_of(n, x) -> exists s d y. (associates(s, n, d) and expression(d) "
           "and describes(d, y) and forall m. (means(n, m) <-> means(d, m))))"),
    "Md": ("exists u v. (actual(u) and accessible(u, v) and "
           "not holds_at(aristotle_taught_alexander, v))"),
    "Ct": ("forall n x. (name_of(n, x) -> exists c e. (chain(c) and event(e) and part_of(e, c) "
           "and about(e, x) and determines(c, n)))"),
    "Mi": "forall n x. (name_of(n, x) -> (means(n, x) and forall m. (means(n, m) -> name_of(n, m))))",
    "Fp": ("(exists i y. (information(i) and conveys(hesperus_is_phosphorus, i, y))) and "
           "not exists i y. (information(i) and conveys(hesperus_is_hesperus, i, y))"),
    # rule following
    "Du": (f"forall x w. ({f(SPEAKER, 'x', 'w')} -> exists d. (disposition(x, d) and "
           "about(d, w) and determines(d, w)))"),
    "Is": (f"forall x w. ({f(SPEAKER, 'x', 'w')} -> exists s. (state(s) and inner(s) and "
           "internal(s, x) and (image(s) or exists y. feels(x, y)) and guides(s, x) and "
           "determines(s, w)))"),
    "Ma": (f"forall x w. ({f(SPEAKER, 'x', 'w')} -> exists c a. (community(c) and member(x, c) "
           "and agreement(a) and party(c, a) and determines(a, w)))"),
    "Mp": (f"(exists x w. {f(SPEAKER, 'x', 'w')}) and forall x w. ({f(SPEAKER, 'x', 'w')} -> "
           "exists m s. (mind(m) and part_of(m, x) and state(s) and internal(s, m) and basic(s) "
           "and determines(s, w) and not exists y. (determines(y, s) and not part_of(y, s))))"),
    "Fz": ("forall s m w. ((state(s) and mind(m) and finite(m) and internal(s, m) and word(w)) "
           "-> not determines(s, w))"),
    "Iz": ("exists x r s. (person(x) and not (exists y. relationship(x, y)) and "
           "rule(r) and obeys(x, r) and sign(s) and uses(x, s) and exists m. means(s, m))"),
    # semantic content and contextualism
    "Mn": ("forall s. (sentence(s) -> ((forall u p. ((instance(u, s) and content(p, u)) -> "
           f"(proposition(p) and complete(p)))) and ({f(SHIFTS, 's')} -> exists i. "
           f"(part_of(i, s) and {f(OBVIOUS_INDEXICAL, 'i')}))))"),
    "Lk": (f"(exists s. (sentence(s) and {f(SHIFTS, 's')} and not (exists i. (part_of(i, s) and "
           f"{f(OBVIOUS_INDEXICAL, 'i')})))) and exists g. (group(g) and finite(g) and "
           f"forall s. ((sentence(s) and {f(SHIFTS, 's')}) -> exists i. (part_of(i, s) and "
           f"member(i, g) and {f(CONTEXT_NEEDING, 'i')})))"),
    "Ry": f"forall s. (sentence(s) -> {f(SHIFTS, 's')})",
    "Kh": (f"exists s u v c d p q. (sentence(s) and not (exists i. (part_of(i, s) and "
           f"{f(OBVIOUS_INDEXICAL, 'i')})) and instance(u, s) and instance(v, s) and "
           "context(c, u) and context(d, v) and not context(c, v) and says(u, p) and says(v, q) "
           "and true(p) and not true(q))"),
    "Cx": ("exists u v c d p. (instance(u, know_word) and instance(v, know_word) and "
           "context(c, u) and context(d, v) and not context(c, v) and content(p, u) "
           "and not content(p, v))"),
    "Dr": ("forall s n. (opposite(n, s) -> forall x y. ((says(x, s) and says(y, n) and "
           "(exists k. (instance(k, know_word) and part_of(k, s))) and (exists c. (context(c, s) "
           "and not context(c, n))) and (exists d. context(d, n))) -> disagrees(x, y)))"),
    # saying and showing
    "Pj": ("forall s. ((sentence(s) and exists m. means(s, m)) -> exists x g. (situation(x) "
           "and depicts(s, x) and form(g, s) and form(g, x)))"),
    "Lf": ("forall s g x. ((sentence(s) and depicts(s, x) and form(g, s) and form(g, x)) "
           "-> not depicts(s, g))"),
    "Fh": ("exists s g y. (sentence(s) and form(g, y) and depicts(s, g) and "
           "exists m. means(s, m))"),
    "Tq": ("forall s. ((sentence(s) and part_of(s, picture_theory)) -> "
           "exists m. means(s, m))"),
    # aesthetic experience and aesthetics
    "Ae": (f"forall e o. ({f(AE, 'e', 'o')} -> (pleasant(e) and aim(e, o) and forall g. "
           "(aim(e, g) -> part_of(g, o))))"),
    "Tb": (f"exists e o. ({f(AE, 'e', 'o')} and (exists p. (pain(p) and causes(e, p))) "
           "and not pleasant(e))"),
    "Av": (f"forall e o. ({f(AE, 'e', 'o')} -> ({f(SENSIBLE, 'e')} and exists g. "
           "(form(g, o) and attends(e, g))))"),
    "Lj": f"exists e o. ({f(AE, 'e', 'o')} and not {f(SENSIBLE, 'e')})",
    "Ax": f"exists q. (property(q) and {f(DISTINCTIVE, 'q')})",
    "Nq": f"not exists q. (property(q) and (exists x. introspects(x, q)) and {f(DISTINCTIVE, 'q')})",
    "Bt": ("exists p q. (aesthetic(p) and aesthetic(q) and (exists x. judges(x, p)) and "
           "(exists y. judges(y, q)) and better(p, q))"),
    "Af": ("exists x. (fact(x) and aesthetic(x) and forall m. (mind(m) -> "
           "not depends(x, m)))"),
    "Fd": ("forall x y p. ((aesthetic(p) and believes(x, p) and denies(y, p)) -> "
           "not exists e. (error(e) and (does(x, e) or does(y, e))))"),
    # idealism and Kant
    "Oo": ("forall x. ((physical(x) and ordinary(x)) -> not exists m. (mind(m) and "
           "depends(x, m)))"),
    "Up": ("exists x. (physical(x) and persists(x) and not exists y. ((human(y) or animal(y)) "
           "and perceives(y, x)))"),
    "Yp": ("exists g. (mind(g) and not creature(g) and forall x. "
           "((physical(x) and not exists c. (creature(c) and perceives(c, x))) -> perceives(g, x)))"),
    "Kt": ("exists p q x. (exists u w. (actual(u) and accessible(u, w) and "
           "holds_at(that_knows(we, p), w)) and about(p, q) and intrinsic(q, x))"),
    "Kx": ("forall p x. ((knows(we, p) and about(p, x)) -> (appears(we, p) and "
           "exists l t. (place(l) and located(x, l) and time(t))))"),
    "Ty": "knows(we, things_in_themselves_cause_our_sensations)",
    "Td": "exists x. (intrinsic(space, x) and intrinsic(time_order, x))",
    "Ik": "form(space, intuition) and form(time_order, intuition)",
    "Wg": "exists t. (time(t) and not exists s. (time(s) and before(s, t)))",
}

SKIPPED = {
    "Ad": "analyticity has no primitive; 'true in virtue of meaning' would take a side on what the distinction is",
    "Ys": "synthetic truth has no primitive (see Ad)",
    "Bk": "'more basic' (one state built from the other) has no primitive",
    "Bl": "needs truth relative to speaker context, assessor context and stakes (a six-place relation); no faithful rendering with predicates of arity 3 or less",
    "Bh": "same as Bl: truth of a knowledge sentence relative to speaker, assessor and stakes",
    "Ns": "same as Bl: 'stakes make no difference' needs the six-place knowledge-truth relation",
    "Rx": "assessment-relative truth: true takes one argument; no relativised truth predicate",
    "Xo": "truth of a knowledge sentence relative to a speaker context: true takes one argument (see Bl)",
    "Sr": "approximate truth has no primitive; true(t) would over-say",
    "Pf": "approximate truth has no primitive (see Sr)",
    "Qs": "approximate truth about structure has no primitive (see Sr)",
    "Qb": "approximate truth has no primitive (see Sr), and no primitive for having good reason to believe",
    "Qc": "no primitive for passing a hard test or for a reason to prefer a theory",
    "Qd": "no primitive for preparing a system or for independence of physical states",
    "Lq": "linear dynamics versus collapse has no primitive",
    "Fv": "no primitive for a frame of simultaneity",
    "Ia": "no primitive for intuition or for an evidence relation with a seeming as its first argument",
    "Vv": "no primitive for intuition (see Ia)",
    "Nm": "ought takes an agent and an act; correctness of a word's application has no primitive",
    "Ih": "'conveys insight into the nature of language and logic' has no faithful rendering",
    "Un": "rationality of an attitude given evidence needs a three-place relation not in the inventory",
    "Lu": "same as Un: rationality relative to evidence",
    "Eq": "how much weight one ought to give a view has no primitive (ought takes acts)",
    "Ic": "a normative constraint on degrees of belief; ought takes acts, not credences",
    "Mh": "same as Ic",
    "Sp": "same as Ic",
}

POSTULATES = [
    ("knowledge is factive", "forall x p. (knows(x, p) -> true(p))",
     "what is known is true; every party to the debates accepts this"),
    ("knowledge entails belief", "forall x p. (knows(x, p) -> believes(x, p))",
     "the standard reading of 'knows'; knowledge-first views accept it too"),
    ("truth is holding at the actual world",
     "forall p. (true(p) <-> exists w. (actual(w) and holds_at(p, w)))",
     "primitives.py: true(p) is holds_at(p, w) for the actual world w"),
    ("there is an actual world, and actual worlds agree",
     "(exists w. actual(w)) and forall w. (actual(w) -> world(w)) and "
     "forall w v. ((actual(w) and actual(v)) -> forall p. (holds_at(p, w) <-> holds_at(p, v)))",
     "the Kripke-style modality of primitives.py"),
    ("nothing is a reason for itself", "forall x. not reason(x, x)",
     "a belief cannot support itself (Lean AEKnow.reason_irrefl)"),
    ("a true statement is about something",
     "forall p. ((statement(p) and true(p)) -> exists x. about(p, x))",
     "face-value truth needs a subject matter (Lean Math.LitTrue); formalists accept it "
     "and deny that mathematical statements are true"),
    ("justification rests only on justified beliefs",
     "forall j q x p. ((justifies(j, q) and owns(x, j) and depends(j, p) and believes(x, p)) "
     "-> exists k. (justifies(k, p) and owns(x, k)))",
     "an unjustified belief cannot pass justification on (Lean Skeptic.basis)"),
    ("human minds are finite",
     "forall m x. ((mind(m) and human(x) and part_of(m, x)) -> finite(m))",
     "Lean LangRule.speaker_finite"),
    ("a negation is false just when what it negates is true",
     "forall n s. (opposite(n, s) -> ((exists m. (opposite(m, n) and true(m))) <-> true(s)))",
     "falsity is truth of a negation (defs_being._bivalent); Lean Truth.fa_neg; holds in "
     "classical, FDE, LP and K3 semantics"),
    ("knowledge is factive at every world",
     "forall x p w. (holds_at(that_knows(x, p), w) -> holds_at(p, w))",
     "what is known is true, wherever it is known: necessitated factivity (Lean Fitch.factive)"),
    ("the conjunction of two propositions",
     "forall p q w. (holds_at(conjunction_of(p, q), w) <-> (holds_at(p, w) and holds_at(q, w)))",
     "primitives.FUNCTIONS: conjunction_of(p, q) holds just where p and q both hold"),
    ("the proposition that no finite knower knows p",
     "forall p w. (holds_at(nobody_knows(p), w) <-> "
     "not exists x. (finite(x) and exists_at(x, w) and holds_at(that_knows(x, p), w)))",
     "primitives.FUNCTIONS: nobody_knows(p) holds where no finite knower there knows p"),
    ("knowledge distributes over conjunction",
     "forall x p q w. (holds_at(that_knows(x, conjunction_of(p, q)), w) -> "
     "(holds_at(that_knows(x, p), w) and holds_at(that_knows(x, q), w)))",
     "to know 'p and q' is to know p and to know q (Lean Fitch.dist); every party to the "
     "knowability debate accepts it (Fitch, Williamson, Dummett, Tennant, Edgington); "
     "Dretske, who denies closure, keeps it"),
    ("not every sentence is true", "exists s. (sentence(s) and not true(s))",
     "non-triviality (Lean Truth.tr_bot); only trivialism denies it"),
]

CONCEPTS = {
    "knowledge": [
        ("justified true belief", "p", f"({jb('we', 'p')} and true(p))"),
        ("no false lemmas", "p",
         f"({jb('we', 'p')} and true(p) and forall q. (infers(we, p, q) -> true(q)))"),
        ("reliably produced true belief", "p",
         "(believes(we, p) and true(p) and exists q. (process(q) and reliable(q) and causes(q, p)))"),
        ("safety: the method yields truth in every nearby world", "p",
         "(believes(we, p) and true(p) and exists q. (process(q) and causes(q, p) and "
         "forall u v. ((actual(u) and world(v) and close(v, u) and exists_at(q, v)) -> holds_at(p, v))))"),
        ("sensitivity: in nearby worlds where p fails, the method does not run", "p",
         "(believes(we, p) and true(p) and exists q. (process(q) and causes(q, p) and "
         "forall u v. ((actual(u) and world(v) and close(v, u) and not holds_at(p, v)) -> "
         "not exists_at(q, v))))"),
        ("infallible justification", "p",
         "(believes(we, p) and true(p) and exists j. (justifies(j, p) and owns(we, j) and "
         "forall w. ((world(w) and exists_at(j, w)) -> holds_at(p, w))))"),
        ("knowledge first: knowing is primitive (no analysis: it uses knowing itself)", "p",
         "knows(we, p)"),
    ],
    "justification": [
        ("access internalism: support the subject can access", "p",
         "exists j. (supports(j, p) and access(we, j))"),
        ("evidentialism: possessed evidence supports it", "p",
         "exists e. (supports(e, p) and owns(we, e))"),
        ("process reliabilism: a reliable process produced it", "p",
         "exists q. (process(q) and reliable(q) and causes(q, p))"),
        ("coherentism: membership in a mutually supporting system of beliefs", "p",
         "exists s. (system(s) and part_of(p, s) and forall q. (part_of(q, s) -> (believes(we, q) "
         "and exists r. (part_of(r, s) and not r = q and supports(r, q)))))"),
        ("foundationalism: basic, or supported by a basic belief (one step of the chain only)", "p",
         "(basic(p) or exists q. (reason(q, p) and believes(we, q) and basic(q)))"),
    ],
    "truth": [
        ("correspondence to a fact", "p", "exists x. (fact(x) and corresponds(p, x))"),
        ("deflationary: to be true is just to hold; being true has no further, substantive nature",
         "p", "(exists w. (actual(w) and holds_at(p, w))) and not substantive(being_true)"),
        ("epistemic: accepted at the ideal end of inquiry", "p",
         "exists i. (inquiry(i) and perfect(i) and complete(i) and accept(i, p))"),
        ("coherence with a consistent system of beliefs", "p",
         "exists s. (system(s) and part_of(p, s) and (forall q. (part_of(q, s) -> believes(we, q))) "
         "and exists w. (world(w) and forall q. (part_of(q, s) -> holds_at(q, w))))"),
    ],
    "meaningful": [
        ("verifiability: some experience bears on it, or its meaning alone fixes it (analytic)", "s",
         "(exists e. (empirical(e) and (supports(e, s) or exists n. (opposite(n, s) and supports(e, n))))) "
         "or exists w m. (part_of(w, s) and means(w, m) and (grounds(m, s) or "
         "exists n. (opposite(n, s) and grounds(m, n))))"),
        ("truth conditions: there is a condition under which it is true (it holds at exactly "
         "the worlds where that condition holds)", "s",
         "exists c. (condition(c, s) and forall w. (world(w) -> (holds_at(s, w) <-> holds_at(c, w))))"),
        ("use: a community uses it", "s", "exists c. (community(c) and uses(c, s))"),
        ("picture: it depicts a situation by sharing its form", "s",
         "exists x g. (situation(x) and depicts(s, x) and form(g, s) and form(g, x))"),
        ("speaker intention: someone uses it intending to convey something", "s",
         "exists x p y. (uses(x, s) and intends(x, p) and conveys(s, p, y))"),
    ],
    "a priori": [
        ("justified by reflection", "p",
         "(knows(we, p) and exists r. (reflection(r) and justifies(r, p)))"),
        ("independent of experience", "p",
         "(knows(we, p) and not exists e. (empirical(e) and justifies(e, p)))"),
        ("true in virtue of meaning (analytic)", "p",
         "(knows(we, p) and exists w m. (part_of(w, p) and means(w, m) and grounds(m, p)))"),
        ("unrevisable by experience", "p", f"(knows(we, p) and not {f(REVISABLE, 'p')})"),
    ],
}
