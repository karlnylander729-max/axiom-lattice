# Predicate engine: design

Approved in conversation, 2026-11-27.

## Intent

The engine must serve three goals:
1. A person formalizes a viewpoint from the ground up.
2. Two people (or agents) debate in Leibniz's way: the disagreement
   reduces to exact points, and the rest is calculation.
3. Reasoning is automated: for a new concept, the engine finds what
   follows from it and how it relates to the rest of the atlas, for
   humans and AI agents alike.

Today's atoms are whole sentences ("we have source freedom"), so the
logic cannot reach base notions such as "free" or "will". The engine
moves one level down: predicates and quantifiers (first-order logic).

## Decisions

- **Primitives are predicates.** Each base word of vocabulary.PRIMITIVES
  that names a property or relation becomes a predicate with an arity
  and its gloss. One sort ("thing") keeps the logic simple.
- **Atoms get definitions over primitives.** The current atlas stays as
  the top layer. An atom is a closed formula over primitives where a
  definition exists, else a 0-ary primitive marked "not yet decomposed".
  The 209 Lean definitions are the first source.
- **Competing definitions are positions.** A contested concept ("free
  will") has several definitions; none is privileged. The engine shows
  what each commits one to.
- **Core in Python with Z3** (SMT) for automatic consequence finding,
  countermodels, minimal supports (unsat cores) and equivalence. First-
  order consequence is not always decidable: every answer is "proved",
  "refuted" (with a countermodel) or "open within the bound"; never a
  guess. Lean remains the certifier for results worth certifying.
- **Agents use an MCP server** (stdio JSON-RPC, hand-written; no SDK
  dependency): define_concept, consequences, conflicts, compare_views,
  crux, explain.
- **The website stays the human front end.** It keeps the propositional
  view in the browser; atoms open down to their primitive definitions.

## Rejected

- Smaller sentence atoms: no reusable primitives, no quantifiers.
- Lean as the whole engine: it checks proofs but does not find
  consequences, and it is too steep for most users.

## Order

1. Predicate layer: logic core (AST, controlled-English surface syntax,
   rendering), Z3 bridge, primitive inventory, atom definitions.
2. Agent interface (MCP server).
3. Viewpoints and Leibniz debate on top of both.

## Left to the builder

The surface syntax details; which primitives are predicates versus
connectives or names; the search bound and timeouts.
