# MCP server for AI agents

`mcp_server.py` gives AI agents the predicate engine as MCP tools. It is a
hand-written server over stdio (JSON-RPC 2.0, one JSON message per line,
protocol version 2024-11-05). It needs no SDK.

## Register

```
claude mcp add axiom-lattice -- uv run --directory /path/to/axiom-lattice python mcp_server.py
```

Other MCP clients use the same command: `uv run --directory <repo> python mcp_server.py`.

User concepts go to `~/.cache/axiom-lattice/concepts.json`. Views go to
`views.json` in the same folder. Set `AXIOM_LATTICE_CONCEPTS` to another
file path to move both files.

## Sentences

Every tool that takes sentences accepts these forms:
- an atlas claim id, such as `LEEWAY`; the server lifts its formula to first-order logic;
- first-order syntax from `engine/logic.py`: `P(t1, ..., tn)`, `not`, `and`, `or`,
  `->`, `<->`, `forall x. A`, `exists x. A`;
- a user concept, written as `name(term)`; the server puts its definition in place.

A variable is one letter plus digits (`x`, `a2`). Any other name is a constant
(`we`, `socrates`). Inside a formula, a claim id or an atom name (`L`) stands
for its sentence. Meaning postulates that share predicates with the problem
join it as background premises.

Each tool returns a short summary, then a JSON block. Only the solver says
"proved" or "refuted". "Open" means no proof and no disproof within the time
limit.

## Tools

| Tool | What it does |
|---|---|
| `search_atlas(query)` | Finds atoms, claims and debates that contain every word of the query. |
| `primitives(query?)` | Lists primitive predicates: name, arity, template, gloss, loaded. |
| `concept_definitions(name)` | Shows the competing definitions of a contested concept, in English. |
| `define_concept(name, variable, formula, note?)` | Stores a user concept for later sentences. |
| `check(premises, goal)` | Proved, refuted or open, with minimal support or a countermodel. |
| `consequences(premises, scope?)` | Lists the atlas claims that the premises prove or refute. |
| `conflicts(sentences)` | Lists minimal subsets that cannot all be true. |
| `formalize_view(name, statements)` | Stores a view; reports its conflicts or the atlas claims it settles. |
| `compare_views(a, b)` | Debates two views: shared commitments, verdicts, cruxes. |
| `explain(id)` | Shows a claim's text, formula, first-order form, debate and depth kind. |

## Example session

1. Define a concept. An act is ultimate if no event necessitates it.

   `define_concept(name="ultimate", variable="a", formula="act(a) and not exists e. (event(e) and necessitates(e, a))")`

   The reply says: "Stored concept ultimate: a thing a is ultimate if and only
   if a is an act and it is not the case that (some thing e is such that (e is
   an event and e necessitates a))."

2. Formalize two views. The views may mix claim ids and first-order sentences.

   `formalize_view(name="libertarian", statements=["agent(we)", "forall x. forall a. (responsible(x, a) -> does(x, a) and ultimate(a))", "exists a. responsible(we, a)", "LEEWAY"])`

   `formalize_view(name="hard_determinist", statements=["agent(we)", "forall a. (act(a) -> exists e. (event(e) and necessitates(e, a)))", "forall x. forall a. (responsible(x, a) -> ultimate(a))", "not exists a. responsible(we, a)", "DETERM", "KEEPPAST", "KEEPLAWS"])`

   Each reply reports that the view is consistent. It also lists the atlas
   claims that the view proves (for example, `DETERM` proves `LUCK`).

3. Compare the views.

   `compare_views(a="libertarian", b="hard_determinist")`

   The reply finds three shared commitments and three cruxes:
   - `exists a. responsible(we, a)` (libertarian) against
     `not exists a. responsible(we, a)` (hard determinist);
   - the libertarian condition on responsibility and `exists a. responsible(we, a)`,
     against determinism about acts (hard determinist);
   - `exists a. responsible(we, a)` (libertarian) against determinism about acts
     and the hard determinist's condition on responsibility.

   Each crux is a minimal conflict. To keep its view, one side must give up
   one of its members in each crux. `LEEWAY` stays open: the hard determinist
   view neither proves nor refutes it, because `CONSEQ` is not one of its
   statements.
