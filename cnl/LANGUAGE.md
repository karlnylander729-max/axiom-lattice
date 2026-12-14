# Atlas English — design (v0, 2026-12-13)

A controlled English in which every atlas claim is written once. The text
compiles to first-order logic over the primitives in `engine/primitives.py`.
The claim text and its formula cannot drift apart.

## Why
- The atom layer gives one atom one meaning. Two claims that share an atom
  share a definition, so a change of quantifier scope between them is
  invisible. Acceptance test: `cnl/berkeley_test.py`. From the claims'
  own words, Berkeley's route to God is NOT valid (Z3 countermodel). With
  the hidden premise "one perceiver for all" it is proved.
- `ENCODING_REVIEW.md` lists the same failure types by hand: quantifier
  scope, false dilemmas, bundled claims, "possibly" not expressible,
  equivocation. The language should make each one a compile error or a
  visible premise.

## Principles
1. Compile claims, not atoms. Atoms become derived labels (for the site and
   for the fast propositional engine), never the source of meaning.
2. One sentence, one formula. Every sentence has exactly one parse.
3. Quantifiers are explicit words: "every", "some", "no", "one ... for all".
   No bare plurals ("objects exist") in compiled text.
4. Types: agent, act, event, proposition, world, time, object. A predicate
   applied to the wrong type is a compile error.
5. Contested words carry a sense: free[leeway], free[source], knows[...].
   A route that uses one word in two senses is rejected (equivocation).
6. "X is one of A, B, C" is a premise, shown as such, unless the
   definitions entail it (false-dilemma check).
7. Modal and attitude words compile to the Kripke layer: possibly,
   necessarily, believes, knows, ought.
8. Writing style: ASD-STE100 sentence rules (short, active, one idea).

## Grammar sketch (v0)
- Sentence := Quantified | Conditional | Negation | Simple
- Conditional := "If" Sentence "," "then" Sentence
- Quantified := ("Every" | "Some" | "No") Noun ["that" VP] VP
- Simple := NounPhrase VP, where VP comes from the predicate templates
  ("{0} perceives {1}", "{0} is a mind").
- Bound pronouns: "it", "them" refer to the nearest quantified noun; any
  other reading is a compile error, never a guess.
Base: the existing templates (`name arity word | template`) already give the
English for each primitive.

## Roadmap (each phase has an acceptance test)
1. Routes on compiled claims, for one cluster (idealism). Test: the
   Berkeley route disappears; the fixed version appears. [test written]
2. Parser v0: the 20 axioms of idealism.py and theology.py written in
   Atlas English, compiled, and checked against the hand formulas.
3. Sense markers and the equivocation check. Test: a seeded equivocation
   on "free" is rejected.
4. One-of / exhaustiveness check. Test: SEMANTICVIEWS is flagged.
5. Migrate clusters; keep atoms as derived labels; the site shows the
   compiled English.
Prior art: Attempto Controlled English (Fuchs et al.); Naproche/ForTheL
(controlled language plus prover, for mathematics). Nothing found for a
field-wide philosophy library (search 2026-12-13).

---

# Architecture v1 (2026-12-13, all-out version)

Inputs: PHENOMENA.md (all 1,219 claims read: 54 % lift fully to FOL, 11 %
partly, 35 % not at all) and FRAMEWORKS.md (toolchain survey).

## Layers
1. Surface: Grammatical Framework (GF). Narrow hand-written abstract syntax
   (150–300 functions). One function per word SENSE, generated from
   engine/primitives.py. The RGL is used only for morphology and agreement.
   The stored claim is the GF tree; English is its linearization, so
   back-translation is exact. English only (decision 2026-12-13). Model: Ranta's Informath.
   Fallback: Lark in strict LALR mode (one parse guaranteed globally). Atlas LF does not change if the parser is swapped.
2. Atlas LF (new, Python): typed, DRT-style discourse structure, explicit
   world and time arguments. Nodes for generalized quantifiers, modality,
   attitudes (de re/de dicto by syntax), counterfactuals, ground, degrees,
   definite descriptions (presuppositions become visible premises),
   generics, tense, plurals, quotation.
3. Lowering to fragments:
   F1 FOL + Kripke worlds -> Z3 (existing engine), E/Vampire as second prover.
   F2 "most", generics -> sound, incomplete axiom schemas.
   F3 attitudes and ground -> hyperintensional content terms (generalizing
      the existing that_* functions); ModelChecker (Brast-McKie) cross-check.
   F4 higher-order -> shallow modal embedding in Lean 4.

## Additions from the phenomena data (mine)
- Arguments are first-class. About 400 claims bundle reasons ("so",
  "since", colon glosses). In Atlas English a claim states one proposition;
  "so / since / because-as-reason" builds an ARGUMENT object (premises ->
  conclusion), checked by the prover. LOTTERYPARADOX, MODALCOLLAPSE and
  KNOWABILITY become small arguments, not single claims.
- Discourse across claims. "If so" (45 claims) and cross-claim pronouns
  (about 95) resolve inside an argument's discourse, never by guessing.
- Non-material conditionals carry a sense: needs[nec] (necessary
  condition), needs[ground], suffices, only-if, even-if. About 200 claims.
- LOGIC AS PREMISES. Every semantic choice is a named, removable axiom pack
  in the lattice: counterfactuals (Lewis vs Stalnaker), deontic (SDL vs
  dyadic), ground (Fine's pure logic vs alternatives), S5 vs S4, closure of
  knowledge, bivalence. The atlas can then show which conclusions depend on
  which logic. This addresses risk 2 (hidden commitments) and is new.

## Gates
G1 (spike): GF installed; the 20 axioms of idealism.py and theology.py
   written in Atlas English; round-trip test passes; berkeley_test
   reproduced from parsed text. Fail -> Lark fallback.
G2: Atlas Inference Suite v0 (about 200 items, seeded fallacies:
   scope, equivocation, false dilemma, affirming the consequent), plus
   FraCaS sections rewritten in Atlas English.
G3: the five hardest sentences (PHENOMENA.md) compile and their arguments
   check.
G4: full migration; atoms become derived labels; the site shows compiled
   English and the logic-pack switches.

## Install (2026-12-13)
GF 3.12 (official macOS arm package, unpacked without sudo) in ~/.local/gf:
bin/gf with its two libraries repointed and re-signed ad hoc. English-only
RGL (release 20260403) built into ~/.local/gf/rgl. Call GF through
cnl/gfrun.py, which sets GF_LIB_PATH; the shell profile is untouched.
Uninstall: delete ~/.local/gf.

## G1 result (2026-12-13): PASS
Files: gf/Atlas.gf, gf/AtlasEng.gf (49 syntax functions, 33 words),
atlas_english.py (tree -> FOL), g1_claims.py, g1_test.py.
Run: uv run python -m cnl.g1_test
- All 28 claims plus 3 hidden premises: one parse each, exact round trip.
- Scope follows surface order. "Every object ... is perceived by some mind"
  is forall-exists; "some mind ... perceives every object" is exists-forall.
  The Berkeley gap is now visible in the English itself.
- Berkeley from parsed text: open. Smallest countermodel has 2 elements:
  each object is perceived only by itself. With ONEPERCEIVER: proved.
  The countermodel also shows a second unstated premise: objects are not minds.
- GRATUITOUSISEVIL is true by form alone ("every gratuitous evil is an evil").
  The atom Gr -> V hid this.
- The theodicy needs CREATEDISACTUAL ("every world that God creates is the
  actual world"). With it, NOEVILIFBEST is a theorem, not an axiom.
  Without it, NOGRATUITOUS and NOSEEUM take part in no conflict.
- INSCRUTABLE and GRATUITOUS each entail EVIL by their own words. The atom
  layer treated them as independent of V.
Design choices made in G1: no pronouns (anaphora is "that N"); one relative
clause per noun; "if A, then B" with flat "and" lists; "thing" is the
universal noun; that-clauses become content terms.

## G2 result (2026-12-13): PASS
Files: lexicon.py (144 senses) -> gen_lexicon.py -> gf/AtlasLex*.gf;
gf/AtlasRes.gf, gf/AtlasCore*.gf (syntax); ais.py (193 items);
fracas_s1.py (FraCaS section 1); g2_test.py; g2_mutants.py.
Run: uv run python -m cnl.g2_test ; uv run python -m cnl.g2_mutants
- 308 distinct sentences: one parse each, exact round trip.
- AIS v0: 111/111 valid or refuted forms and 82/82 seeded fallacies match
  gold (undistributed middle, illicit conversion and major, existential
  fallacy, affirming the consequent, denying the antecedent, false dilemma,
  affirming a disjunct, quantifier shift, adjective/relative/adverb
  monotonicity errors, equivocation, closure of knowledge, substitution
  into knowledge contexts, ignorance-to-falsity).
- FraCaS section 1: 56/80 rewritten, 56/56 match FraCaS gold. 24 skipped
  with reasons (vague "many", conditional gold, duplicates after rewrite,
  superlatives, definite plurals). Problem 69 has a known FraCaS error
  (hypothesis changes the predicate); the rewrite uses the intended one.
- Every "unknown" answer has a checked finite countermodel (no timeouts).
- Mutation check: six planted semantic bugs are each caught (by 2 to 20
  items). The suite can fail.
New in the language: most (F2 schemas), not every, both, neither, at least
/ at most two/three, either-or, predicate-only adjectives, preverbal
subsective adverbs, number agreement, packs (FACTIVITY). Equivocation is
blocked by giving each sense its own surface form ("free" vs "politically
free"; "law" vs "law of nature").
Known gaps for G3: donkey anaphora (an indefinite in a restrictor is not
visible in the scope), tense, cross-sentence discourse, counterfactuals.

## G3 result (2026-12-13): PASS
Files: g3_arguments.py (the five claims as arguments), g3_test.py,
packs.py (logic packs), atlas_english.py (worlds, DRT, contents).
Run: uv run python -m cnl.g3_test   (about 10 minutes: dependence checks)
New in the language:
- Worlds. Every predicate has a world argument. "it is necessary/possible
  that", "it is obligatory/permitted/forbidden that", and counterfactuals
  "if it were the case that A, then it would be the case that B".
- DRT accessibility. An indefinite in an "every" restrictor or an "if"
  antecedent binds later anaphors with universal force (donkey sentences).
  In an argument, a top-level indefinite in a premise is a discourse
  referent for later sentences ("some lottery is large ... that lottery").
- Contents are structured propositions: one function per clause shape,
  applied to the referents taken out of it. De re belief ("of each ticket,
  that it loses") is f(x). "the statement that A" is a noun phrase.
- Arguments: "so, A" and "so, if A, then B" mark the conclusion.
- Numbers: "the successor of that number"; induction is a pack.
- Packs (each a named, removable premise set): MOST, FACTIVITY,
  DISTRIBUTION, TRANSPARENCY, TRUTH, FALSITY, GAPS, COMPREHENSION,
  CONJUNCTION, AGGREGATION, CONSISTENCY, T, S4, S5, D, SUCCESS, CENTERING,
  STALNAKER, ARITHMETIC, RUSSELLIAN.
Results (every premise set checked consistent, so no proof is vacuous):
- MODALCOLLAPSE: valid in the weakest modal logic K (no frame pack). All 7
  premises needed, incl. two Atlas English definitions of "contingent" and
  the step "a part that explains the whole explains itself".
- KNOWABILITY (Fitch): valid as two lemmas plus a step. Lemma 1 needs
  TRUTH + COMPREHENSION; lemma 2 needs FACTIVITY + DISTRIBUTION +
  TRANSPARENCY (knowing "X is true" is knowing X). TRANSPARENCY is a
  commitment the usual statement of the paradox leaves implicit.
- LOTTERYPARADOX: the premises plus AGGREGATION + CONJUNCTION +
  CONSISTENCY are inconsistent; dropping any one of the three restores
  consistency. These are the three exits from the paradox.
- SELFCOST: applies to Bob only under RUSSELLIAN names; with Fregean
  names (the default) the de re claim does not reach "Bob ...". Conditional
  excluded middle holds under STALNAKER, not under Lewis (SUCCESS only).
- BIVSHARP: needs a HIDDEN premise, "one is not enough for a heap", and
  induction (ARITHMETIC). With classical truth and falsity the bivalence
  antecedent is idle; with truth-value GAPS it does the work.
- Fregean names are the default: under structured content a Russellian
  reading made "we know Hesperus ..." imply "we know Phosphorus ...".
  AIS-193 tests the RUSSELLIAN pack; AIS-192 the default.
Known gaps for G4: tense; "every"/"some" inside "most" restrictors with
outer anaphora (most atoms are only paired when their free variables
agree); the five arguments are hand-split where the original runs several
steps into one sentence ("otherwise ..., which it cannot be").

## G4 (started 2026-12-13): migration of all 1,219 home claims
Plan: (1) infrastructure, (2) grammar wave 1, (3) pilot agent on three
clusters, (4) parallel migration, (5) grammar for the requests, (6)
integration and the site.
- Infrastructure: cnl/clusters/<cluster>.py per home cluster (format in
  MIGRATION.md); cnl/migrate.py (status; check = unique parse, round trip,
  banned words, tautologies, atom conflicts reproduced or not, new FOL
  conflicts, arguments). Each check compiles a private grammar copy, so
  parallel checks are safe. G1 clusters ported (theology, idealism, plus
  NATONLY in mind and EXTKNOW in epistemology).
- Grammar wave 1: infinitive and gerund VP forms; "ought to", "is
  permitted/forbidden to", "can"; gerund act types; Russellian "the";
  "only"; "many", "few", bare-plural generics; "is more A than";
  "because B, A"; "in virtue of the fact that B, A"; "it is A that ...";
  tense operators; "A only if B". New packs: DEGREES, TIME, ACTS,
  EXPLANATION. AIS grew to 223 items (28 new wave-1 items); all match.
- Found by the checker on the G1 clusters: "every physical object is
  mind-independent" and "no physical object is mind-independent" are
  contraries, not contradictories, so two idealism conflicts of the atom
  layer do not follow in FOL without a premise that settles the case.
