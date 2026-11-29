"""Sortal meaning postulates: which kinds of thing exclude each other.

The logic is single-sorted (engine.primitives), so without these one
thing could be at once a person, an act, an event and a world, and a
countermodel could rest on such a thing. Each postulate here states a
disjointness or an argument sort that no party in the atlas denies.

Kinds deliberately left overlapping (some debate identifies them):
- mind/brain/body/animal/organism/human/person/subject: the mind-body
  and personal-identity debates.
- proposition with set (Wz: sets of worlds), kind (Aj: act types),
  sentence/statement (sententialism), world (worlds as maximal
  propositions), event (events as states of affairs), time (Prior's
  instant-propositions).
- property with set (Cy), person/agent (divine simplicity: God is his
  attributes), event (events as properties of regions), world.
- number with place (Us: structuralism), set (Frege, von Neumann),
  word/expression (term formalism), time (Aristotle: time is the number
  of motion).
- world with state (newcomb: outcomes hold at states), time (ersatz
  times), sentence/statement (linguistic ersatzism).
- event with sentence/statement (utterances and speech acts are events),
  process, state.
- place with person/agent and event (supersubstantivalism; Quine's
  regions).
"""

DEFS = {}
CONCEPTS = {}
SKIPPED = {}

POSTULATES = [
    ("persons are not events, worlds, propositions, sentences, times or numbers",
     "forall x. (person(x) -> not (event(x) or world(x) or proposition(x) or sentence(x) "
     "or statement(x) or time(x) or number(x)))",
     "a person is a being, not a happening, a whole world, a content, a string of words, "
     "a time or a count; no view in the atlas identifies them"),
    ("agents are not events, worlds, propositions, sentences, times or numbers",
     "forall x. (agent(x) -> not (event(x) or world(x) or proposition(x) or sentence(x) "
     "or statement(x) or time(x) or number(x)))",
     "an agent is a being that acts; agent causation and event causation alike keep "
     "the agent apart from the events it is involved in"),
    ("events are not worlds, times or numbers",
     "forall x. (event(x) -> not (world(x) or time(x) or number(x)))",
     "a happening is not everything that is the case, not a time and not a count"),
    ("worlds are not numbers",
     "forall x. (world(x) -> not number(x))",
     "everything that is the case is not a count or measure"),
    ("a doer is an agent",
     "forall x a. (does(x, a) -> agent(x))",
     "primitives: an agent is a being that acts, so whoever does an act is one"),
    ("things exist at worlds",
     "forall x w. (exists_at(x, w) -> world(w))",
     "exists_at(x, w) says where among the possible worlds x exists (defs_being)"),
]
