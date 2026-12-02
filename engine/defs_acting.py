"""Atom definitions for the acting group: ethics, value, practical reason,
action, law, politics and social categories.

Conventions used below:
- An act can be the subject of an action verb: kills(a, y) reads "act a
  kills y"; does(x, a) links the agent. Kinds of act are constants used
  with instance(a, kind) (eating, buying, genetic acts ...).
- Named cases are constants: footbridge_push, switch_turn, loop_turn,
  one_box, two_box, chooser, predictor, killing_driver, lucky_driver.
- "we" is a constant for the collective addressee of "we ought".
- x = y is identity; "other" and "sole" use it. "most" (a proportion)
  and "completely" still cannot be said; atoms resting on them are skipped.
- that_ought(x, a) and that_deserves(x, y) (primitives.FUNCTIONS) are
  the propositions that x ought to do a and that x deserves y: the
  content of a moral judgment, and a desert fact with grounds.
- "can"/"would" are mostly read as claims about the things of the domain,
  which include possible agents and acts (as in defs_being); where the
  modal force is the point of the claim (M, hypothetical consent), it is
  stated over worlds with the that_* propositions.
- "God" is never a constant: GOD(g) is an actual God-like being, and a
  definition about God quantifies over one (as in defs_being).
"""

from .defs_being import leeway, reasons_responsive
from .defs_knowing import GODLIKE

GOD = "(exists_at({0}, the_actual_world) and " + GODLIKE + ")"

# --- shared fragments (plain text, inlined into the sentences) -------------

VIRTUOUS = "(agent({x}) and wise({x}) and not (exists v. vice(v) and trait(v, {x})))"
OUTBETTER = ("(exists o1 o2. outcome(o1) and consequence(o1, {b}) and outcome(o2)"
             " and consequence(o2, {a}) and better(o1, o2))")
JUSTIFIED = "(exists j. justifies(j, {a}))"
PRINCIPLE_OF_JUSTICE = "(principle({p}) and about({p}, justice))"
INTRINSIC_VALUE = "(exists p. property(p) and value(p) and intrinsic(p, {y}))"
GENE_ACT = "(act({a}) and human({y}) and (exists g. gene(g) and part_of(g, {y}) and affect({a}, g)))"
CURES = "(exists d. disease(d) and cures({a}, d))"
RACIAL_CATEGORY = "(category({f}) and (exists r y. race(r, y) and about({f}, r)))"
WOMAN_POSITION = "(position({p}) and social({p}) and depends({p}, perceived_female_sex))"
MAN_POSITION = "(position({p}) and social({p}) and depends({p}, perceived_male_sex))"
SOCIAL_SOURCE = "(exists s. source(s, {r}) and social(s) and fact(s))"
JUSTICE_COMPARISON = ("(proposition({p}) and society({s}) and society({t})"
                      " and about({p}, {s}) and about({p}, {t}) and about({p}, justice))")
KNOWS_IDEAL = ("(exists i q. society(i) and perfect(i) and just(i)"
               " and knows({x}, q) and about(q, i))")
JUDGES_BETTER = "(exists j. judges({x}, j) and prefers(j, {a}, {b}))"
FT_KILLING = "(act({a}) and fetus({f}) and kills({a}, {f}) and located({a}, first_trimester))"
CAN_GO_MEATLESS = "(exists d. instance(d, meat_free_diet) and healthy(d) and able({x}, d))"
OWN_SUFFERING = "(pain({s}) and experience({s}, {y}))"
DOMINATES = ("(forall s. (state(s) and not causes({o1}, s) and not causes({o2}, s)) ->"
             " (exists r1 r2. outcome(r1) and outcome(r2) and consequence(r1, {o1})"
             " and consequence(r2, {o2}) and holds_at(r1, s) and holds_at(r2, s)"
             " and better(r1, r2)))")
RELIABLE_PREDICTOR = "(reliable(predictor) and knows(chooser, predictor_is_reliable))"


def basic_concept(k):
    """The concept k is the most basic normative concept."""
    return (f"concept({k}) and normative({k}) and basic({k}) and forall c. "
            f"(concept(c) and normative(c) and not basic(c)) -> reduces(c, {k})")


DEFS = {
    # --- normative theories of right action ---
    "Ac": ("forall x a. option(a, x) -> (right(a) <-> forall b. option(b, x) -> not "
           + OUTBETTER.format(a="a", b="b") + ")"),
    "Dn": ("forall a. act(a) -> exists r. rule(r) and moral(r) and determines(r, a)"
           " and (exists f. depends(r, f) and not (exists b. consequence(f, b)))"),
    "Vr": ("forall a. act(a) -> (right(a) <-> forall x. (" + VIRTUOUS.format(x="x")
           + " and option(a, x)) -> chooses(x, a))"),
    "Ag": ("exists t. theory(t) and moral(t) and true(t) and forall x. (agent(x) and not "
           + VIRTUOUS.format(x="x") + ") -> guides(t, x)"),
    "Ip": ("exists a x. right(a) and agent(x) and not " + VIRTUOUS.format(x="x")
           + " and option(a, x) and forall y. " + VIRTUOUS.format(x="y")
           + " -> not chooses(y, a)"),
    "Ri": ("exists c. rule(c) and moral(c) and (forall x. agent(x) -> constrains(c, x))"
           " and forall x a y. (does(x, a) and harms(a, y)) -> violates(a, c)"),
    "Mz": ("exists x a c y b. does(x, a) and violates(a, c) and constrains(c, x) and wrong(a)"
           " and does(y, b) and violates(b, c) and not does(x, b) and prevents(a, b)"),
    "Dx": ("exists a b y z. harms(a, y) and uses(a, y) and harms(b, z) and not uses(b, z)"
           " and (forall c. consequence(c, a) <-> consequence(c, b))"
           " and wrong(a) and permissible(b)"),
    "It": ("exists x y a b i. does(x, a) and does(y, b) and intends(x, i) and not intends(y, i)"
           " and (forall c. consequence(c, a) <-> consequence(c, b))"
           " and permissible(b) and not permissible(a)"),
    "Fb": "permissible(footbridge_push)",
    "Sw": "permissible(switch_turn)",
    "Lp": "permissible(loop_turn)",
    "Sf": ("forall x. (bystander(x, trolley_case) and not wills(x, turning_onto_self))"
           " -> not permissible(switch_turn)"),
    "Wd": "exists x a. person(x) and does(x, a) and wrong(a)",
    "Hz": ("exists f k x1 x2 a1 a2. property(f) and instance(x1, f) and instance(x2, f)"
           " and instance(a1, k) and instance(a2, k) and reason(x1, a1) and not reason(x2, a2)"),
    "Gn": ("forall f. (fact(f) and moral(f)) -> exists p. principle(p) and moral(p) and true(p)"
           " and consequence(f, p) and exists m. mind(m) and finite(m) and learns(m, p)"),
    "Ln": ("exists x c y. person(x) and concept(c) and moral(c) and learns(x, c)"
           " and case(y) and new(y) and applies(c, y)"),
    "Sv": ("forall x y. (forall p. (property(p) and natural(p)) -> (instance(x, p) <-> instance(y, p)))"
           " -> (forall q. (property(q) and moral(q)) -> (instance(x, q) <-> instance(y, q)))"),

    # --- ought, dilemmas, guidance (Lean: Logic.Dilemma, AuditEthics.EthOught) ---
    "Oi": "forall x a. ought(x, a) -> able(x, a)",
    "Gm": ("forall x a b. (ought(x, a) and ought(x, b)) ->"
           " exists c. part_of(a, c) and part_of(b, c) and ought(x, c)"),
    "Dl": ("exists x a b. ought(x, a) and ought(x, b) and"
           " forall c. (part_of(a, c) and part_of(b, c)) -> not able(x, c)"),
    "Gi": "forall x a. ought(x, a) -> exists r. reason(r, a) and guides(r, x)",
    "Si": ("forall x a b. (promises(x, a) and does(x, b) and prevents(b, a) and not able(x, a))"
           " -> ought(x, a)"),

    # --- action and reasons (Lean: Reasons.Deviant, Reasons.Akrasia, EthAction) ---
    "Ra": "exists x b r. does(x, b) and reason(r, b) and guides(r, b)",
    "Rc": "forall b r. (reason(r, b) and guides(r, b)) -> causes(r, b)",
    "Dv": "exists b r. reason(r, b) and causes(r, b) and not guides(r, b)",
    "Sx": "forall b r. (reason(r, b) and causes(r, b)) -> guides(r, b)",
    "Wn": "forall x a b. (free(x) and prefers(x, a, b)) -> not does(x, b)",
    "Jw": "forall x a b. " + JUDGES_BETTER.format(x="x", a="a", b="b") + " <-> prefers(x, a, b)",
    "Ak": "exists x a b. free(x) and " + JUDGES_BETTER.format(x="x", a="a", b="b") + " and does(x, b)",

    # --- practical reason (Lean: Reasons.Instrumentalism) ---
    "Hm": ("forall x r a. (reason(r, a) and applies(r, x)) ->"
           " exists d. desires(x, d) and serves(a, d) and depends(r, d)"),
    "Am": "exists x. agent(x) and not (exists d. desires(x, d) and serves(being_moral, d))",
    "Kv": "forall x. agent(x) -> exists r. reason(r, being_moral) and applies(r, x)",
    "Ku": ("forall p. (principle(p) and practical(p)) -> (constitutes(p, acting)"
           " and forall x a. does(x, a) -> applies(p, x))"),
    "Qp": ("exists p. procedure(p) and practical(p) and rational(p)"
           " and forall x. agent(x) -> able(x, p)"),

    # --- Newcomb (Lean: Reasons.Newcomb, AuditEthics.EthNewcomb) ---
    "Oj": "rational(one_box)",
    "Rj": RELIABLE_PREDICTOR,
    "Ew": ("forall x o. option(o, x) ->"
           " (rational(o) <-> maximizes(o, evidential_expected_value))"),
    "Wr": "forall x o. (option(o, x) and maximizes(o, expected_wealth)) -> rational(o)",
    "Do": ("forall x o1 o2. (option(o1, x) and option(o2, x) and "
           + DOMINATES.format(o1="o1", o2="o2") + ") -> (rational(o1) and not rational(o2))"),

    # --- metaethics, normativity ---
    "B": "forall x j. (judges(x, j) and moral(j)) -> believes(x, j)",
    "M": ("forall w. accessible(the_actual_world, w) -> forall x j. (moral(j) and"
          " holds_at(that_judges(x, j), w)) -> holds_at(that_motivates(j, x), w)"),
    "E": "exists x p. person(x) and knows(x, p) and moral(p)",
    "T": ("exists f. fact(f) and moral(f) and objective(f)"
          " and forall t. attitude(t) -> not depends(f, t)"),
    "Rf": basic_concept("concept_of_reason"),
    "Vf": basic_concept("concept_of_value"),
    "Of": basic_concept("concept_of_ought"),
    "Tf": basic_concept("concept_of_fittingness"),
    "Wk": "exists r a y. reason(r, a) and admire(a, y) and not worth(y, admiration)",

    # --- God and morality ---
    "Dc": ("exists g. " + GOD.format("g") +
           " and forall x a. (duty(x, a) <-> commands(g, x, a))"),
    "Kc": ("forall x p. (knows(x, p) and moral(p)) ->"
           " exists q g y b. knows(x, q) and " + GOD.format("g") +
           " and commands(g, y, b) and about(q, b)"),
    "Ka": ("exists x p. person(x) and believes(x, there_is_no_god)"
           " and knows(x, p) and moral(p)"),

    # --- punishment and desert ---
    "Pn": "exists a y e. punishes(a, y, e) and " + JUSTIFIED.format(a="a"),
    "Rt": ("forall a y e. (punishes(a, y, e) and " + JUSTIFIED.format(a="a")
           + ") -> deserves(y, a)"),
    "Cs": ("forall a y e. (punishes(a, y, e) and " + JUSTIFIED.format(a="a")
           + ") -> exists o. outcome(o) and consequence(o, a) and good(o) and justifies(o, a)"),
    "Pi": "exists a y e. punishes(a, y, e) and innocent(y) and " + JUSTIFIED.format(a="a"),
    "Cp": "forall x e. responsible(x, e) -> able(x, e)",
    "Cd": ("exists a. (able(killing_driver, a) and not able(lucky_driver, a))"
           " or (able(lucky_driver, a) and not able(killing_driver, a))"),
    "Cq": "exists a y e. act(a) and executes(a, y) and punishes(a, y, e) and permissible(a)",
    "De": ("exists x y. deserves(x, y) and (exists g. grounds(g, that_deserves(x, y)))"
           " and forall g. grounds(g, that_deserves(x, y)) -> (does(x, g) and knows(x, g)"
           " and not agreement(g) and not (good(g) and exists c. consequence(g, c)))"),
    "Mu": ("forall x a. (person(x) and does(x, a) and murder(a)) ->"
           " exists e. event(e) and kills(e, x) and deserves(x, e)"),
    "Dk": ("exists m. murder(m) and prevents(capital_punishment, m)"
           " and not prevents(life_imprisonment, m)"),
    "Er": ("forall s. (system(s) and instance(s, capital_punishment)) ->"
           " exists a y. part_of(a, s) and executes(a, y) and innocent(y)"),

    # --- abortion, killing ---
    "Bp": "forall a f. " + FT_KILLING.format(a="a", f="f") + " -> permissible(a)",
    "Bf": ("forall a f. (" + FT_KILLING.format(a="a", f="f") + " and exists r. causes(r, f) and"
           " (rape(r) or (sex(r) and exists c. contraception(c) and uses(r, c) and fails(c))))"
           " -> permissible(a)"),
    "Kf": "forall a f. " + FT_KILLING.format(a="a", f="f") + " -> wrong(a)",
    "Iw": ("forall a y. (act(a) and infant(y) and newborn(y) and healthy(y) and kills(a, y))"
           " -> wrong(a)"),
    "Fl": ("forall a y f. (act(a) and kills(a, y) and deprives(a, y, f)"
           " and resembles(f, our_future)) -> wrong(a)"),

    # --- animals, environment ---
    "Sa": ("forall y s. (animal(y) and not human(y) and " + OWN_SUFFERING.format(s="s", y="y")
           + ") -> matters(s)"),
    "Hs": ("forall y s. (human(y) and (forall r. reasoning(r) -> not able(y, r)) and "
           + OWN_SUFFERING.format(s="s", y="y") + ") -> matters(s)"),
    "Fm": ("forall m. (meat(m) and ordinary(m)) -> exists f y. farm(f) and source(f, m)"
           " and animal(y) and harms(f, y) and suffers(y)"),
    "Nc": "forall x. (person(x) and ordinary(x)) -> " + CAN_GO_MEATLESS.format(x="x"),
    "Wm": ("forall x a m. (person(x) and " + CAN_GO_MEATLESS.format(x="x")
           + " and does(x, a) and instance(a, eating) and about(a, m) and meat(m)) -> wrong(a)"),
    "Vg": ("forall x a e. (does(x, a) and instance(a, eating) and about(a, e)"
           " and (egg(e) or dairy(e)) and exists f. farm(f) and source(f, e)) -> wrong(a)"),
    "Df": ("forall x a m. (person(x) and does(x, a) and instance(a, buying) and about(a, m)"
           " and meat(m)) -> affect(a, animal_suffering)"),
    "Nh": "exists y. natural(y) and not human(y) and " + INTRINSIC_VALUE.format(y="y"),
    "Ho": ("exists w o. whole(w) and not organism(w) and " + INTRINSIC_VALUE.format(y="w")
           + " and organism(o) and part_of(o, w) and outweighs(w, o)"),
    "Lx": "wrong(last_human_destroying_all_life)",
    "Ez": ("exists a y w. act(a) and person(y) and sacrifices(a, y) and whole(w)"
           " and natural(w) and helps(a, w) and right(a)"),

    # --- well-being, meaning ---
    "Hd": ("forall x y. (person(x) and (benefits(y, x) or harms(y, x))) ->"
           " (experience(y, x) or exists z. experience(z, x) and consequence(z, y))"),
    "Dw": "forall x y. person(x) -> (benefits(y, x) <-> (desires(x, y) and satisfied(y)))",
    "Ol": ("exists l. list(l) and objective(l) and forall x y. person(x) -> (benefits(y, x) <->"
           " exists k f. part_of(k, l) and instance(y, k) and life(f, x) and part_of(y, f))"),
    "Rz": "forall x y. (person(x) and benefits(y, x)) -> engages(y, x)",
    "Sg": ("forall x y d. (stranger(y, x) and desires(x, d) and about(d, y) and recovers(y)"
           " and satisfied(d) and not learns(x, d)) -> benefits(d, x)"),
    "Em": "forall x. person(x) -> exists r. reason(r, not_plugging_in) and applies(r, x)",
    "Ml": "exists x l. person(x) and life(l, x) and significant(l)",
    "Mo": ("forall x l. (life(l, x) and significant(l)) ->"
           " exists y. engages(y, x) and value(y) and objective(y)"),

    # --- population, procreation, enhancement ---
    "Pv": ("forall o1 o2. (outcome(o1) and outcome(o2) and better(o2, o1)) ->"
           " exists x. harms(o1, x)"),
    "Wc": ("forall x a b y z. (does(x, a) and conception(a, y) and option(b, x)"
           " and conception(b, z) and better_off(z, y)) -> wrong(a)"),
    "Bn": ("forall x a y. (option(a, x) and conception(a, y) and forall b z."
           " (option(b, x) and conception(b, z)) -> not better_off(z, y)) -> ought(x, a)"),
    "Rp": ("exists p q. population(p) and population(q) and larger(p, q) and better(p, q)"
           " and (forall x. member(x, p) -> (exists l. life(l, x) and good(l)) and not happy(x))"
           " and forall y. member(y, q) -> happy(y)"),
    "Gt": ("forall a y. (" + GENE_ACT.format(a="a", y="y") + " and " + CURES.format(a="a")
           + ") -> permissible(a)"),
    "Ge": ("forall a y. (" + GENE_ACT.format(a="a", y="y") + " and improves(a, y) and not "
           + CURES.format(a="a") + ") -> permissible(a)"),
    "Te": ("exists p. principle(p) and moral(p) and forall a b y z. ("
           + GENE_ACT.format(a="a", y="y") + " and " + CURES.format(a="a") + " and "
           + GENE_ACT.format(a="b", y="z") + " and improves(b, z) and not " + CURES.format(a="b")
           + ") -> (applies(p, a) and not applies(p, b))"),
    "Eg": ("forall a b y z. (" + GENE_ACT.format(a="a", y="y") + " and improves(a, y) and not "
           + CURES.format(a="a") + " and act(b) and child(z) and improves(b, z)"
           " and (education(b) or training(b))) -> (permissible(a) <-> permissible(b))"),

    # --- justice, politics, economy ---
    "Dd": ("forall x i. (person(x) and income(i, x) and exists m. market(m) and source(m, i))"
           " -> deserves(x, i)"),
    "Dt": "forall x t. (person(x) and skill(t, x) and innate(t)) -> deserves(x, t)",
    "Pp": ("forall s. (society(s) and just(s)) ->"
           " exists p. pattern(p) and distribution(p) and corresponds(s, p)"),
    "Au": ("forall a. (exists j. judges(we, j) and moral(j) and content(that_ought(we, a), j))"
           " -> duty(we, a)"),
    "Li": ("forall x y z a. (person(x) and owns(x, y) and instance(y, just_holding)"
           " and does(x, a) and gives(a, y, z) and voluntary(a)) -> permissible(a)"),
    "In": ("forall x p. (pattern(p) and distribution(p) and keeps(x, p)) ->"
           " exists i y. continual(i) and does(x, i) and interferes(i, y) and person(y)"),
    "Vi": ("forall p. " + PRINCIPLE_OF_JUSTICE.format(p="p")
           + " <-> (principle(p) and exists x. party(x, veil) and chooses(x, p))"),
    "Mx": "forall x. party(x, veil) -> ought(x, following_maximin)",
    "Pk": ("forall x p c. (party(x, veil) and position(p) and number(c))"
           " -> not assigns(x, c, p)"),
    "Wf": ("forall o. outcome(o) -> ((forall o2. outcome(o2) -> not better(o2, o))"
           " <-> maximizes(o, aggregate_well_being))"),
    "Ut": "forall s. (society(s) and just(s)) -> maximizes(s, aggregate_well_being)",
    "Fq": "forall p. " + PRINCIPLE_OF_JUSTICE.format(p="p") + " -> forall x. person(x) -> able(x, p)",
    "Rg": ("forall p. " + PRINCIPLE_OF_JUSTICE.format(p="p") + " -> exists j. justifies(j, p)"
           " and forall v. (view(v) and about(v, good_life)) -> not depends(j, v)"),
    "Iq": ("forall x r. (reform(r) and about(r, justice) and chooses(x, r)) -> "
           + KNOWS_IDEAL.format(x="x")),
    "Jc": ("exists x p s t. " + JUSTICE_COMPARISON.format(p="p", s="s", t="t")
           + " and knows(x, p) and not " + KNOWS_IDEAL.format(x="x")),
    "Ca": ("forall t x c. (innate(t) and skill(t, x) and society(c) and member(x, c))"
           " -> owns(c, t)"),
    "Cm": ("exists x y t. person(x) and attached(x, y) and (family(y) or community(y) or nation(y))"
           " and trait(t, x) and about(t, y) and constitutes(t, x)"),
    "Ow": ("forall x. person(x) -> ((forall b. (body(b) and part_of(b, x)) -> owns(x, b))"
           " and (forall t. skill(t, x) -> owns(x, t))"
           " and (forall l. (labour(l) and does(x, l)) -> owns(x, l)))"),
    "Rd": ("forall s g. (society(s) and government(g, s) and just(s)) -> exists y z w."
           " taxes(g, y) and member(z, s) and benefits(g, z) and member(w, s) and better_off(w, z)"),
    "Ah": ("exists g c. government(g, c) and legitimate(g) and forall x a."
           " (citizen(x, c) and commands(g, x, a)) -> duty(x, a)"),
    "Cn": "forall x c g. (citizen(x, c) and government(g, c)) -> accept(x, g)",
    "Ay": ("exists w v s. actual(w) and accessible(w, v) and society(s) and large(s)"
           " and instance(s, socialism) and exists_at(s, v)"),
    "Sd": "forall p. (principle(p) and part_of(p, socialism)) -> good(p)",
    "Sl": "exists a. ought(we, a) and prefers(a, socialism, capitalism)",
    "Xp": ("forall w. (worker(w) and exists e. instance(e, capitalism) and member(w, e)) ->"
           " exists c v k a. takes(c, v, w) and creates(w, v) and economic(v) and value(v)"
           " and resource(k) and owns(c, k) and uses(w, k)"
           " and does(c, a) and about(a, v) and wrong(a)"),

    # --- law (Lean: AuditSocial.Law) ---
    "Lw": ("forall r. rule(r) -> (law(r) <-> (" + SOCIAL_SOURCE.format(r="r")
           + " or ((exists q x. rule(q) and social(q) and accept(x, q) and about(q, morality))"
           " and just(r))))"),
    "Pl": ("exists r. rule(r) and principle(r) and moral(r) and law(r) and just(r) and not "
           + SOCIAL_SOURCE.format(r="r")),
    "Uj": "exists r. law(r) and not just(r)",
    "Tj": ("exists x y c s p. court(c) and member(x, c) and member(y, c) and statement(s)"
           " and legal(s) and about(p, s) and believes(x, p) and not believes(y, p)"
           " and forall f. (fact(f) and social(f) and relevant(f, s)) ->"
           " (believes(x, f) <-> believes(y, f))"),
    "Lc": ("forall s. (system(s) and legal(s)) ->"
           " exists p. says(s, p) and about(p, s) and about(p, legitimacy)"),

    # --- gender (Lean: Reasons.Hierarchy, AuditSocial.Gender) ---
    "Gx": ("forall x. (woman(x) <-> (adult(x) and human(x) and female(x)))"
           " and (man(x) <-> (adult(x) and human(x) and male(x)))"),
    "Gp": ("forall x. (woman(x) <-> ascribes(x, womanhood, x))"
           " and (man(x) <-> ascribes(x, manhood, x))"),
    "Gq": ("forall x. (woman(x) <-> exists p. " + WOMAN_POSITION.format(p="p")
           + " and located(x, p)) and (man(x) <-> exists p. " + MAN_POSITION.format(p="p")
           + " and located(x, p))"),
    "Hg": ("exists p. " + WOMAN_POSITION.format(p="p")
           + " and (forall y. located(y, p) -> exists z. subordinates(z, y))"
           " and forall x. woman(x) <-> located(x, p)"),
    "Ws": "exists p. position(p) and social(p) and forall x. woman(x) <-> located(x, p)",
    "Ga": "exists a. ought(we, a) and defines(a, gender_terms) and helps(a, ending_gender_injustice)",
    "Kg": "exists a. ought(we, a) and keeps(a, present_gender_categories)",
    "Xg": ("exists a s. ought(we, a) and contributes(a, s) and society(s)"
           " and forall x g. member(x, s) -> not gender(g, x)"),
    "Ti": ("forall c y. (concept(c) and about(c, womanhood) and good(c) and human(y)"
           " and male(y) and ascribes(y, womanhood, y)) -> applies(c, y)"),

    # --- race (Lean: AuditSocial.Race) ---
    "Re": "exists r e. (exists y. race(r, y)) and nature(e, r) and biological(e)",
    "Rb": "forall r. (exists y. race(r, y)) -> (real(r) and biological(r))",
    "Ro": ("forall r. (exists y. race(r, y)) -> (group(r) and social(r) and real(r)"
           " and exists p. practice(p) and creates(p, r) and depends(p, perceived_ancestry))"),
    "Gc": ("exists m. method(m) and (exists g. gene(g) and uses(m, g)) and forall y. human(y) ->"
           " exists p c r. sorts(m, y) and population(p) and member(y, p) and continent(c)"
           " and about(p, c) and race(r, y) and corresponds(p, r)"),
    "Ep": "depends(present_racial_categories, racial_essentialism)",
    "Rq": "exists f. " + RACIAL_CATEGORY.format(f="f") + " and not depends(f, racial_essentialism)",
    "Mr": "exists a. ought(we, a) and uses(a, present_racial_categories)",
    "Kr": "exists a f. ought(we, a) and uses(a, f) and " + RACIAL_CATEGORY.format(f="f"),
    "Tk": ("forall x a. (does(x, a) and fights(a, racial_injustice)) ->"
           " exists f. " + RACIAL_CATEGORY.format(f="f") + " and uses(a, f)"),
}

SKIPPED = {
    "Ar": "no primitive for arbitrariness; 'would be' is a counterfactual under divine command theory",
    "Bd": "comparative blameworthiness: no degree or blame-noun predicate",
    "Bo": "no predicate for a claim-right; reading rights as wrongness of killing takes a side",
    "Rn": "no predicate for a claim-right (the fetus's right to use her body)",
    "Pq": "right to life: reading it as wrongness of killing takes a side in the abortion debate",
    "Pc": "comparative punishment (ought to be punished more): no degree predicate",
    "Lt": "'not resting on consequences' is about the ground of a principle; no primitive for the ground of a principle",
    "Bj": "no primitive for the basic structure of a society or for what a principle governs",
    "Ci": "'matters seen against the whole universe' is a perspective-relative notion with no primitive",
    "Dm": "'most of what we have' is a proportion; no quantity predicates",
    "Dz": "'others' and 'sole author' are now expressible (!=, =), but 'can see itself as' needs a that-clause about the child built from a formula; no function forms one",
    "Gf": "'accept as gifts' and 'seek mastery' need act-terms for attitudes toward relations",
    "Ov": "'the axiology' is anaphoric: no fixed content",
    "Sy": "counterfactual about a hypothetical life; a material conditional would make its denial assert that Sisyphus loves rolling",
    "Wi": "an identity of faculties (practical reason = practical wisdom); no primitive for a faculty",
    "Da": "'outweighs' compares the strength of two duties; no degree predicate for duties",
    "By": "'in most cases' is a proportion; no quantity predicates",
    "Mj": "'needs God' is a modal dependence; a material conditional would make its denial assert that God does not exist",
    "Vo": "'would have objective value if God did not exist' is a counterfactual about God's existence",
}

POSTULATES = [
    ("the proposition that x ought to do a",
     "forall x a. (true(that_ought(x, a)) <-> ought(x, a))",
     "primitives.FUNCTIONS: that_ought(x, a) is true just when x ought to do a"),
    ("the proposition that x deserves y",
     "forall x y. (true(that_deserves(x, y)) <-> deserves(x, y))",
     "primitives.FUNCTIONS: that_deserves(x, y) is true just when x deserves y"),
    ("the proposition that x judges y",
     "forall x y. (true(that_judges(x, y)) <-> judges(x, y))",
     "primitives.FUNCTIONS: that_judges(x, y) is true just when x judges y"),
    ("the proposition that x motivates y",
     "forall x y. (true(that_motivates(x, y)) <-> motivates(x, y))",
     "primitives.FUNCTIONS: that_motivates(x, y) is true just when x motivates y"),
    ("the proposition that x accepts y",
     "forall x y. (true(that_accept(x, y)) <-> accept(x, y))",
     "primitives.FUNCTIONS: that_accept(x, y) is true just when x accepts y"),
    ("wrong_not_permissible", "forall a. wrong(a) -> not permissible(a)",
     "'wrong' and 'permissible' are contradictories on every theory"),
    ("right_permissible", "forall a. right(a) -> permissible(a)",
     "what is morally right is morally allowed"),
    ("better_asymmetric", "forall x y. better(x, y) -> not better(y, x)",
     "'better than' is asymmetric (transitivity is disputed, asymmetry is not)"),
    ("worse is the converse of better", "forall x y. (worse(x, y) <-> better(y, x))",
     "primitives: 'x is worse than y' says that y is better than x"),
    ("lead is the converse of consequence", "forall x y. (leads(x, y) <-> consequence(y, x))",
     "primitives: 'x leads to y' says that y is a consequence of x"),
    ("belong is the converse of own", "forall x y. (belongs(x, y) <-> owns(y, x))",
     "primitives: 'x belongs to y' says that y owns x"),
    ("guilty and innocent exclude each other", "forall x. not (guilty(x) and innocent(x))",
     "primitives: 'innocent' means not guilty of a crime"),
    ("newcomb_case",
     "option(one_box, chooser) and option(two_box, chooser) and "
     + DOMINATES.format(o1="two_box", o2="one_box"),
     "stipulation of Newcomb's case: the boxes are filled before the choice, so taking "
     "both boxes pays more in each prediction state; both parties accept the payoff table"),
    ("newcomb_evidence",
     RELIABLE_PREDICTOR + " -> (maximizes(one_box, evidential_expected_value)"
     " and maximizes(one_box, expected_wealth))",
     "arithmetic of Newcomb's case: with a reliable predictor, one-boxing has the higher "
     "evidential expected value and one-boxers are predictably richer; both parties accept it"),
]

CONCEPTS = {
    "moral responsibility": [
        ("leeway: could have done otherwise", "x", leeway("x")),
        ("source: acts issue from a free will", "x",
         "free(x) and exists a. does(x, a) and wills(x, a)"),
        ("reasons-responsiveness: the acting mechanism would refrain given a sufficient reason",
         "x", reasons_responsive("x")),
        ("control over outcomes: for each outcome of its acts, one available act guarantees it"
         " and another rules it out", "x",
         "exists a. does(x, a) and forall a e. (does(x, a) and outcome(e) and causes(a, e)) -> exists b c. (available(b, x)"
         " and available(c, x) and forall w. (world(w) -> ((holds_at(b, w) -> holds_at(e, w))"
         " and (holds_at(c, w) -> not holds_at(e, w)))))"),
    ],
    "harm": [
        ("harm as causing pain", "a",
         "exists y s. pain(s) and experience(s, y) and causes(a, s)"),
        ("harm as thwarting a desire", "a",
         "exists y d. desires(y, d) and prevents(a, d)"),
        ("harm as injury", "a",
         "exists y i. injury(i) and causes(a, i) and victim(y, i)"),
        ("harm as making someone worse off: depriving someone of a good", "a",
         "exists y g. good(g) and deprives(a, y, g)"),
    ],
    "justice of a society": [
        ("equality", "s",
         "society(s) and forall y z. (member(y, s) and member(z, s)) -> not better_off(y, z)"),
        ("utility", "s", "society(s) and maximizes(s, aggregate_well_being)"),
        ("entitlement: each holding came by gift, exchange or one's own labour"
         " (the last step of its history only)", "s",
         "society(s) and forall y h. (member(y, s) and owns(y, h)) -> ((exists z. gives(z, h, y))"
         " or (exists g. exchanges(y, g, h))"
         " or (exists l. labour(l) and does(y, l) and derives(h, l)))"),
        ("contract behind a veil of ignorance", "s",
         "society(s) and exists p x. party(x, veil) and chooses(x, p) and corresponds(s, p)"),
        ("desert: each gets what each deserves", "s",
         "society(s) and forall y h. (member(y, s) and owns(y, h)) -> deserves(y, h)"),
    ],
    "desert of income": [
        ("desert by market contribution", "x",
         "forall i. income(i, x) -> exists m. market(m) and source(m, i)"),
        ("desert by effort, not luck: income comes from one's own labour, not innate talent", "x",
         "forall i. income(i, x) -> (exists l. labour(l) and does(x, l) and source(l, i))"
         " and not (exists t. skill(t, x) and innate(t) and source(t, i))"),
    ],
    "consent to an act": [
        ("actual acceptance by all affected", "a",
         "forall y. (person(y) and affect(a, y)) -> accept(y, a)"),
        ("hypothetical: all affected would accept it if asked under fair conditions", "a",
         "forall y. (person(y) and affect(a, y)) -> exists s. situation(s) and fair(s) and"
         " about(s, a) and forall w. (world(w) and close(w, the_actual_world) and holds_at(s, w))"
         " -> holds_at(that_accept(y, a), w)"),
        ("tacit: no affected citizen objects", "a",
         "forall y. (person(y) and affect(a, y)) -> not rejects(y, a)"),
    ],
    "well-being (what benefits a person)": [
        ("hedonism: pleasant experience", "y",
         "exists x. experience(y, x) and pleasant(y)"),
        ("desire satisfaction", "y",
         "exists x. desires(x, y) and satisfied(y)"),
        ("objective list", "y",
         "exists l k. list(l) and objective(l) and part_of(k, l) and instance(y, k)"),
        ("resonance: engages what one cares about", "y",
         "exists x. engages(y, x) and exists z. cares(x, z) and about(y, z)"),
    ],
    "person (bearer of a right to life)": [
        ("self-conscious reasoner: conscious, has thoughts about itself, able to reason", "x",
         "conscious(x) and (exists t. thought(t) and instance(x, t) and about(t, x))"
         " and exists r. reasoning(r) and able(x, r)"),
        ("living human being", "x", "human(x) and alive(x)"),
        ("being with a future like ours", "x",
         "exists f. resembles(f, our_future) and owns(x, f)"),
    ],
    "woman": [
        ("biological: adult human female", "x", "adult(x) and human(x) and female(x)"),
        ("psychological: identifies with the social position based on perceived female sex", "x",
         "exists p. " + WOMAN_POSITION.format(p="p") + " and ascribes(x, p, x)"),
        ("social: holds a position based on perceived female sex", "x",
         "exists p. " + WOMAN_POSITION.format(p="p") + " and located(x, p)"),
        ("hierarchy: subordinated for perceived female sex", "x",
         "exists p q z. " + WOMAN_POSITION.format(p="p") + " and located(x, p) and "
         + MAN_POSITION.format(p="q") + " and located(z, q) and subordinates(z, x)"),
    ],
    "man": [
        ("biological: adult human male", "x", "adult(x) and human(x) and male(x)"),
        ("psychological: identifies with the social position based on perceived male sex", "x",
         "exists p. " + MAN_POSITION.format(p="p") + " and ascribes(x, p, x)"),
        ("social: holds a position based on perceived male sex", "x",
         "exists p. " + MAN_POSITION.format(p="p") + " and located(x, p)"),
        ("hierarchy: privileged for perceived male sex", "x",
         "exists p q. " + MAN_POSITION.format(p="p") + " and located(x, p) and "
         + WOMAN_POSITION.format(p="q") + " and forall z. located(z, q) ->"
         " exists y. located(y, p) and subordinates(y, z)"),
    ],
    "virtuous agent": [
        ("wisdom without vice", "x", VIRTUOUS.format(x="x")),
        ("reliable disposition to act rightly", "x",
         "agent(x) and forall a. option(a, x) -> (chooses(x, a) <-> right(a))"),
    ],
}
