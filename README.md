# Atlas of arguments

A formal map of philosophical debates. The atlas does not choose which
starting points are true. It computes what follows from them.

- **Claims** are short statements built from defined terms. Every term
  can be opened, layer by layer, down to undefined base words.
- **Conflicts** are minimal sets of claims that cannot all be true.
- **Positions** are maximal sets of claims that can be true together.
  A position is named by the claims it gives up.

The atlas holds 105 debates, 837 claims and 538 base conflicts. It covers
the questions of the 2020 PhilPapers Survey.

## The site

Open `site/index.html` in a browser, or visit the published version.

- **Map.** Every claim is a dot. Debates group into subfields. Zoom to
  move from subfields to debates to claim text.
- **Route.** Give each claim of a debate a degree of belief (accept 90%,
  lean towards 70%, undecided 50%, lean against 30%, reject 10%, or an
  exact value). The panel shows what follows and the position reached.
  Coherence is exact: in a set of claims that cannot all be true, the
  doubts must add up to at least 100%.
- **Crux finder.** Compare two routes, or a route with a named
  position. Disagreements group into independent cruxes, weighted by
  the difference in belief.
- **Engine.** Build a new statement from atlas terms with if/then, and,
  or, not. See what it entails and rules out, with the support of each
  result, a lower bound on its probability, and numbered proof steps.
- **My view and Calculemus.** A view combines degrees of belief,
  own concepts and own statements (from base notions, with every /
  some), with a summary and a coherence check. Calculemus compares two
  views: shared ground, then each crux as a numbered calculation and
  what one side must give up to settle it.
- **Own concepts.** Define new terms from atlas terms, or add a new
  basic concept in the atlas vocabulary and link it to the atlas. The
  engine reasons with them. They stay in the browser and travel in
  shared links.

Each claim card shows an exact reading generated from the claim's
formula, so the text cannot drift from the logic. A back-translation
test (`backtranslate.py`) checks that each claim's English, read alone,
gives its formula: two independent blind readers (different models)
formalized every claim; 820 of 837 are confirmed, and the rest are
listed with reasons.

## Engine: base notions and first-order logic

`engine/` goes below the sentence atoms. About 600 base notions (free,
wills, causes, knows, ought, able, …) are predicates. Most atoms have a
definition built from them, and contested concepts (free will, person,
God, knowledge, justice, …) have competing definitions, none
privileged. Z3 decides consequences: each answer is proved, refuted
(with a countermodel) or open, never a guess. `engine/layercheck.py`
checks the first-order layer against the Lean verdicts.

`mcp_server.py` lets AI agents use the engine (see `AGENTS_MCP.md`):
search the atlas, define concepts, check inferences, find conflicts,
formalize a view, and compare two views. The comparison lists shared
commitments and each crux, Leibniz-style.

## Machine-checked layer

`lean/` is a Lean 4 package (core Lean only). It gives atoms
definitions and checks two kinds of result:

- **proven**: an axiom follows from the definitions of its terms;
- **independent**: Lean builds one model where a premise holds and one
  where it fails, so the premise is a genuine point of dispute.

`leancheck.py` translates each axiom's formula into Lean and requires
the theorem to state exactly that formula. It also requires that every
atom of a proven axiom can be true, so no proof passes vacuously.

## Run

```
uv run test_lattice.py     # all checks (needs Lean via elan, and Chrome for the site tests)
uv run joint.py            # the joint map of all debates
uv run export.py           # rebuild site/data.js
```

`ADDING_A_CLUSTER.md` describes how to add a debate.

## Status

The atlas is a first version. It has not had review by experts in each
field. Corrections are welcome.
