# Grammar requests from the G4 migration (tally, by batch)

| Batch | Feature | Claims |
|---|---|---|
| pilot | disjunction inside VP/NP ("comes from rape or failed contraception") | 4 |
| pilot | trailing complement after the object ("prefer X to other theories") | 2 |
| pilot | plural "some Ns"; tense "could have done", "cannot now" | 2 |
| pilot | adverb keeping the object ("irreducibly causes X") | 1 |
| 3 | donkey anaphora under "no", "not every", "it is false that" | 1 |
| 3 | quotation and self-reference (TSCHEMA, LIARMEANS, REVENGE) | 3 |
| 3 | higher-order "causation is X" | 4 |
| 3 | plural quantification; ceteris paribus; cross-world comparison | 3 |
| 4 | time comparison ("before", "at different times") | 4 |
| 4 | relational nouns / possessives ("the Gödel sentence of X", "God's commands") | 3 |
| 4 | disjunction of adjectives; superlatives ("good or bad", "the most") | 3 |
| 4 | "if A, then either B or C" inside "it is necessary that" | 2 |
| 4 | "cannot" = not possible ("can not" reads possibly-not) | 1 |
| 5 | quotation / mention of names and descriptions | 3 |
| 5 | VP coordination; relative clause after "is a N" | 4 |
| 5 | biconditional; either/or under "both" | 2 |
| 1 | pronouns / possessives ("us", "its", "our existence", "the death of") | 6 |
| 1 | free relatives ("what happens", "what we control") | 6 |
| 1 | negated copular two-place ("is not bad for", "is not more A than") | 3 |
| 1 | temporal "when" clauses; VP coordination | 4 |
| 2 | "that N" in a relative clause of "every N" binds its own NP (same-noun clash) | 3 |
| 2 | clause negation ("it is not the case that") | 3 |
| 2 | negated copular two-place verbs ("is not done for") | 1+ |
| 2 | adverb inside a relative clause ("that that agent freely performs") | 4 |
| 2 | tense / frequency adverbs ("always", "sometimes") | 5 |
| 2 | attitude verb + "if A, then B" | 2 |
| 8 | **SEMANTICS: deontic "ought" is normal, so agglomeration is a theorem; Williams' dilemmas cannot be stated. Fix: ideal worlds indexed by norm; AGGLOMERATION as a pack** | 1 (+2 conflicts) |
| 8 | clause/modal negation ("cannot", "it is not the case that", "is not" + name); "does not be good for" | 5 |
| 8 | "other"; two anaphors of one noun; "either...or" over 3+ options | 4 |
| 8 | quantifying over occasions ("sometimes") | 2 |
| 6 | dependence / supervenience ("depends on", "whether X depends only on Y", "differs with") | 8 |
| 6 | quotation of sentences ("the bank sentence" used as a name) | 6 |
| 6 | quantifying over propositions; collective plural ("they can all be true together") | 5 |
| 6 | equative ("as justified as"); negated comparative; "mainly" (partial ground) | 3 |
| 7 | numeric credences / probability ("a credence of one half in heads") | 4 |
| 7 | indirect questions + dependence ("which/what/whether ... depends on") | 4 |
| 7 | negated copular two-place ("does not be a reason in" is generated); "exactly one"; "if and only if" | 2+2 |
| 7 | **BUG: PN "the large man" vs The+CN "large man" gives two parses; lexicon check should reject PNs that collide with The+CN** | 1 |
| 7 | multi-word PN at sentence start needs a raw entry ("Sleeping Beauty") | 1 |
| 0 | identity / distinctness between variables ("identical to", "two distinct causes") | 3 |
| 0 | **BUG: NegV2 on v2be verbs linearizes "does not be"** (also batches 7, 8, 1, 2); donkey anaphora in "not every" restrictor | 2 |
| 0 | time quantification ("at each time", "before we do them", "past truths") | 4 |
| 0 | "exactly one", "at most one" as words | 1 |
| 0 | **INTEGRATION: lexicon clashes undergo_V2 (persistence vs environment/animals), be_good_for_V2** | — |
| 9 | possessives / relational nouns ("their own body", "its genes", "one's buying") | 8 |
| 9 | purpose and control clauses ("need the government to tax", "to give the child X") | 5 |
| 9 | two-place ability ("can/cannot" + object); negated "be able to" defect | 4 |
| 9 | **BUG (compiler): two identical bare-plural generics in different claims get separate GQ atoms that are never linked; key gen atoms by content** | 1 |
| 10 | clause complements: embedded wh ("what the law is", "what makes X true"), "whose", "into which", "so that", partitive free relative | 8 |
| 10 | negated copular verbs + negated "can" ("is not the same as", "cannot be freed") | 4 |
| 10 | quotation (3); three-way "or" in a clause (1); reciprocal "one another" (1) | 5 |
| 10 | **REVIEW at integration: "cannot be freed" rewritten as "either can ... or" — check meaning is kept** | 1 |
| 12 | **SEMANTICS: "can" is absolute; need relative modality (Kratzer modal base: "can, given the facts about X"). Blocks NOBOTH (Lewis compossibility); false NEW conflict {TIMETRAVEL, CANKILL, CANNOTKILL}. Same family as the deontic norm-indexing fix** | 3 |
| 12 | **SEMANTICS: no counterpart-relative "could"; MODALINDISCERNIBLE true by form, Gibbard/Wiggins conflict too strong for counterpart theorists. Candidate pack: COUNTERPART (sortal-relative de re modality)** | 2 |
| 12 | negated identity + clause negation ("is not the statue", "it is not necessary that") | 4 |
| 12 | "whether"/"which" question clauses | 5 |
| 12 | lexicon: one slug shared by A and V ("present") needs a raw entry | 1 |
| 17 | **BUG (compiler): "that N" anaphora inside a that-clause (StatementThat / VS complement) does not resolve to outer referents** | 3 |
| 17 | n-ary "or" (3+ disjuncts) | 1 |
| 17 | distinctness between bound variables ("different", "distinct") | 2 |
| 17 | "dropped because" clauses linking reasons to opaque predicates (EXPLANATION pack only links compiled content) | ~8 |
| 14 | n-ary "either" (3+ disjuncts) | 2 |
| 14 | donkey anaphora under "no" | 1 |
| 14 | means/comparison phrases ("by sharing", "plays the same role as", "like ours"); "only" on an object | 5 |
| 14 | **SEMANTICS: nomic necessity ("by the laws of nature") has no operator; candidate NOMIC modal + pack** | 1 |
| 16 | proof / entailment operators ("follows from X alone", "a priori entails") | 5 |
| 16 | negated copular two-place ("is not about", "is not identical to") | 4 |
| 16 | anaphor to "we"; VP coordination ("both explains X and is Y") | 4 |
| 16 | schemas ("S or not S"); "infinitely many"; "equally well" | 3 |
| 18 | purpose clauses ("to prevent", "to keep from"); harm principle shared by 3 clusters | 2+3 |
| 18 | quantity comparatives ("more harm than", "as much as", "mainly") | 3 |
| 18 | possessives / reflexives ("their own body", "their lives") | 3 |
| 18 | **REVIEW at integration: HARMPRINCIPLE "only to prevent harm" became "threatens harm to other people"; SHMAGENCY takes atom reading** | 2 |
| 20 | possessives + free relatives | ~12 |
| 20 | quantity comparatives; mass partitive ("most of the wealth") | 5 |
| 20 | purpose clauses ("to repair", "aims to help") | 6 |
| 20 | **BUG (surface): CF inside If linearizes "if if it were the case ..."; "ought to not" — unique but not natural English. Fix the linearization (e.g. CF as "were it the case that", or "if, if ... ,") and "ought not to"** | 6 |
| 20 | "would" claims with no antecedent (forced into counterfactuals) | 6 |
| 15 | comparatives / superlatives / expected value ("most expected value", "explains better than") | 6 |
| 15 | possessives / relational nouns ("their genomes", "its own fitness", "the acceptance of") | 6 |
| 15 | dependence with indirect questions ("depends on", "whether", "how much") | 5 |
| 15 | **BUG (compiler): gerund act types inside that-clauses are not extracted** | 1 |
| 11 | **BUG (morphology): article oper gives "an universal"; needs exception list (universal, unique, one, European...)** | 2 |
| 11 | **BUG: "that property" binds its own NP in some positions (COEXTENSION opaque)** | 1 |
| 11 | **INTEGRATION: "physical property" two parses (compound N in mind/interlevel vs A+N); noun "state" owned by politics** | — |
| 11 | relational nouns / possessives ("the wave function of a system", "its instances") | 5 |
| 11 | embedded questions ("what X is like", "which of two Ns is more A") | 5 |
| 11 | time comparison ("first", "earlier") | 3 |
| 22 | quantity comparatives / proportions of amounts | 6 |
| 22 | complement after object ("make X richer", "lead X to") | 4 |
| 22 | tense and "because" inside relative clauses / NPs | 5 |
| 22 | **INTEGRATION: N("government") in healthcare vs PN("the government") in 6+ clusters (two parses)** | — |
| 22 | FINDING: BEQUESTFREE, LETTINGFREE (dropped glosses) are the step that applies LIBERTY to bequests and letting | 2 |
| 19 | purpose clauses ("to win", "to save", "to stop") | ~10 |
| 19 | quantity / degree comparatives ("more X lead to more Y", "worse off") | ~7 |
| 19 | possessives / reflexives ("one's own", "its own") | ~6 |
| 19 | concessive "even if" (dropped) | 3 |
| 21 | possessives ("its industries", "their records") | ~10 |
| 21 | comparatives / superlatives between NPs ("those most able to pay") | ~8 |
| 21 | VP coordination with agreement (hand-built raw "collects and keeps") | 4 |
| 21 | "never" (read as always-future-not) | 2 |
| 23 | possessive / reflexive anaphora inside VP ("its own laws", "itself", "their prices") | ~27 |
| 23 | comparatives: negated, cross-world, cross-group ("worse than without the ban") | ~10 |
| 23 | agent slot on act types ("for a seller to X"); generic definite ("the government of a democracy") | ~8 |
| 25 | possessives + pronoun-bearing free relatives ("their own children", "those whose", "what harms them") | ~22 |
| 25 | comparatives over counterfactual / averaged quantities | ~9 |
| 25 | VP coordination; ditransitive ("give X Y"); coordinated V2 ("work with, buy from or listen to") | ~12 |
| 24 | tense / aspect inside relative clauses ("carried out", "has done") | 6 |
| 24 | words after the object ("end X in time", "set X back") | 4 |
| 24 | "tend to" generics; "need not" (read as not-every-ought) | 3 |
| 24 | **REVIEW: PROPERTYDAMAGE "no person is hurt or put in danger" became adverb "harmlessly"** | 1 |
| 13 | non-entailing reasons ("because", "since") have no home except NOTES | ~12 |
| 13 | attitude verbs shared between NP object and that-clause ("believe X" / "believe that"); only "know" is SHARED | 4 |
| 13 | n-ary "either"; "is a N that VP" after "is" | 5 |


## Wave 2 (done 2026-12-14)

Built: negated copular two-place verbs ("is not part of"); "ought not to";
a/an exceptions; counterfactual as "were it the case that A, it would be the
case that B"; relational nouns ("critic of X", anaphor "that critic"); VP
coordination ("both ... and", "either ... or"); "in order to"; "cannot";
"it is not the case that"; "if and only if"; three-way "either"; "identical
to" as real identity; "other than"; "exactly n"; "given that B, A" (relative
modality); "it is physically necessary that" + NOMIC; DILEMMAS (norm-relative
ought) + AGGLOMERATION; DRT accessibility through "and", "some" restrictors,
and "no"/"not every" restrictors; generic atoms keyed by content; foreign
hidden premises loaded by `migrate check`; joint parse check
(`migrate parse`).

Still open: quantity comparatives and superlatives; embedded questions and
dependence ("whether X depends on Y"); quotation; time comparison
("before", "when"); tense inside relative clauses; possessive "'s";
concessive "even if"; non-entailing reasons ("since"); counterpart-relative
de re modality.
