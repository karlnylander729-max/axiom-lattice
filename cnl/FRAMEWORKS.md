# Atlas English — framework survey and recommended architecture

Date: 2026-12-13. Scope: the toolchain for `cnl/LANGUAGE.md`.
All maintenance dates come from the GitHub API, PyPI or opam on 2026-12-13.
"Verified" means the claim was checked against the primary source given.
Where only the abstract or a listing was checked, the text says so.

---

## 0. Summary

**Recommendation.** Use Grammatical Framework (GF) for the surface language only.
Its abstract syntax tree is the stored source of each claim. Build these parts in Python:
1. A semantic compiler from GF trees to a typed intensional logical form ("Atlas LF").
2. A lowering from Atlas LF to the logics the provers use.
   - The main target is the existing first-order Kripke layer, checked with Z3.
   - Second-order and hyperintensional fragments go to Lean 4, in a LogiKEy-style shallow embedding.
   - A TPTP/THF export is optional, for E, Vampire and Leo-III.

Ranta's Informath (GF + type-checked core + Lean output, in English, French, German and Swedish) is the nearest working template.

**Runner-up.** Build the front end from scratch in Python with Lark in strict LALR mode.
Strict LALR rejects every grammar with a conflict when the grammar is built.
A conflict-free LR(1) grammar is unambiguous, so the "one parse" guarantee is global.
The cost: English only in practice, hand-written morphology, and hand-written back-translation.

**Fallback logic.** Atlas LF and its lowering do not depend on the front end.
If GF fails the spike (section 5), replace only the parser.

**Must be built from scratch in any case.** No surveyed tool has:
- a sense-tagged lexicon with an equivocation check;
- explanatory "because"/ground;
- explicit generics;
- the atlas predicate inventory.
The semantic compiler and the lowering are new code.

---

## 1. Requirements used for the comparison

| Code | Requirement |
|---|---|
| R1 | Exactly one parse per accepted sentence; reject ambiguity |
| R2 | Typed semantics: agent, act, event, proposition, world, time, object |
| R3 | Sense-tagged lexicon; equivocation detection |
| R4 | Explicit quantifier scope; generalized quantifiers (most, few, exactly n) |
| R5 | Plurals (collective/distributive) and generics |
| R6 | Tense |
| R7 | Alethic, epistemic and deontic modality |
| R8 | Attitudes, de re / de dicto |
| R9 | Counterfactuals |
| R10 | "because" / "in virtue of" (ground, explanation) |
| R11 | Comparatives and degrees |
| R12 | Definite descriptions and presupposition |
| R13 | Anaphora |
| R14 | Back-translation formula to canonical English |
| R15 | Python + Z3 + Lean integration; one maintainer with AI help |
| R16 | Swedish and French (nice-to-have) |

Legend: **+** provides it; **~** partial or by your own work; **–** no.

---

## 2. Frameworks

### 2.1 Grammatical Framework (GF) and the Resource Grammar Library (RGL)

**What it is.** GF is a grammar formalism and compiler (Ranta).
One abstract syntax (typed trees, a logical framework) has many concrete syntaxes.
The concrete syntaxes are linearizations to strings.
Parsing is the inverse of linearization, so one grammar gives both directions.

**Primary sources.**
- GF book: Ranta, *Grammatical Framework: Programming with Multilingual Grammars*, CSLI 2011.
- CNLs in GF: Angelov & Ranta, "Implementing Controlled Languages in GF", CNL 2009, LNCS 5972, pp. 82–101.
  The paper ports ACE to Finnish, French, German, Italian and Swedish. https://research.chalmers.se/publication/105696
- ACE-in-GF code: https://github.com/Attempto/ACE-in-GF (last commit 2021-09-05).
- Language-to-logic in GF: Ranta, "Translating between language and logic: what is easy and what is difficult", CADE-23, LNCS 6803, 2011.
  https://doi.org/10.1007/978-3-642-22438-6_3
  Its thesis: simple language–logic interfaces are easy, and fully general translation has hard or unsolvable problems.
- RGL status page: 48 language entries.
  English, Swedish and French have complete Syntax, Lexicon and Dict modules and are marked "extensively tested" (page dated 2020-09-07).
  https://www.grammaticalframework.org/lib/doc/status.html
- Informath (Ranta 2025–26), the closest analogue:
  - MathCore is a minimal CNL.
  - Dedukti is the type-checked core, with output to Agda, Rocq and Lean.
  - Natural languages: English, French, German, Swedish.
  - GF parses may be ambiguous; type checking in Dedukti filters them.
  - Lean input reading was added in November 2026. Release 0.4 is current.
  - Sources: https://grammaticalframework.github.io/informath and arXiv:2606.16893.
- GF + type theory for inference: Bernardy & Chatzikyriakidis, IWCS 2017 (W17-6801), "GF meets Coq".
  Verified from the PDF:
  - 83% on 174 FraCaS problems from 5 sections.
  - They did **not** parse. They used a hand-made FraCaS treebank (Ljunglöf & Siverbo 2011) "thereby avoiding any syntactic ambiguity".
  - Code: https://github.com/GU-CLASP/FraCoq (last commit 2019-11-26).
- GFLean (Pathak 2024): rule-based GF to Lean autoformalization, in Haskell. arXiv:2404.01234.

**Maintenance.**
- gf-core: release 3.12 on 2025-08-03, last commit 2026-11-05. It has a native `macos-arm` installer.
- gf-rgl: release 20260403, last commit 2026-11-23.
- Python binding `pgf` 1.1 on PyPI (2025-08-08).
- Known pitfall: `pgf` and compiler versions must match (gf-core issue #153). Pin both.
- License: the RGL is LGPL/BSD. Application grammars may use any license.

**Against the requirements.**
- R1 ~. The parser returns all trees. You get "reject if more than one" for free, per sentence.
  It is not a global guarantee, because the RGL is built for coverage and is very ambiguous.
  The FraCoq result shows this: even experts avoided parsing.
  The Atlas concrete grammar must use the RGL as a morphology and agreement library under a narrow, hand-designed abstract syntax.
  Do not expose the full RGL syntax.
- R2 ~. Abstract syntax categories can carry sorts, for example `NP_agent`, `NP_prop`.
  GF also has dependent types, but the runtimes do not fully support them during parsing (not verified for 3.12).
  Plan for sort checking in Python after the parse.
- R3 +. A sense is a separate abstract function, for example `free_leeway_A` and `free_source_A`.
  Linearize it as "free[leeway]" or as a gloss. Equivocation then becomes a fact about constants.
- R4–R13 ~. GF is syntax only. Every semantic phenomenon is your own interpretation function over trees.
  GF helps by making the trees clean and typed.
- R14 +. This is GF's main strength. Linearization of the stored tree gives canonical English.
  For formulas that a prover produces, you need a formula-to-tree decompiler. Ranta 2011 calls this "easy" for plain FOL and harder for good style.
- R15 ~. The compiler is Haskell, but you install it as a binary.
  The runtime has a Python binding. Semantics stays in Python.
  There is no Z3 or Lean link; Informath shows a Lean route through Dedukti.
- R16 +. Swedish and French come from the same abstract syntax through the RGL API. The cost is lexicon work.

**Maturity.** High for syntax and multilinguality (about 25 years, active). Low for semantics: there is none built in.

**Integration cost.** Medium.
- Learn GF.
- Write about 150–300 abstract functions plus about 1,200 sense-tagged lexical entries.
- Write about 1–2k lines of Python for the tree-to-LF compiler.

**Risks.**
1. The RGL brings ambiguity. Mitigate with a narrow abstract syntax and the round-trip test (section 4.4).
2. Small community; Haskell toolchain; pgf version coupling.
3. Coverage pressure. Authors want "just one more construction", and each one adds ambiguity.

### 2.2 ccg2lambda (Mineshima, Martínez-Gómez, Bekki et al.)

**What it is.** It reads CCG derivations from a statistical parser (C&C or depccg for English, Jigg for Japanese).
YAML semantic templates map the derivations to higher-order lambda terms. Coq tactics decide entailment.

**Primary sources.**
- Mineshima et al., EMNLP 2015, D15-1244. Verified from the PDF, Table 3: FraCaS accuracy over 181 problems in 6 sections.
  | Section | ccg2lambda | Nutcracker (Boxer) |
  |---|---|---|
  | Total | .69 | .50 |
  | Quantifiers | .77 | — |
  | Plurals | .67 | — |
  | Adjectives | .68 | — |
  | Comparatives | .48 | — |
  | Attitudes | .77 | — |
  The system used 57 category templates and 80 closed-word entries.
  Attitudes and modals use a non-decomposition, higher-order treatment.
- Martínez-Gómez et al., EACL 2017, E17-1067: SICK, with on-demand lexical axiom injection.
- Repo: https://github.com/mynlp/ccg2lambda.

**Maintenance.** Last commit 2023-12-18. Its README says the install guide and Dockerfile "are not maintained now". depccg had its last commit on 2026-08-15.

**Against the requirements.**
- R1 –. A statistical parser picks one best parse. That is guessing, the exact thing we must not do.
- R2 –. It uses simple types (entity, event, proposition).
- R3 –. It has no senses.
- R4 +, R5 ~, R7 ~, R8 ~ (higher-order attitudes), R11 ~ (weak: .48).
- R9, R10 –.
- R14 –. It cannot generate.
- R15 ~. It is Python, but Coq is the prover.
- R16 –. English and Japanese only.

**Use for us.** It is a design reference only:
- the YAML template idea (semantics keyed by syntactic category);
- the higher-order attitude encoding.

**Risk if adopted.** Nondeterminism, unmaintained code, and a second proof assistant.

### 2.3 Attempto Controlled English (ACE), APE, RACE

**What it is.** ACE is the best-known logic-oriented CNL. APE parses ACE into DRS, FOL, TPTP, OWL and a paraphrase. RACE is its reasoner.

**Primary sources.**
- APE repo: https://github.com/Attempto/APE. It is SWI-Prolog with about 2,000 built-in lexicon entries plus user lexicons. License LGPL-3.0.
- Interpretation rules (verified): http://attempto.ifi.uzh.ch/site/docs/ace_interpretationrules.html
  - ACE does **not** reject ambiguity. Fixed rules decide it:
    - prepositional phrases attach to the verb;
    - a relative clause attaches to the noun just before it;
    - "and" binds tighter than "or";
    - scope follows surface order;
    - a pronoun takes the most recent accessible antecedent that agrees.
  - Only inaccessible anaphors are rejected.
- Modality and sentence subordination exist (can/must, possible/necessary, "it is false that").
  The DRS extensions are in the Zurich technical report ifi-2009.04. I checked the existence of this report, not its operator list.

**Maintenance.** Last tagged release 6.7-131003 (2013-10-04). Last commit 2024-04-21. In practice it is frozen.

**Against the requirements.**
- R1 ~. Each sentence gets one reading by convention.
  That is deterministic, but a philosopher who reads "every mind perceives some object" by ordinary English defaults can misread it.
  The spec says "reject, never guess". ACE's rules are the opposite design choice.
  The paraphrase output only partly offsets this.
- R2 –. ACE has no sorts.
- R3 –. ACE has no senses.
- R4 ~. It has every, some, no, and numbers ("at least 3"). "Most" is not FO.
- R5 ~. It has plurals with collective/distributive readings ("each of"). It has no generics.
- R6 ~. It has present tense only (other tenses are not in ACE 6, as far as I know).
- R7 ~ (can/must, possible/necessary). R8 ~ (that-clauses, no de re/de dicto control).
- R9 –, R10 –, R11 ~ (comparative adjectives), R12 ~, R13 + (DRT accessibility).
- R14 + (DRS to ACE verbalizer). R15 ~ (Prolog sidecar).
- R16 ~ (through ACE-in-GF).

**Use for us.** Copy two things:
- DRT accessibility for anaphora;
- showing the author a canonical paraphrase.
Reject its disambiguation by convention.

### 2.4 Naproche and ForTheL

**What it is.** ForTheL is the CNL for mathematics (Paskevich, after Glushkov's SAD).
Naproche runs inside Isabelle/PIDE. It translates ForTheL/LaTeX texts to first-order proof obligations and sends them to E through TPTP.

**Primary sources.**
- Repo: https://github.com/naproche/naproche ("Write formal proofs in natural language and LaTeX"). GPL-3.0.
- Releases: https://naproche.github.io/download.html lists Naproche-20240519, -20250328 and -20251110. The last one ships with Isabelle 2025-1/2.
- Koepke, NaFoMa 2025 slides: ForTheL, then enriched FOL, then TPTP, then E.
- Naproche-ZF is an experimental set-theory variant (Springer LNCS, 2024).

**Maintenance.** Active. Last commit 2026-11-17.

**Against the requirements.**
- R1 ~. Naproche resolves by convention, like mathematics.
- R2 ~. It has "notions" (soft types) and signature extensions. These are useful precedents for our sorts and senses.
- R4 +. Explicit variables give unambiguous anaphora: "Let x be a mind."
- R6–R11 –. It handles mathematics only: no modality, attitudes, tense or counterfactuals.
- R14 –. It has no back-translation.
- R15 ~. It is Haskell inside Isabelle.

**Lesson.** A CNL plus first-order ATPs can check long texts (whole textbook chapters).
The obligation generator matters more than the grammar.
Copy its variable-based anaphora ("a mind M ... M") for complex sentences.

### 2.5 Discourse Representation Theory (DRT) and Boxer

**What it is.** DRT (Kamp & Reyle, *From Discourse to Logic*, 1993) gives box structures that handle anaphora and donkey sentences.
Presupposition-as-anaphora (van der Sandt 1992) gives a projection algorithm.
Boxer (Bos, "Wide-coverage semantic analysis with Boxer", STEP 2008) reads C&C CCG output and produces DRSs, then FOL.
Its successor is the Parallel Meaning Bank, which now uses neural parsers (Zhang, Bouma & Bos, CL 2025).

**Maintenance.** I found no maintained public Boxer or C&C repository. NLTK keeps a wrapper (`nltk.sem.boxer`) that expects the external binaries.
Treat the tool as unavailable. The theory is current.

**Against the requirements.**
- DRT gives the best-understood treatment of R12 (presupposition projection) and R13 (accessibility).
- DRT extensions cover tense (Kamp–Reyle) and attitudes (Kamp's ADT).
- Boxer as a tool fails R1 (statistical parser), R3 and R14.

**Use for us.** Make Atlas LF DRS-like at the discourse level. A route is a discourse:
- referents introduced by indefinites;
- accessibility for pronouns;
- presuppositions as separate, visible obligations.

### 2.6 Type Theory with Records (TTR; Cooper)

**Primary sources.**
- Cooper, *From Perception to Communication: A Theory of Types for Action and Meaning*, OUP 2023, open access (CC BY-NC-ND).
  https://library.oapen.org/handle/20.500.12657/62889
- pyttr: https://github.com/robincooper/pyttr. Python, 9 stars, last commit 2026-12-02.

**Assessment.**
- TTR is strong for dialogue, perception, frames and situated meaning.
- Record types give structured propositions. This is useful for the hyperintensionality that attitudes and ground need.
- It has no prover. pyttr is research code.
- It contributes nothing to R1, R14 or R16.

**Verdict.** Use it as a theoretical reference only.

### 2.7 Modern Type Theory semantics (MTT; Luo, Chatzikyriakidis)

**Primary sources.**
- Luo, "Formal semantics in modern type theories with coercive subtyping", *Linguistics and Philosophy* 35 (2012).
- Chatzikyriakidis & Luo, *Formal Semantics in Modern Type Theories*, Wiley-ISTE (2021 per publisher listing).
- Chatzikyriakidis & Luo, "Natural Language Inference in Coq", JoLLI 2014.
- FraCoq (2.1 above).
- Related: Dependent Type Semantics (Bekki & Mineshima). Its parser lightblue (Haskell, CCG to DTS, mainly Japanese) is active (last commit 2026-12-12).

**Assessment.**
- Common nouns are types: "every man" quantifies over the type Man. This gives R2 for free and rejects sort errors.
- Coercive subtyping handles copredication.
- Dependent types handle anaphora (DTS).

**Problem for the atlas.** In MTT the type structure is fixed metaphysics.
The engine's `defs_sorts.py` deliberately leaves contested kinds overlapping:
- propositions vs sets of worlds;
- persons vs their attributes (divine simplicity);
- numbers vs sets.
A type system with disjoint types for these would settle open debates by syntax.

Other problems:
- Proof automation is Coq tactics. The Lean ecosystem for MTT semantics is nil.
- It gives nothing for R1, R14 or R16.

**Verdict.** Take one idea: **grammatical sorts for error checking, ontological sorts as debatable predicates**. Do not adopt the framework.

### 2.8 Abstract Categorial Grammars (ACG; de Groote 2001)

**What it is.** Grammars as lexicons (homomorphisms) between typed lambda-calculi.
The same abstract term maps to a surface string and to a logical form. Parsing and generation are both supported.

**Tool.** ACGtk (INRIA/LORIA, Pogodalla), OCaml, CeCILL license. Latest opam version 2.2.0. https://ocaml.org/p/acgtk ; http://acg.loria.fr/

**Assessment.**
- ACG is the cleanest theory for "one abstract term, two interpretations" (string and logic).
  GF's abstract/concrete split is the same design idea with a much larger linguistic library.
- ACGtk has no multilingual resource library and a very small community.
- It is an OCaml sidecar.

**Verdict.** Not recommended. GF gives the same architecture with more support.

### 2.9 Montague-style lambda pipelines in Haskell or Lean

**Haskell.** Van Eijck & Unger, *Computational Semantics with Functional Programming* (CUP 2010), is the textbook pipeline. It is pedagogical, not a tool.

**Lean 4.**
- linglib (https://github.com/linglib-community/linglib).
  - Created 2026-01-23; about 9,800 commits; very active (2026-12-13).
  - It pins Lean v4.36.0 and Mathlib v4.36.0. That is the same Lean as `lean/lean-toolchain`, but the repo has no Mathlib.
  - It has modules for degrees and comparatives, plurality, conditionals/counterfactuals, modality (Kratzer conversational backgrounds), attitudes and dynamic semantics (PCDRT/ICDRT). I checked the file tree.
  - Its README says most code is AI-written and needs review.
  - It is a library of definitions, not a parser for controlled English.
- Gordon & Matskevich, "Trustworthy Formal Natural Language Specifications", Onward! 2023, arXiv:2310.03885.
  They translate a subset of English to formal claims entirely inside Lean, with proof certificates of each word's interpretation.
  I read the abstract only; it shows that a Lean-native front end is feasible.

**Verdict.**
- A Lean-native parser would make Lean the spine. That is a poor fit for a Python + Z3 engine and one maintainer.
- linglib is a source of Lean definitions to compare against when you write lowerings (for example degree semantics).
- Do not depend on linglib: it is unreviewed and needs Mathlib.

### 2.10 Benzmüller: shallow semantical embeddings and LogiKEy

**What it is.** Benzmüller embeds an object logic (modal, deontic, higher-order modal, free logic) into classical HOL.
The embedding lifts propositions to world-indexed predicates. Isabelle/HOL then automates it: Sledgehammer for proofs, Nitpick for countermodels.
LogiKEy (Benzmüller, Parent & van der Torre, *Artificial Intelligence* 287, 2020) applies this to ethics, law and metaphysics.

**Primary sources.**
- LogiKEy repo: https://github.com/cbenzmueller/LogiKEy. Last commit 2026-12-08.
- Gödel's ontological argument: Benzmüller & Woltzenlogel Paleo, ECAI 2014. Leo-II found that Gödel's own variant is inconsistent.
- Benzmüller, "Gödel's and Scott's Variants of the Ontological Argument in Lean 4 and TPTP THF", arXiv:2609.26806 (v3, 2026-10-01). Verified abstract:
  - all 30 Isabelle theories ported to Lean 4;
  - the postulates each proof uses are listed through `#print axioms`;
  - a THF/SMT-LIB benchmark of 294 theorems and 45 non-theorems;
  - five THF provers plus cvc5 prove 232 in 60 s.
  - Code is in the arXiv ancillary files.
  This is the **Lean analogue of LogiKEy** we were asked about. It exists, it is recent, and it uses our proof assistant.
- Benzmüller & Kirchner, "First-Order Modal Logic in HOL: Deep and Shallow Embeddings with Automated Faithfulness", arXiv:2607.10880 (Isabelle2026). It proves that the shallow embedding agrees with the deep Kripke semantics.
- Related computational metaphysics:
  - Fitelson & Zalta, "Steps toward a computational metaphysics", JPL 2007 (Prover9).
  - Kirchner, Benzmüller & Zalta, Principia Logico-Metaphysica in Isabelle (RSL 2020).
- HO provers: Leo-III (https://github.com/leoprover/Leo-III), release v1.7.18 (2025-04-04), last commit 2026-11-11.
- Lean automation: lean-auto (last push 2026-11-24), Duper (2026-11-24), lean-smt (2026-12-11).

**Against the requirements.** This is a backend, not a front end. It is the best available answer for:
- R7 and R8 at higher order: quantifying over properties, varying domains, de re across worlds;
- R9 through embedded conditional logics;
- deontic logics (LogiKEy's DDL/SDL embeddings).

**Integration cost.**
- Low for Lean. The existing `leancheck.py` already uses a shallow style (`structure Model`, `def A (m : Model) : Prop`).
- Lean automation is weaker than Sledgehammer. Expect hand proofs or `lean-auto`/Duper.
- THF export to Leo-III/E/Vampire adds automation without Isabelle.

**Risk.** Shallow embeddings fix one semantics (for example constant domain, S5). Each fragment must state its frame conditions as visible premises.
Benzmüller's own result shows why: the frame used changes what is provable (KB, not S5; symmetric frames suffice for Scott's collapse).

### 2.11 Logics of ground (Fine; Correia; Poggiolesi) and implementations

**Primary sources.**
- Fine, "Guide to Ground", in Correia & Schnieder (eds.), *Metaphysical Grounding*, CUP 2012.
- Fine, "The Pure Logic of Ground", *Review of Symbolic Logic* 5(1), 2012.
- Correia, "Grounding and Truth-Functions", *Logique et Analyse* 211 (2010), 251–279.
  Correia later revises part of it in "On the Logic of Factual Equivalence", RSL 2016.
- Poggiolesi:
  - "On defining the notion of complete and immediate formal grounding", *Synthese* 193 (2016);
  - "On constructing a logic for the notion of complete and immediate formal grounding", *Synthese* 195 (2018), with the natural deduction calculus NGD (sound and complete).
- A 2025 paper characterises logical grounds directly and proves decidability: arXiv:2503.21264.

**Implementations.**
- **ModelChecker** (Brast-McKie), https://github.com/benbrastmckie/ModelChecker. `pip install model-checker`, v1.4.1 (2026-10-01), GPL-3.0, Python + Z3.
  - It implements bilateral truthmaker semantics ("Logos") with extensional, modal, constitutive and counterfactual operators.
  - The constitutive operators are ground (≤), essence (⊑), propositional identity (≡) and relevance (≼). Fine's imposition counterfactuals are also included.
  - States are N-bit bitvectors; models are finite.
  - The docs do not mention first-order quantifiers. Treat it as propositional.
  - Papers: Brast-McKie, "Identity and Aboutness", JPL 50 (2021); "Counterfactual Worlds", JPL (2025).
- I found no Isabelle or Lean formalisation of Fine's or Poggiolesi's ground logics. My search came back empty, and that is not proof of absence.

**Against the requirements.** This is the only tool in the survey with an executable semantics for R10. It already runs on Z3.
It cannot take the atlas's first-order claims directly.

**Use for us.**
1. Lower "p because q" / "p in virtue of q" to the existing relation `grounds(q, p)` over **content terms** (section 3.3).
2. Add Fine's pure-logic axioms (factivity, irreflexivity, transitivity, amalgamation, cut) as visible postulates.
3. Add Poggiolesi's/Fine's impure rules (p grounds p∨q; p,q ground p∧q; ¬p grounds ¬(p∧q)) as schemas. Instantiate them only for the contents that occur in a route.
4. Use ModelChecker as an independent cross-check on the propositional skeleton of ground and counterfactual routes.

**Risk.** There is no consensus logic of ground. Each axiom is a philosophical commitment and must be shown as a premise, not built in.

### 2.12 Evaluation suites

| Suite | Size | Fit |
|---|---|---|
| FraCaS (Cooper et al. 1996; MacCartney's XML) | 346 problems in 9 sections | Best fit. Quantifiers, plurals, anaphora, ellipsis, adjectives, comparatives, temporal, verbs, attitudes. Rewrite in Atlas English as a regression suite. |
| SICK (Marelli et al., LREC 2014, L14-1314) | about 10,000 pairs | Poor fit. Image-caption sentences, mostly lexical knowledge. |
| JSeM (Bekki) | Japanese FraCaS-style | Not needed. |
| FOLIO (Han et al., arXiv:2209.00840) | 1,430 conclusions, 487 premise sets, FOL checked by a prover | Useful format template; general domain. |
| AAAC / DeepA2 (DebateLabKIT) | synthetic argument reconstructions | Format reference for premise/conclusion annotation. |
| Benzmüller 2026 THF benchmark | 294 theorems + 45 non-theorems | Higher-order modal metaphysics; a direct regression for the Lean/THF backend. |
| ModelChecker examples | theory example files | Ground and counterfactual cross-checks. |

**No philosophy-specific NL-to-logic suite was found.** The nearest is RepublicQA (arXiv:2509.24765); I could not confirm it has formal annotations.

Build one: an **Atlas Inference Suite** of about 200 items. Each item has premises, a hypothesis and a gold label (yes/no/unknown). Include seeded fallacies:
- quantifier-scope shift (the Berkeley test);
- equivocation on a sense-tagged word;
- false dilemma;
- de re / de dicto swap;
- modal fallacy: □(p→q) vs p→□q;
- counterfactual transitivity and strengthening of the antecedent (both must fail);
- "because" used as a mere conditional;
- presupposition failure.

---

## 3. Recommended architecture

```
 Atlas English text
        │  GF parser (pgf)  ── all trees
        ▼
 GF abstract trees ── ambiguity gate: >1 tree with distinct LF → reject,
        │                show each reading's canonical English
        │  Python semantic compiler (new)
        ▼
 Atlas LF  (typed, intensional, DRS-like discourse; stored with the tree)
        │  checks: sorts, senses, presuppositions, anaphora
        │  lowering (new), per fragment
        ├─► F1  FO + worlds/times as terms ───────────► Z3 (existing engine)
        ├─► F2  proportional GQs, generics ───────────► Z3 + axiom schemas (sound, incomplete)
        ├─► F3  ground, attitudes (content terms) ────► Z3; ModelChecker cross-check
        └─► F4  higher-order / varying domain ────────► Lean 4 shallow HOML; THF → Leo-III/E
 Back-translation: stored tree → GF linearize (en; sv, fr later)
                   prover formula → decompiler → tree → linearize (partial)
```

### 3.1 Layer 1: surface grammar (GF)

- **Abstract syntax `Atlas.gf`.** Write it by hand and keep it narrow (about 150–300 functions).
  Its categories are semantic, for example `Claim`, `Det`, `CN_agent`, `CN_prop`, `VP`, `Clause`, `Modal`, `Attitude`, `Because`, `Cf`.
- **Lexicon `AtlasLex.gf`.** One abstract function per *sense*, generated from `engine/primitives.py`. For example:
  - `free_leeway_A`
  - `free_source_A`
  - `knows_fallible_V2S`
  The English concrete prints the sense tag the way LANGUAGE.md already proposes: `free[leeway]`.
- **Concrete `AtlasEng.gf`.** Use the RGL *API* (`mkCl`, `mkNP`, ...) for inflection and agreement.
  Do not open the full RGL syntax to parsing. Explicit scope words are part of the grammar:
  - "for every mind M, ..." (wide scope, explicit variable);
  - "it is possible that ...";
  - "X believes of Y that it ..." (de re) vs "X believes that ..." (de dicto);
  - "each" vs "together" (distributive vs collective);
  - "typically, a raven is black" (a generic, never a bare plural).
- **Anaphora.** Use explicit variables (ForTheL style) or pronouns.
  A pronoun is accepted only when exactly one accessible antecedent agrees. Do not use ACE's "most recent" rule.
- **Ambiguity gate.** Parse and compile every tree to LF. Accept if all trees give the same LF up to alpha-equivalence; such ambiguity is harmless.
  Otherwise reject, and show the canonical English of each reading.

### 3.2 Layer 2: Atlas LF (the investment that outlives the parser)

Atlas LF is a small typed lambda-calculus with explicit index arguments (Gallin Ty2 style: worlds and times are variables).
It has these node types:
- `Q(gq, var, sort, restrictor, scope)`, with gq ∈ {every, some, no, exactly n, at least n, most, few}.
- `Modal(force, flavour, body)`, with flavour ∈ {alethic, epistemic(agent), deontic(agent?)}.
- `Att(agent, verb, content, mode)`, with mode ∈ {de dicto, de re(vars)}.
- `Cf(antecedent, consequent, would|might)`.
- `Because(explanans, explanandum, kind)`, with kind ∈ {ground, cause, explanation}.
- `Cmp(degree_relation, a, b)`.
- `The(var, restrictor, body)`, plus a presupposition record.
- `Gen(var, restrictor, body)`.
- `Tense(past|present|future, body)`.
- `Sum(...)` / `Each(...)` for plurals.

**Typing.** Use two levels, because a single level would settle debates by syntax:
- **Grammatical sorts** (agent, act, event, proposition, world, time, object) catch category errors when the sentence is compiled ("the number 7 is free[leeway]").
- **Ontological kinds** stay predicates with postulates (`defs_sorts.py`). Their overlaps stay debatable, as now.

### 3.3 Layer 3: lowering per fragment

- **F1, first-order Kripke (Z3; this is the existing engine).**
  - The standard translation uses explicit `w` (and `t`).
  - Tense needs time-indexed truth. The current `holds_at(p, w)` has no time argument. Add `holds_at(p, w, t)` or world–time indices. This is a change to the engine.
  - Deontic: keep `ought(x, a)` for agent-act claims. Add an ideal-world accessibility for "it ought to be that p".
    Standard deontic logic (SDL) has known paradoxes (Ross, Chisholm). Pick the deontic logic per cluster and show it as a premise.
  - Counterfactuals: Lewis/Stalnaker with `closer(w, u, v)`.
    "If A were, B would" at w means: every A-world u with no A-world v closer than u is a B-world (limit assumption stated).
    Centering and ordering are axioms, shown as premises. Conditional excluded middle is optional (Stalnaker on, Lewis off).
  - Comparatives: primitive strict orders (`better(a, b)`) with transitivity and asymmetry as visible postulates.
    Use degrees (Z3 reals) only where numbers matter.
  - Definite descriptions: Russellian lowering for the prover. Existence and uniqueness are also listed as presupposition premises on the site, so Strawson-style failure is visible, not silent.
- **F2, non-first-order quantifiers and generics.**
  - "Most" is not first-order definable (Barwise & Cooper 1981). Lower it to an uninterpreted relation `most(A, B)` with sound axiom schemas:
    - right upward monotonicity;
    - "most A are B" and "most A are C" give "some A is B and C";
    - conservativity.
    The result is sound but incomplete; show that on the site. An optional finite-cardinality check is possible.
  - Generics `Gen` lower to a normality accessibility (`normal(w, x)`-style). Instantiation is deliberately not valid.
- **F3, hyperintensional contents (attitudes, "because").**
  - Do not use Hintikka accessibility for belief. With it, an agent who believes p believes every necessary equivalent of p (logical omniscience).
    That breaks Frege cases, conceivability arguments and mathematical belief, which are core atlas topics.
  - Generalise the existing `that_*` functions instead (this is closure conversion):
    each embedded clause with free variables x̄ becomes a content term `c_k(x̄)`, with the postulate
    `∀x̄ ∀w (holds_at(c_k(x̄), w) ↔ ST_w(φ))`.
  - De re = the variable is bound outside and passed in. De dicto = the quantifier is inside the clause. The distinction is syntactic and visible.
  - Content identity is by structure (the same clause up to alpha gives the same term). This is an explicit hyperintensional grain choice.
  - `believes(x, c)`, `knows(x, c)` and `grounds(c1, c2)` then stay first-order, so Z3 still works.
- **F4, higher-order or varying-domain claims.** Examples: Gödel-style "every positive property ...", and existence-dependent de re across worlds.
  - Lower these to a Lean 4 shallow higher-order modal embedding, following Benzmüller's Lean port (arXiv:2609.26806).
  - Export THF for Leo-III/E/Vampire automation.
  - Lean remains the audit layer, as now. `leancheck.py` needs one more mode: formula-checked proofs over the HOML embedding.

### 3.4 Equivocation check (R3)

Sense tags make two senses two constants, so a single route cannot silently equivocate.
To *detect* an equivocation in a reconstructed argument, add the bridge axiom `∀x (free_leeway(x) ↔ free_source(x))`.
- If the route is valid with the bridge and invalid without it, report an equivocation.
- The bridge itself is then shown as the hidden premise.
This is the same pattern as `berkeley_test.py`.

### 3.5 Back-translation (R14)

- **Primary.** Store the GF tree beside every claim. Canonical English = linearize(tree). This direction is exact.
- **Secondary.** Prover output (countermodels, derived lemmas, hidden premises) is a formula with no tree.
  Write a decompiler from Atlas LF patterns to trees. It succeeds only on the image of the compiler; otherwise it falls back to the existing template English (`engine/english.py`).
- **Invariant, run in CI on all sentences.** For every stored tree t, `parse(linearize(t))` must give exactly {t}, or only trees with the same LF.
  This one test enforces R1 and R14 together. It also catches ambiguity added when the grammar grows.
  Add GF random tree generation (`gt`/`gr`) up to depth 5 to test sentences not yet written.

### 3.6 Fallback

Replace layer 1 with a Python front end:
- Lark 1.3.1 in `strict=True` LALR mode.
  I checked locally that a strict build raises `GrammarError: Shift/Reduce conflict`, while a non-strict build silently resolves the conflict.
- A hand-written morphology table generated from `primitives.py`.
- Template-based back-translation.
Layers 2–3 are unchanged. Swedish and French then cost a hand-written generator each.

---

## 4. Comparison matrix (as candidate front ends + semantics)

| | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R13 | R14 | R15 | R16 | Maintained |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GF + own semantics | ~ | ~ | + | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | + | ~ | + | yes (2026-11) |
| Lark strict + own semantics | + | ~ | + | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | + | – | yes (2025-10) |
| ACE / APE | ~ (convention) | – | – | ~ | ~ | – | ~ | ~ | – | – | ~ | ~ | + | + | ~ | ~ | frozen (2013/2024) |
| ccg2lambda | – | – | – | + | ~ | – | ~ | ~ | – | – | ~ | ~ | ~ | – | ~ | – | no (2023) |
| Boxer / DRT | – | – | – | + | ~ | ~ | ~ | ~ | – | – | ~ | + | + | – | – | – | tool unavailable |
| Naproche / ForTheL | ~ | ~ | ~ | + | – | – | – | – | – | – | – | ~ | + | – | ~ | – | yes (2026-11) |
| MTT (Coq) | – | + | ~ | + | + | ~ | ~ | ~ | – | – | ~ | ~ | + (DTS) | – | – | – | research code |
| TTR / pyttr | – | + | ~ | ~ | ~ | ~ | ~ | ~ | – | – | ~ | ~ | ~ | – | ~ | – | research code |
| ACG / ACGtk | ~ | + | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | + | – | ~ | low activity |
| LogiKEy / Lean HOML | backend | ~ | – | + | – | ~ | + | + | + | – | ~ | ~ | – | – | + (Lean) | – | yes (2026-12) |
| ModelChecker (ground) | backend | – | – | – | – | ~ | + | – | + | + | – | – | – | – | + | – | yes (2026-10) |

For "own semantics" rows, ~ means achievable with the recommended LF and lowering, not provided by the tool.

---

## 5. First steps (these replace roadmap phase 2)

1. **Spike, with a decision gate.**
   - Install GF 3.12 (macOS arm pkg) and pgf. This is a software install, so confirm it first.
   - Write the abstract syntax and English concrete syntax for the 20 axioms of `idealism.py` and `theology.py`.
   - Compile to LF, lower to F1, and compare with the hand formulas using `engine.solver.equivalent`.
   - Pass criteria: the round-trip invariant holds, and `berkeley_test.py` is reproduced from parsed text.
   - If the gate fails, switch to the Lark fallback and keep the LF.
2. Add sense-tagged entries for the contested words (free, know, cause, good, God). Add the bridge-axiom equivocation test (roadmap phase 3).
3. Build the Atlas Inference Suite (2.12) and the FraCaS subset in Atlas English before migrating clusters.
4. Add F3 content terms (generalised `that_*`) and the ground postulates as visible premises.
5. Add F4 only when a cluster needs it (theology: Gödel/Anselm; modal metaphysics).

---

## 6. Decisive technical risks

1. **Depth versus one-parse.** Each added construction (relative clauses, PP attachment, coordination, scope adverbs) adds ambiguity.
   GF detects ambiguity per sentence but does not prevent it.
   The round-trip CI invariant and random generation are the control. Without them, the language degrades silently.
2. **Semantic choices are philosophical commitments.** Every lowering takes a side:
   - possible-worlds attitudes (logical omniscience);
   - Lewis vs Stalnaker counterfactuals;
   - SDL paradoxes;
   - the axioms of ground;
   - the semantics of generics.
   If these are built into the compiler, the atlas begs questions invisibly, which is the very failure Atlas English exists to prevent.
   Mitigation: every frame condition and operator axiom is a named, visible, removable premise. Prefer the weakest logic that validates the route.
3. **Decidability and scale.** The F1 lowering is full first-order logic with quantifier alternation over worlds, times and contents.
   Z3 gives "unknown" or times out on some routes. Adding times and content postulates makes this worse.
   Mitigations:
   - route-local premise sets (as now);
   - relevance filtering of postulates;
   - a second FO prover through TPTP (E or Vampire) for cross-checking;
   - Lean only for audits.
4. **Toolchain bus factor (smaller).** GF (Haskell, few maintainers) and pgf version coupling.
   Pin versions. The fallback front end limits the damage to layer 1.
5. **Back-translation of prover output (smaller).** Formulas from the provers have no tree.
   The decompiler covers only the compiler's image, so some site text stays in template English.

## Sources (primary, cited above)
- GF: https://www.grammaticalframework.org ; https://github.com/GrammaticalFramework/gf-core ; https://github.com/GrammaticalFramework/gf-rgl ; https://pypi.org/project/pgf/ ; https://github.com/GrammaticalFramework/gf-core/issues/153
- Informath: https://grammaticalframework.github.io/informath ; https://arxiv.org/abs/2606.16893 ; GFLean https://arxiv.org/abs/2404.01234
- Angelov & Ranta 2009: https://research.chalmers.se/publication/105696 ; ACE-in-GF https://github.com/Attempto/ACE-in-GF
- Ranta 2011 CADE: https://doi.org/10.1007/978-3-642-22438-6_3
- FraCoq: https://aclanthology.org/W17-6801/ ; https://github.com/GU-CLASP/FraCoq
- ccg2lambda: https://aclanthology.org/D15-1244/ ; https://aclanthology.org/E17-1067/ ; https://github.com/mynlp/ccg2lambda ; depccg https://github.com/masashi-y/depccg
- ACE/APE: https://github.com/Attempto/APE ; http://attempto.ifi.uzh.ch/site/docs/ace_interpretationrules.html
- Naproche: https://github.com/naproche/naproche ; https://naproche.github.io/download.html
- Boxer/PMB: https://www.nltk.org/api/nltk.sem.boxer.html ; https://arxiv.org/abs/1702.03964
- TTR: https://library.oapen.org/handle/20.500.12657/62889 ; https://github.com/robincooper/pyttr
- MTT: https://www.cs.rhul.ac.uk/~zhaohui/ ; https://aclanthology.org/W17-6801/ ; lightblue https://github.com/DaisukeBekki/lightblue
- ACG: https://ocaml.org/p/acgtk ; https://aclanthology.org/2016.jeptalnrecital-demo.1
- Lean: https://github.com/linglib-community/linglib ; https://arxiv.org/abs/2310.03885 ; https://github.com/leanprover-community/lean-auto ; https://github.com/leanprover-community/duper ; https://github.com/ufmg-smite/lean-smt ; https://github.com/FormalizedFormalLogic/Foundation
- Benzmüller: https://github.com/cbenzmueller/LogiKEy ; https://arxiv.org/abs/2609.26806 ; https://arxiv.org/abs/2607.10880 ; https://ar5iv.arxiv.org/html/2001.04701 ; Leo-III https://github.com/leoprover/Leo-III
- Ground: https://github.com/benbrastmckie/ModelChecker ; https://pypi.org/project/model-checker/ ; https://link.springer.com/doi/10.1007/s11229-016-1265-z ; https://arxiv.org/abs/2503.21264
- Evaluation: https://aclanthology.org/L14-1314/ ; https://arxiv.org/abs/2209.00840 ; https://huggingface.co/datasets/DebateLabKIT/aaac ; https://arxiv.org/abs/2509.24765
- Lark: https://lark-parser.readthedocs.io/en/latest/parsers.html
