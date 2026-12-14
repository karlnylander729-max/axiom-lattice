# Migrating a cluster to Atlas English (gate G4)

Goal: every atlas claim gets an Atlas English sentence. The sentence parses
in exactly one way, compiles to first-order logic, and keeps the claim's
content. The atoms then become labels derived from compiled claims.

Read first: `cnl/LANGUAGE.md` (design and gate results), then one finished
cluster file, `cnl/clusters/theology.py` and `cnl/clusters/idealism.py`.

## What you write

One file per cluster: `cnl/clusters/<cluster>.py`, where `<cluster>` is the
module name in the repo root (e.g. `freewill.py` -> `cnl/clusters/freewill.py`).
Write only the cluster's own axioms (its "home" axioms). An axiom imported
from another cluster belongs to that cluster's file.

```python
"""Atlas English for the <cluster> cluster."""
from cnl.lexicon import N, A, AP, V1, V2, V3, VS, PN, Adv, Doc, V1have, add

N("agent")                 # lexicon additions this cluster needs
V2("deserve")

CLAIMS = {"ID": "Atlas English sentence."}
ARGUMENTS = {"ID": ["premise.", "premise.", "so, conclusion."]}  # optional
HIDDEN = {"NAME": "sentence."}     # premises the atom layer silently assumes
PACKS = ("D",)                     # logic packs the claims are read under
NOTES = {"ID": "what the rewrite changed, and why"}
UNSUPPORTED = {"ID": "phenomenon: what Atlas English cannot yet say"}
```

Check your work (it builds a private copy of the grammar, so parallel runs
are safe):

    uv run python -m cnl.migrate check <cluster>
    uv run python -m cnl.migrate status

Iterate until the check shows no PARSE and no BANNED lines.

## The rules

1. **Faithful content.** Translate what the claim asserts, no more, no
   less. Never add content to make a conflict work. Never drop a condition.
2. **One claim, one proposition.** If the original bundles reasons ("so",
   "since", "because" as a reason, a colon gloss, an example), the CLAIM is
   the asserted proposition. The reasons go to ARGUMENTS (premises plus
   "so, ..."). Drop examples ("e.g. ...") and parenthetical labels; say so
   in NOTES.
3. **Hidden premises are findings.** When a conflict that the atom layer
   has needs a premise no claim states, write it in HIDDEN and explain it
   in NOTES. Do not fold it into a claim.
4. **Quantifiers are explicit.** Use "every", "some", "no", "most", "many",
   "few". Use a bare plural ("persons have rights") only for a true generic
   that allows exceptions. "Persons have rights" meant as a universal is
   "every person has some right".
5. **Scope is word order.** The first quantifier takes widest scope. Write
   the sentence so the order gives the intended reading.
6. **No pronouns.** Refer back with "that N" (the nearest earlier noun
   phrase whose head noun is N). Inside "every N that ..." or "if ...",
   an earlier "some M" is visible to later "that M" (donkey sentences).
7. **One relative clause per noun.** For more conditions, use
   "every N that VP is such that ...", or adjectives, or "both ... and ...".
8. **One sense, one entry.** Before adding a word, search the lexicon:
   `grep -rn '"word"' cnl/lexicon.py cnl/clusters/`. Reuse an entry if its
   sense is yours. If you need a different sense of an existing word, give it
   a different surface form ("politically free" vs "free"). Never redefine an
   existing function with different forms (the check fails).
9. **No banned words.** `vocabulary.BANNED` lists near-synonyms that must
   not be displayed (claim -> statement, want -> desire, action -> act,
   require -> need, ...). The check flags them.
10. **Vague words stay words.** "rich", "serious", "large" are predicates. Do
    not invent thresholds.
11. **When you cannot say it, say so.** Put the id in UNSUPPORTED with the
    phenomenon (e.g. "comparative between quantities: 'more than half of'",
    "tense: 'used to'", "probability: 'credence 1/2'"). A faithful partial
    sentence is fine if NOTES says what is lost; a distorted one is not.
12. **Do not edit** the grammar (`cnl/gf/`), `cnl/atlas_english.py`,
    `cnl/packs.py`, `cnl/lexicon.py`, or other clusters' files. Ask for
    grammar in UNSUPPORTED instead.

## Grammar reference (every pattern below parses)

Sentences:
- `God exists.` `determinism is true.` `dualism is false.`
- `if A, then B.`  `A only if B.`  `A if and only if B.`  `A and B and C.`
  `either A or B.`  `either A or B or C.`
- inside a clause: `both A and B`, `it is necessary/possible that A`,
  `it is obligatory/permitted/forbidden that A`,
  `it was the case that A`, `it will be the case that A`,
  `it has always been the case that A`, `it will always be the case that A`,
  `were it the case that A, it would be the case that B`,
  `it is not the case that A` (clause negation),
  `it is physically necessary/possible that A` (laws of nature; pack NOMIC),
  `given that B, A` (B holds, and "necessary/possible/can/cannot" in A range
  only over B-worlds: relative modality, e.g. "given that the past is fixed,
  Tim cannot kill his grandfather" while "Tim can kill his grandfather"),
  `because B, A` (A because B; factive), `in virtue of the fact that B, A`,
  `it is <adjective> that A` (adjective of a proposition, e.g. "true").
- after "is such that" or "it is necessary that" also: `if A, then B`,
  `either A or B`, `either A or B or C`.
- arguments: last sentence `so, A.` or `so, if A, then B.`

Noun phrases:
- `every/some/no/not every N`, `most/many/few Ns` (plural verb),
  `both Ns`, `neither N`, `at least/at most/exactly one N`,
  `at least/at most/exactly two/three Ns`,
  `the N` (Russell: exactly one), `only Ns` (whatever VPs is an N),
  bare plural `Ns` (generic), proper names, `we`, `that N` (anaphor),
  `the statement that A`, `the successor of that N`,
  gerund act types: `lying`, `punishing some innocent person`,
  relational nouns: `every critic of Bob`, `the body of that person`,
  `some member of every society`; anaphor `that critic` (head noun).
- nouns take adjectives (`free creature`) and one relative clause:
  `creature that is free`, `object that no creature perceives`,
  or `philosopher other than Bob`, `act other than that act`.

Verb phrases:
- `exists`, `does not exist`, `perceives some object`,
  `does not perceive the one`, `is perceived by some mind`,
  `turns the trolley onto the one` (three-place),
  `knows that A`, `does not know that A`,
  `is wise`, `is not wise`, `is from Sweden` (predicate-only phrase),
  `is a philosopher`, `is not a philosopher`, `is Hesperus` (identity),
  `is identical to that person`, `is not identical to that person`,
  `is not part of the big fact` (negated copular two-place verbs work),
  `both lies and suffers`, `either lies or suffers` (VP coordination),
  `lies in order to help Bob`, `lies in order not to suffer` (purpose:
  the act happens; the aim need not succeed),
  `is more rational than Bob`, `is such that A`,
  adverb first: `punctually finishes the report`,
  `ought to help some person`, `ought not to lie`,
  `is permitted to lie`, `is forbidden to lie`, `can lie`, `cannot lie`
  (not possible).

Semantics worth knowing:
- Anaphora follows DRT. An indefinite is visible to "that N" later in its
  clause, its conjunction, the rest of an "if" sentence (donkey), and the
  scope of "every", "no" and "not every" when it sits in their restrictor.
  Under "it is necessary that", negation and "either", it is not visible
  outside.
- Write possessives as relational nouns: "their own body" becomes "the
  body of that person"; "its genes" becomes "every gene of that organism".
- Compound nouns: do not add N("mental state") when A("mental") and
  N("state") exist; write the adjective and noun. The joint parse check
  (`uv run python -m cnl.migrate parse`) rejects such clashes.
- Every predicate takes a world argument; "necessary" etc. quantify over
  accessible worlds, deontic words over ideal worlds, tense over earlier
  and later points.
- that-clauses and gerunds are terms (structured propositions, act types).
- Logic packs are switchable premises (`cnl/packs.py`): MOST (always on),
  FACTIVITY, DISTRIBUTION, TRANSPARENCY, TRUTH, FALSITY, GAPS,
  COMPREHENSION, CONJUNCTION, AGGREGATION, CONSISTENCY, T, S4, S5, D,
  SUCCESS, CENTERING, STALNAKER, ARITHMETIC, RUSSELLIAN, DEGREES, TIME,
  ACTS (a wrong act type is forbidden to all), EXPLANATION, NOMIC,
  DILEMMAS (compile-time: "ought" is relative to one of many norms, so
  "ought to A" and "ought not to A" can both hold; Williams' dilemmas),
  AGGLOMERATION (with DILEMMAS: what is required separately is required
  together). Put in PACKS
  only what the cluster's logic needs, and say why in NOTES.

## Lexicon helpers (`cnl/lexicon.py`)

- `N("agent")`, `N("person", "people")` (irregular plural)
- `A("free")` (before nouns and after "is"); `AP("from Sweden")` (only after "is")
- `PN("God")`, `PN("we", plural=True)`
- `V1("exist")`, `V1(("think", "thought", "thought"))`, `V1("want", "to be great")`
  (verb plus fixed rest), `V1have("hands")` ("has hands")
- `V2("perceive")`, `V2(("know", "knew", "known"), "of")` (with preposition),
  `add("be part of", "V2", 'v2be "part of"')` (copular two-place)
- `V3("turn", "onto")` ("turns X onto Y")
- `N2("critic")` ("critic of X"; predicate critic_of), `N2("body", pl="bodies")`
- `VS("believe")` ("believes that A")
- `Adv("freely")`, `Doc("determinism")` ("determinism is true/false")

The FOL predicate is the entry's slug: `V2("perceive")` -> `perceive(x, y, w)`.

Raw entries, when a helper does not fit: `add(name, cat, lin)`. `name`
gives the slug; `lin` is GF code using the opers in `cnl/gf/AtlasRes.gf`.
- Same surface, different sense, slug taken by another category (noun
  "act" vs verb "act"): `add("act noun", "N", 'noun (mkN "act")')`.
- Modal verb with a fixed rest: `V1modal("could", "could not", "have done otherwise")`.
- Verb with a fixed phrase before the object: `add("have a right to use the body of",
  "V2", 'v2 haveV ("a" ++ "right" ++ "to" ++ "use" ++ "the" ++ "body" ++ "of")')`.

## Cautions from the pilot

- HIDDEN premises are added to every conflict check of the cluster. A
  strong hidden premise can make a claim redundant and create spurious NEW
  conflicts. Prefer the weakest premise that closes the gap (a bridge
  conditional, not a sweeping universal).
- An atom conflict that uses an axiom from another cluster is SKIPPED until
  that cluster has a file. Do not write other clusters' axioms to unblock
  it; the integration pass re-checks everything.
- "could have done otherwise", "cannot now": tense and modal combinations
  beyond the grammar are best kept as a fixed V1 phrase (an opaque
  predicate). Say so in NOTES.

## What the check reports

- PARSE: no parse (the sentence is outside the grammar or a word is
  missing), more than one parse (rewrite to remove the ambiguity), or a
  round trip that changed the sentence.
- `X is true by form alone` / `contradicts itself`: usually an encoding
  error; sometimes a real finding (say which in NOTES).
- `atom conflict [...]: reproduced` is good. `NOT reproduced` means the
  compiled claims are consistent: either a premise is hidden (add it to
  HIDDEN) or the atom layer conflated two readings (say which in NOTES).
- `NEW conflict in FOL only` is a conflict the atoms missed: check it is
  real, then record it in NOTES.

Finish with a short report: claims written, unsupported (with the
phenomena), atom conflicts reproduced / not, new conflicts, hidden
premises, lexicon entries added.
