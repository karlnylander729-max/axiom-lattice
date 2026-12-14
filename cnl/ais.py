"""Atlas Inference Suite v0 (G2): valid forms and seeded fallacies.

Each item: (id, family, premises, hypothesis, gold, packs).
gold: "yes" (follows), "no" (its negation follows), "unknown" (neither).
A fallacy item is an invalid form, so its gold is "unknown". Gold labels
come from the logic of the form, not from the compiler.
"""


def a(noun):
    return ("an " if noun[0] in "aeiou" else "a ") + noun


# --- syllogistic forms: (A, B, C) with every A a B and every B a C ----------
TRIPLES = [("empiricist", "philosopher", "thinker"), ("miracle", "event", "occurrence"),
           ("virtue", "disposition", "trait"), ("zombie", "creature", "being"),
           ("proposition", "truth-bearer", "abstract object"),
           ("theist", "believer", "person")]

SYLLOGISMS = [  # family, premises, hypothesis, gold
    ("barbara", ["every {A} is {b}", "every {B} is {c}"], "every {A} is {c}", "yes"),
    ("celarent", ["no {B} is {c}", "every {A} is {b}"], "no {A} is {c}", "yes"),
    ("darii", ["every {B} is {c}", "some {A} is {b}"], "some {A} is {c}", "yes"),
    ("ferio", ["no {B} is {c}", "some {A} is {b}"], "not every {A} is {c}", "yes"),
    ("no-conversion", ["no {A} is {b}"], "no {B} is {a}", "yes"),
    ("contradictory", ["every {A} is {b}"], "some {A} is not {b}", "no"),
    ("existential-import", ["every {A} is {b}", "some {A} exists"], "some {A} is {b}", "yes"),
    ("FALLACY undistributed middle", ["every {A} is {c}", "every {B} is {c}"],
     "every {A} is {b}", "unknown"),
    ("FALLACY illicit conversion", ["every {A} is {b}"], "every {B} is {a}", "unknown"),
    ("FALLACY existential", ["every {A} is {b}"], "some {A} is {b}", "unknown"),
    ("FALLACY illicit major", ["every {A} is {b}", "no {C} is {a}"], "no {C} is {b}", "unknown"),
    ("FALLACY exclusive premises", ["no {A} is {b}", "no {B} is {c}"], "no {A} is {c}", "unknown"),
    ("FALLACY no-to-not-every", ["no {A} is {b}"], "not every {A} is {b}", "unknown"),
    ("FALLACY not-every-to-no", ["not every {A} is {b}"], "no {A} is {b}", "unknown"),
]

# --- propositional forms: (P, not-P) pairs -----------------------------------
PROPS = [
    [("God exists", "God does not exist"), ("determinism is true", "determinism is false"),
     ("some miracle exists", "no miracle exists")],
    [("every mind is physical", "not every mind is physical"),
     ("some zombie exists", "no zombie exists"), ("dualism is true", "dualism is false")],
    [("some free creature exists", "no free creature exists"),
     ("libertarianism is true", "libertarianism is false"),
     ("every action is caused by some event", "not every action is caused by some event")],
    [("we know that we have hands", "we do not know that we have hands"),
     ("skepticism is true", "skepticism is false"),
     ("some physical object exists", "no physical object exists")],
]

PROPOSITIONAL = [
    ("modus ponens", ["if {P}, then {Q}", "{P}"], "{Q}", "yes"),
    ("modus tollens", ["if {P}, then {Q}", "{nQ}"], "{nP}", "yes"),
    ("hypothetical syllogism", ["if {P}, then {Q}", "if {Q}, then {R}"], "if {P}, then {R}", "yes"),
    ("disjunctive syllogism", ["either {P} or {Q}", "{nP}"], "{Q}", "yes"),
    ("constructive dilemma", ["either {P} or {Q}", "if {P}, then {R}", "if {Q}, then {R}"],
     "{R}", "yes"),
    ("conjunction elimination", ["{P} and {Q}"], "{Q}", "yes"),
    ("modus ponens, negated", ["{P}", "if {P}, then {nQ}"], "{Q}", "no"),
    ("FALLACY affirming the consequent", ["if {P}, then {Q}", "{Q}"], "{P}", "unknown"),
    ("FALLACY denying the antecedent", ["if {P}, then {Q}", "{nP}"], "{nQ}", "unknown"),
    ("FALLACY false dilemma", ["if {P}, then {R}", "if {Q}, then {R}"], "{R}", "unknown"),
    ("FALLACY affirming a disjunct", ["either {P} or {Q}", "{P}"], "{nQ}", "unknown"),
]

# --- scope: (A, verb s-form, verb base, verb participle, B) ------------------
VERBS = [("philosopher", "admires", "admire", "admired", "theory"),
         ("mind", "perceives", "perceive", "perceived", "physical object"),
         ("creature", "fears", "fear", "feared", "being"),
         ("argument", "refutes", "refute", "refuted", "theory")]

SCOPE = [
    ("FALLACY quantifier shift", ["every {A} {V} some {B}"],
     "some {B} is {PP} by every {A}", "unknown"),
    ("quantifier shift, valid direction", ["some {B} is {PP} by every {A}"],
     "every {A} {V} some {B}", "yes"),
    ("passive, same scope", ["some {A} {V} some {B}"], "some {B} is {PP} by some {A}", "yes"),
    ("negation scope", ["no {A} {V} some {B}"], "every {A} does not {VB} some {B}", "yes"),
    ("FALLACY scope of passive agent", ["every {B} is {PP} by some {A}"],
     "some {A} {V} every {B}", "unknown"),
]

# --- modification ------------------------------------------------------------
MODIFICATION = [
    ("adjective drop", ["some free creature exists"], "some creature exists", "yes"),
    ("FALLACY adjective added", ["some creature exists"], "some free creature exists", "unknown"),
    ("relative clause added under every", ["every philosopher is wise"],
     "every philosopher that admires some theory is wise", "yes"),
    ("FALLACY relative clause dropped under every",
     ["every philosopher that admires some theory is wise"], "every philosopher is wise", "unknown"),
    ("relative clause dropped under some", ["some philosopher that admires some theory exists"],
     "some philosopher exists", "yes"),
    ("adverb drop", ["some agent freely acts"], "some agent acts", "yes"),
    ("FALLACY adverb added", ["some agent acts"], "some agent freely acts", "unknown"),
    ("adverb added under no", ["no agent acts"], "no agent freely acts", "yes"),
    ("FALLACY adverb dropped under no", ["no agent sincerely deliberates"],
     "no agent deliberates", "unknown"),
    ("adjective drop under no reversed", ["no creature is responsible"],
     "no free creature is responsible", "yes"),
    ("FALLACY adjective dropped under no", ["no rational agent is wise"], "no agent is wise",
     "unknown"),
]

# --- "most" (F2 schemas) -------------------------------------------------------
MOST = [
    ("most implies some", ["most {AS} are {BS}"], "some {A} is {b}", "yes"),
    ("most is right-upward", ["most {AS} are {BS}", "every {B} is {c}"], "most {AS} are {CS}", "yes"),
    ("majorities overlap", ["most {AS} are {BS}", "most {AS} are {CS}"],
     "some {A} that is {b} is {c}", "yes"),
    ("FALLACY most to every", ["most {AS} are {BS}"], "every {A} is {b}", "unknown"),
    ("FALLACY most is not left-monotone", ["most {AS} are {BS}", "every {C} is {a}"],
     "most {CS} are {BS}", "unknown"),
    ("every with existence gives most", ["every {A} is {b}", "some {A} exists"],
     "most {AS} are {BS}", "yes"),
    ("most excludes most-not", ["most {AS} are {BS}"], "most {AS} are not {BS}", "no"),
]
PLURAL = {"empiricist": "empiricists", "philosopher": "philosophers", "thinker": "thinkers",
          "miracle": "miracles", "event": "events", "occurrence": "occurrences",
          "virtue": "virtues", "disposition": "dispositions", "trait": "traits"}

# --- equivocation, knowledge, identity (written out) ---------------------------
SPECIAL = [
    ("FALLACY equivocation on free", ["every free creature is a moral agent",
     "every citizen is politically free", "every citizen is a creature"],
     "every citizen is a moral agent", "unknown", ()),
    ("one sense of free", ["every free creature is a moral agent", "every citizen is free",
     "every citizen is a creature"], "every citizen is a moral agent", "yes", ()),
    ("FALLACY equivocation on law", ["every law has some lawgiver",
     "gravitation is a law of nature"], "gravitation has some lawgiver", "unknown", ()),
    ("one sense of law", ["every law has some lawgiver", "gravitation is a law"],
     "gravitation has some lawgiver", "yes", ()),
    ("knowledge without factivity", ["we know that God exists"], "God exists", "unknown", ()),
    ("knowledge with factivity", ["we know that God exists"], "God exists", "yes",
     ("FACTIVITY",)),
    ("knowledge with factivity, modus tollens", ["we know that some physical object exists"],
     "no physical object exists", "no", ("FACTIVITY",)),
    ("FALLACY closure of knowledge", ["we know that God exists",
     "if God exists, then dualism is true"], "we know that dualism is true", "unknown",
     ("FACTIVITY",)),
    ("FALLACY ignorance to falsity", ["we do not know that God exists"],
     "God does not exist", "unknown", ("FACTIVITY",)),
    ("Leibniz's law", ["Hesperus is Phosphorus", "Hesperus is visible in the evening"],
     "Phosphorus is visible in the evening", "yes", ()),
    ("identity is symmetric", ["Hesperus is Phosphorus"], "Phosphorus is Hesperus", "yes", ()),
    ("FALLACY substitution into knowledge", ["Hesperus is Phosphorus",
     "we know that Hesperus is visible in the evening"],
     "we know that Phosphorus is visible in the evening", "unknown", ("FACTIVITY",)),
    ("substitution into knowledge, Russellian names", ["Hesperus is Phosphorus",
     "we know that Hesperus is visible in the evening"],
     "we know that Phosphorus is visible in the evening", "yes", ("RUSSELLIAN",)),
    # --- G4 wave 1 ---
    ("ought implies permitted (seriality)", ["every person ought to help some person"],
     "every person is permitted to help some person", "yes", ("D",)),
    ("FALLACY ought without seriality", ["every person ought to help some person"],
     "every person is permitted to help some person", "unknown", ()),
    ("FALLACY ought to is", ["every person ought to help some person"],
     "every person helps some person", "unknown", ()),
    ("wrong act type is forbidden", ["punishing some innocent person is wrong",
     "Bob is a person"], "Bob is forbidden to punish some innocent person", "yes", ("ACTS",)),
    ("FALLACY wrong without the bridge", ["punishing some innocent person is wrong"],
     "Bob is forbidden to punish some innocent person", "unknown", ()),
    ("can is possibility", ["Bob lies"], "Bob can lie", "yes", ("T",)),
    ("FALLACY can to does", ["Bob can lie"], "Bob lies", "unknown", ("T",)),
    ("Russell: the king exists", ["the king is wise"], "some king is wise", "yes", ()),
    ("Russell: uniqueness", ["the king is wise", "Bob is a king"], "Bob is wise", "yes", ()),
    ("FALLACY Russell: no king", ["no king is wise"], "the king is not wise", "unknown", ()),
    ("only reverses", ["only philosophers are wise", "Bob is wise"], "Bob is a philosopher",
     "yes", ()),
    ("FALLACY only to every", ["only philosophers are wise"], "every philosopher is wise",
     "unknown", ()),
    ("many implies some", ["many philosophers are wise"], "some philosopher is wise", "yes", ()),
    ("FALLACY few implies some", ["few philosophers are wise"], "some philosopher is wise",
     "unknown", ()),
    ("few is right-downward", ["few philosophers are wise", "every rational philosopher "
     "is wise"], "few philosophers are rational", "yes", ()),
    ("FALLACY few is not right-upward", ["few philosophers are wise", "every wise philosopher "
     "is rational"], "few philosophers are rational", "unknown", ()),
    ("generic does not give every", ["birds fly"], "every bird flies", "unknown", ()),
    ("FALLACY generic gives some", ["birds fly"], "some bird flies", "unknown", ()),
    ("generics clash", ["birds fly", "birds do not fly"], "God exists", "yes", ()),
    ("comparative is transitive", ["Bob is more rational than Hesperus",
     "Hesperus is more rational than Phosphorus"], "Bob is more rational than Phosphorus",
     "yes", ("DEGREES",)),
    ("comparative is irreflexive", [], "Bob is more rational than Bob", "no", ("DEGREES",)),
    ("FALLACY comparative is symmetric", ["Bob is more rational than Hesperus"],
     "Hesperus is more rational than Bob", "unknown", ()),
    ("because is factive", ["because some crime exists, the king is unjust"],
     "some crime exists", "yes", ()),
    ("FALLACY because from both", ["some crime exists", "the king is unjust"],
     "because some crime exists, the king is unjust", "unknown", ()),
    ("nothing explains itself", [], "because God exists, God exists", "no", ("EXPLANATION",)),
    ("past is transitive", ["it was the case that it was the case that Bob lies"],
     "it was the case that Bob lies", "yes", ("TIME",)),
    ("FALLACY past to present", ["it was the case that Bob lies"], "Bob lies", "unknown",
     ("TIME",)),
    ("only if is a conditional", ["Bob lies only if Bob suffers", "Bob lies"], "Bob suffers",
     "yes", ()),
    ("FALLACY only if converse", ["Bob lies only if Bob suffers", "Bob suffers"], "Bob lies",
     "unknown", ()),
    ("distinctness from a difference", ["Hesperus is visible in the evening",
     "Phosphorus is not visible in the evening"], "Phosphorus is Hesperus", "no", ()),
]

# --- G4 wave 2: new constructs and fixed defects ------------------------------
W2 = [
    # negated "be" verbs: "is not part of", never "does not be part of"
    ("negated be-verb", ["every number is part of the big fact", "some number exists"],
     "some number is not part of the big fact", "no", ()),
    # "ought not to", and D without and with norm-relative ought (dilemmas)
    ("ought not, D", ["Bob ought not to lie"], "Bob ought to lie", "no", ("D",)),
    ("dilemma: ought and ought not, normal deontic logic", ["Bob ought to lie",
     "Bob ought not to lie"], "God exists", "yes", ("D",)),
    ("dilemma: consistent under DILEMMAS", ["Bob ought to lie", "Bob ought not to lie"],
     "God exists", "unknown", ("DILEMMAS", "D")),
    ("dilemma: AGGLOMERATION restores the conflict", ["Bob ought to lie",
     "Bob ought not to lie"], "God exists", "yes", ("DILEMMAS", "D", "AGGLOMERATION")),
    ("dilemma: ought and forbidden, consistent under DILEMMAS", ["Bob ought to lie",
     "Bob is forbidden to lie"], "God exists", "unknown", ("DILEMMAS", "D")),
    ("DILEMMAS: ought agglomerates only with AGGLOMERATION", ["Bob ought to lie",
     "Bob ought to vote"], "it is obligatory that both Bob lies and Bob votes", "yes",
     ("DILEMMAS", "D", "AGGLOMERATION")),
    ("FALLACY DILEMMAS: agglomeration", ["Bob ought to lie", "Bob ought to vote"],
     "it is obligatory that both Bob lies and Bob votes", "unknown", ("DILEMMAS", "D")),
    # one generic atom for one generic sentence, in two claims
    ("generic shared across claims", ["if philosophers admire some theory, then God exists",
     "philosophers admire some theory"], "God exists", "yes", ()),
    # donkey anaphora under "no" and "not every"
    ("donkey under no", ["no citizen that admires some philosopher fears that philosopher",
     "Bob is a citizen", "Bob admires Pavarotti", "Pavarotti is a philosopher"],
     "Bob fears Pavarotti", "no", ()),
    ("donkey under not every", ["not every citizen that admires some philosopher fears "
     "that philosopher"], "some citizen admires some philosopher", "yes", ()),
    # relative modality: "given that B, A"
    ("given: absolute can and cannot clash", ["Bob can win the draw",
     "Bob cannot win the draw"], "God exists", "yes", ()),
    ("given: relative cannot is consistent with can", ["Bob can win the draw",
     "given that Bob loses the draw, Bob cannot win the draw"], "God exists", "unknown", ()),
    ("given: relative can gives can", ["given that Bob loses the draw, Bob can win the draw"],
     "Bob can win the draw", "yes", ()),
    ("given: the given fact holds", ["given that Bob loses the draw, Bob can win the draw"],
     "Bob loses the draw", "yes", ()),
    ("FALLACY given: can gives relative can", ["Bob can win the draw", "Bob loses the draw"],
     "given that Bob loses the draw, Bob can win the draw", "unknown", ()),
    # nomic necessity
    ("nomic: T", ["it is physically necessary that every regularity is a law"],
     "every regularity is a law", "yes", ("NOMIC",)),
    ("nomic from metaphysical", ["it is necessary that every regularity is a law"],
     "it is physically necessary that every regularity is a law", "yes", ("NOMIC",)),
    ("FALLACY metaphysical from nomic", ["it is physically necessary that every regularity "
     "is a law"], "it is necessary that every regularity is a law", "unknown", ("NOMIC",)),
    # relational nouns
    ("relational noun", ["every critic of Bob is wise", "Pavarotti is a critic of Bob"],
     "Pavarotti is wise", "yes", ()),
    ("relational noun, donkey", ["every critic of some philosopher admires that philosopher",
     "Bob is a critic of Pavarotti", "Pavarotti is a philosopher"], "Bob admires Pavarotti",
     "yes", ()),
    ("FALLACY relational noun, converse", ["Pavarotti is a critic of Bob"],
     "Bob is a critic of Pavarotti", "unknown", ()),
    # verb phrase coordination
    ("both VP", ["Bob both lies and suffers"], "Bob suffers", "yes", ()),
    ("either VP", ["Bob either lies or suffers", "Bob does not lie"], "Bob suffers", "yes", ()),
    ("FALLACY either VP under every", ["every citizen either lies or votes"],
     "either every citizen lies or every citizen votes", "unknown", ()),
    # clause negation, cannot, three-way either, biconditional
    ("not the case", ["it is not the case that every citizen votes"],
     "some citizen does not vote", "yes", ()),
    ("cannot with T", ["Bob cannot win the draw"], "Bob does not win the draw", "yes", ("T",)),
    ("FALLACY cannot without T", ["Bob cannot win the draw"], "Bob does not win the draw",
     "unknown", ()),
    ("three-way either", ["either Bob lies or Bob votes or Bob suffers", "Bob does not lie",
     "Bob does not vote"], "Bob suffers", "yes", ()),
    ("if and only if", ["Bob votes if and only if Bob lies", "Bob does not lie"],
     "Bob does not vote", "yes", ()),
    ("FALLACY if and only if is not if", ["Bob votes if and only if Bob lies"],
     "Bob votes", "unknown", ()),
    # identity, other than, exactly
    ("identity", ["Hesperus is identical to Phosphorus", "Hesperus is visible in the evening"],
     "Phosphorus is visible in the evening", "yes", ()),
    ("other than", ["every philosopher other than Bob is wise", "Pavarotti is a philosopher",
     "Pavarotti is not identical to Bob"], "Pavarotti is wise", "yes", ()),
    ("FALLACY other than", ["every philosopher other than Bob is wise",
     "Bob is a philosopher"], "Bob is wise", "unknown", ()),
    ("exactly one", ["exactly one philosopher lies", "Bob is a philosopher", "Bob lies",
     "Pavarotti is a philosopher", "Pavarotti is not identical to Bob"],
     "Pavarotti does not lie", "yes", ()),
    # purpose
    ("purpose: the act happens", ["Bob lies in order to help Pavarotti"], "Bob lies", "yes",
     ()),
    ("FALLACY purpose: the aim succeeds", ["Bob lies in order to help Pavarotti"],
     "Bob helps Pavarotti", "unknown", ()),
]


def _syllogisms():
    for fam, ps, h, gold in SYLLOGISMS:
        for i, (A, B, C) in enumerate(TRIPLES):
            v = dict(A=A, B=B, C=C, a=a(A), b=a(B), c=a(C))
            yield fam, [p.format(**v) for p in ps], h.format(**v), gold, ()


def _propositional():
    for fam, ps, h, gold in PROPOSITIONAL:
        for (P, nP), (Q, nQ), (R, nR) in PROPS:
            v = dict(P=P, nP=nP, Q=Q, nQ=nQ, R=R, nR=nR)
            yield fam, [p.format(**v) for p in ps], h.format(**v), gold, ()


def _scope():
    for fam, ps, h, gold in SCOPE:
        for A, V, VB, PP, B in VERBS:
            v = dict(A=A, V=V, VB=VB, PP=PP, B=B)
            yield fam, [p.format(**v) for p in ps], h.format(**v), gold, ()


def _most():
    for fam, ps, h, gold in MOST:
        for A, B, C in TRIPLES[:3]:
            v = dict(A=A, B=B, C=C, a=a(A), b=a(B), c=a(C),
                     AS=PLURAL[A], BS=PLURAL[B], CS=PLURAL[C])
            yield fam, [p.format(**v) for p in ps], h.format(**v), gold, ()


def items():
    """All items as dicts with sequential ids."""
    rows = list(_syllogisms()) + list(_propositional()) + list(_scope())
    rows += [(f, p, h, g, ()) for f, p, h, g in MODIFICATION] + list(_most()) + SPECIAL + W2
    return [dict(id=f"AIS-{i:03d}", family=f, premises=p, hypothesis=h, gold=g, packs=k)
            for i, (f, p, h, g, k) in enumerate(rows, 1)]
