"""MCP server: AI agents use the predicate engine through these tools.

Hand-written MCP over stdio: JSON-RPC 2.0, one JSON message per line.
Methods: initialize, notifications/initialized, tools/list, tools/call,
ping. Protocol version 2024-11-05. No SDK.

A sentence (premise, goal, view statement) is one of:
- an atlas claim id ("LEEWAY"): the engine lifts its formula to
  first-order logic (engine.atoms.lift);
- a first-order sentence in engine.logic syntax. A 0-ary predicate that
  names a dictionary atom ("L") or a claim id becomes its first-order form. A user
  concept (define_concept) used as name(term) becomes its definition.
Meaning postulates (engine.atoms.POSTULATES) that share predicates with
the problem join it as background premises.

Every "proved" or "refuted" in the output comes from engine.solver.
Run: uv run python mcp_server.py   (an MCP client starts it; see AGENTS_MCP.md)
"""
import json
import os
import re
import sys
import time
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import depth
import joint
import render
from dictionary import ATOMS
from engine import solver
from engine.atoms import CONCEPTS, DEFS, POSTULATES, atom_formula, lift
from engine.english import english
from engine.logic import (VAR, Bin, Eq, Not, Pred, Quant, free_vars, functions_used, parse,
                          predicates_used, show, substitute)
from engine.primitives import FUNCTIONS, KINDS, LOADED_PREDICATES, PREDICATES
from explanations import EXPLANATIONS
from subfields import FIELD, TITLES

PROTOCOL = "2024-11-05"
TIMEOUT_MS = 2000  # one solver check in check, conflicts, compare_views
QUICK_MS = 400  # one solver check per candidate claim in consequences
BUDGET_S = 15  # wall-clock budget for one consequences run
CONFLICT_LIMIT = 10
NAME = re.compile(r"[a-z][a-z0-9_]*$")

CLAIMS = depth.all_axioms()
DEBATES = {}
for _c in joint.CLUSTERS:
    for _a in _c.AXIOMS:
        DEBATES.setdefault(_a.id, []).append(_c.__name__)
CLUSTER_NAMES = [c.__name__ for c in joint.CLUSTERS]

BASE_GLOSSES = {name: row[1] for name, row in PREDICATES.items()}
BASE_GLOSSES.update({name: row[1] for name, row in FUNCTIONS.items()})
BASE_GLOSSES.update({a: text.replace("{", "{{").replace("}", "}}")
                     for a, text in ATOMS.items()})


@dataclass(frozen=True, eq=False)
class Item:
    """One sentence: what the user gave, the form shown in English
    (atoms and claims lifted), and the form the solver gets (concepts expanded)."""
    label: str
    surface: object
    formula: object


POSTULATE_ITEMS = [Item(f"postulate {name}", parse(s), parse(s)) for name, s, _ in POSTULATES]


# --- store ------------------------------------------------------------------

def store_path(kind):
    """concepts.json (env AXIOM_LATTICE_CONCEPTS) and views.json beside it."""
    default = Path.home() / ".cache" / "axiom-lattice" / "concepts.json"
    concepts = Path(os.environ.get("AXIOM_LATTICE_CONCEPTS", default))
    return concepts if kind == "concepts" else concepts.with_name("views.json")


def load(kind):
    path = store_path(kind)
    return json.loads(path.read_text()) if path.exists() else {}


def save(kind, data):
    path = store_path(kind)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))


# --- sentences --------------------------------------------------------------

def map_preds(f, fn):
    """f with every atomic formula p replaced by fn(p); equations stay."""
    if isinstance(f, Pred):
        return fn(f)
    if isinstance(f, Eq):
        return f
    if isinstance(f, Not):
        return Not(map_preds(f.body, fn))
    if isinstance(f, Bin):
        return Bin(f.op, map_preds(f.left, fn), map_preds(f.right, fn))
    return Quant(f.kind, f.var, map_preds(f.body, fn))


def lift_atoms(f):
    """Put each 0-ary atom name or claim id in f in its first-order form."""
    def one(p):
        if p.args:
            return p
        if p.name in ATOMS:
            return atom_formula(p.name)
        return lift(CLAIMS[p.name].formula) if p.name in CLAIMS else p
    return map_preds(f, one)


def expand(f, concepts):
    """Put each user concept's definition in place of its applications."""
    def one(p):
        if p.name not in concepts:
            return p
        if len(p.args) != 1:
            raise ValueError(f"concept {p.name} takes 1 argument, given {len(p.args)}")
        c = concepts[p.name]
        return substitute(parse(c["expanded"]), c["variable"], p.args[0])
    return map_preds(f, one)


def resolve(text, concepts):
    """An Item for a claim id or a first-order sentence."""
    text = text.strip()
    if text in CLAIMS:
        f = lift(CLAIMS[text].formula)
        return Item(text, f, f)
    surface = lift_atoms(parse(text))
    if free_vars(surface):
        raise ValueError(f"free variable(s) {', '.join(sorted(free_vars(surface)))} in "
                         f"{text!r}: bind each with forall or exists (a name of one "
                         "letter plus digits is a variable; constants need longer names)")
    return Item(text, surface, expand(surface, concepts))


def resolve_all(texts, concepts):
    if isinstance(texts, str) or not all(isinstance(t, str) for t in texts):
        raise ValueError("give a list of sentences (strings)")
    return [resolve(t, concepts) for t in texts]


def signature_notes(formulas):
    """Raise on arity errors; return notes on predicates and functions that
    are not primitives."""
    used = {}
    for f in formulas:
        for name, arity in predicates_used(f).items():
            if used.setdefault(name, arity) != arity:
                raise ValueError(f"{name} used with arity {used[name]} and {arity}")
    for name, arity in used.items():
        if name in ATOMS and arity:
            raise ValueError(f"{name} is an atlas atom (a whole sentence); it takes no arguments")
        if name in PREDICATES and PREDICATES[name][0] != arity:
            raise ValueError(f"{name} takes {PREDICATES[name][0]} argument(s), given {arity}")
    unknown = sorted(n for n in used if n not in PREDICATES and n not in ATOMS)
    notes = [f"not primitive predicates, so treated as new undefined ones: {', '.join(unknown)}"]
    return (notes if unknown else []) + function_notes(formulas)


def function_notes(formulas):
    """Raise on function arity errors; note functions that are not in FUNCTIONS."""
    used = {}
    for f in formulas:
        for name, arity in functions_used(f).items():
            if used.setdefault(name, arity) != arity:
                raise ValueError(f"function {name} used with arity {used[name]} and {arity}")
            if name in FUNCTIONS and FUNCTIONS[name][0] != arity:
                raise ValueError(f"function {name} takes {FUNCTIONS[name][0]} argument(s), "
                                 f"given {arity}")
    unknown = sorted(n for n in used if n not in FUNCTIONS)
    if not unknown:
        return []
    return [f"not primitive functions, so treated as new undefined ones: {', '.join(unknown)}"]


def symbols(f):
    """Predicate and function names in f (the two never share a name)."""
    return set(predicates_used(f)) | set(functions_used(f))


def preds_of(formulas):
    return set().union(*(symbols(f) for f in formulas)) if formulas else set()


def background(formulas):
    """Meaning postulates linked to the formulas by shared predicates or functions (closed)."""
    preds, chosen = preds_of(formulas), []
    rest = [(p, symbols(p.formula)) for p in POSTULATE_ITEMS]
    grew = True
    while grew:
        hits = [(p, used) for p, used in rest if used & preds]
        rest = [(p, used) for p, used in rest if not used & preds]
        for p, used in hits:
            chosen.append(p)
            preds |= used
        grew = bool(hits)
    return chosen


def glosses(concepts):
    return {**BASE_GLOSSES, **{n: "{0} is " + n.replace("_", " ") for n in concepts}}


def describe(item, gl):
    return {"input": item.label, "formula": show(item.surface),
            "english": english(item.surface, gl)}


def pick(formulas, pool):
    """The pool items whose formula objects the solver returned."""
    by_id = {id(i.formula): i for i in pool}
    return [by_id[id(f)] for f in formulas]


# --- atlas tools ------------------------------------------------------------

def matches(words, *texts):
    hay = " ".join(texts).lower()
    return all(w in hay for w in words)


def tool_search_atlas(args):
    words = args["query"].lower().split()
    if not words:
        raise ValueError("give at least one word to search for")
    atoms = [{"atom": a, "text": t} for a, t in ATOMS.items() if matches(words, a, t)]
    claims = [{"id": i, "claim": a.claim, "debates": DEBATES.get(i, [])}
              for i, a in CLAIMS.items() if matches(words, i, a.claim)]
    debates = [{"debate": c, "title": TITLES.get(c, c), "question": EXPLANATIONS.get(c, ("",))[0]}
               for c in CLUSTER_NAMES
               if matches(words, c, TITLES.get(c, ""), EXPLANATIONS.get(c, ("",))[0])]
    cap = 25
    summary = (f"{len(atoms)} atoms, {len(claims)} claims and {len(debates)} debates match "
               f"{args['query']!r} (at most {cap} of each are shown). Use explain on a claim id "
               "or an atom for details; use a claim id directly as a sentence in other tools.")
    return summary, {"atoms": atoms[:cap], "claims": claims[:cap], "debates": debates[:cap]}


def tool_primitives(args):
    words = (args.get("query") or "").lower().split()
    rows = [{"name": n, "arity": ar, "template": t, "gloss": g, "loaded": n in LOADED_PREDICATES,
             "kind": n in KINDS}
            for n, (ar, t, g, _) in PREDICATES.items() if matches(words, n, t, g)]
    funcs = [{"name": n, "arity": ar, "template": t, "gloss": g}
             for n, (ar, t, g) in FUNCTIONS.items() if matches(words, n, t, g)]
    summary = (f"{len(rows)} of {len(PREDICATES)} primitive predicates and {len(funcs)} of "
               f"{len(FUNCTIONS)} functions match. A term is a variable (x, y2), a constant "
               "(we, god) or a function term (godel_sentence(s)); t1 = t2 and t1 != t2 are "
               "built in. 'loaded' marks a word whose meaning "
               "the atlas disputes. 'kind' marks a unary predicate that sorts things "
               "(person, act, world, ...).")
    return summary, {"predicates": rows, "functions": funcs}


def tool_explain(args):
    key = args["id"].strip()
    if key in CLAIMS:
        return explain_claim(key)
    if key in ATOMS:
        return explain_atom(key)
    raise ValueError(f"{key!r} is not an atlas claim id or atom; try search_atlas")


def explain_claim(key):
    a, gl = CLAIMS[key], glosses({})
    f = lift(a.formula)
    kind, detail = depth.AXIOM_KIND[key]
    debates = [{"debate": c, "title": TITLES.get(c, c), "subfield": FIELD.get(c, "")}
               for c in DEBATES.get(key, [])]
    atoms = sorted(render.atoms_in(render.parse(a.formula)))
    data = {"id": key, "claim": a.claim, "formula": a.formula,
            "first_order": show(f), "english": english(f, gl),
            "atoms": [{"atom": x, "text": ATOMS[x], "defined": x in DEFS} for x in atoms],
            "debates": debates, "depth": {"kind": kind, "detail": detail}}
    undefined = [x for x in atoms if x not in DEFS]
    summary = (f"{key}: {a.claim} Depth kind: {kind}. "
               + (f"Atoms without a primitive definition yet: {', '.join(undefined)}."
                  if undefined else "Every atom has a primitive definition."))
    return summary, data


def explain_atom(key):
    users = sorted(i for i, a in CLAIMS.items()
                   if key in render.atoms_in(render.parse(a.formula)))
    data = {"atom": key, "text": ATOMS[key], "defined": key in DEFS, "claims": users}
    if key in DEFS:
        f = atom_formula(key)
        data.update(first_order=show(f), english=english(f, glosses({})))
    summary = f"Atom {key}: {ATOMS[key]}. It appears in {len(users)} atlas claims."
    return summary, data


def tool_concept_definitions(args):
    name = args["name"].strip().lower().replace(" ", "_")
    gl, user = glosses(load("concepts")), load("concepts")
    rows = [{"label": label, "variable": v, "formula": f, "english": english(parse(f), gl)}
            for label, v, f in CONCEPTS.get(name, [])]
    if name in user:
        c = user[name]
        rows.append({"label": "user concept", "variable": c["variable"], "formula": c["formula"],
                     "english": english(parse(c["formula"]), gl), "note": c.get("note", "")})
    if not rows:
        known = sorted(set(CONCEPTS) | set(user))
        return (f"No definitions of {name!r}. Known concepts: {len(known)}.",
                {"concept": name, "definitions": [], "known_concepts": known})
    summary = (f"{len(rows)} definition(s) of {name}. None is privileged: each is a position, "
               "and each commits one to different consequences.")
    return summary, {"concept": name, "definitions": rows}


# --- user concepts ----------------------------------------------------------

def concept_problems(name, variable):
    if not NAME.match(name) or VAR.match(name) or name in ("not", "and", "or", "forall", "exists"):
        return f"{name!r} is not a usable name: use snake_case of two letters or more"
    if name in PREDICATES or name in FUNCTIONS or name in ATOMS or name in CLAIMS:
        return f"{name!r} is already a primitive, function, atom or claim id; choose another name"
    if not VAR.match(variable):
        return f"{variable!r} is not a variable (x, y, z1, ...)"
    return None


def tool_define_concept(args):
    name, variable = args["name"].strip(), args["variable"].strip()
    problem = concept_problems(name, variable)
    if problem:
        raise ValueError(problem)
    user = load("concepts")
    f = lift_atoms(parse(args["formula"]))
    if name in predicates_used(f):
        raise ValueError(f"{name} cannot appear in its own definition")
    if free_vars(f) != {variable}:
        raise ValueError(f"the formula must have exactly one free variable, {variable}; "
                         f"it has {sorted(free_vars(f)) or 'none'}")
    expanded = expand(f, user)
    notes = signature_notes([expanded])
    user[name] = {"variable": variable, "formula": args["formula"], "expanded": show(expanded),
                  "note": args.get("note", "")}
    save("concepts", user)
    text = english(f, glosses(user))
    summary = (f"Stored concept {name}: a thing {variable} is {name.replace('_', ' ')} if and "
               f"only if {text}. Use it as {name}(term) in later sentences.")
    return summary, {"concept": name, "variable": variable, "formula": args["formula"],
                     "expanded": show(expanded), "english": text, "notes": notes,
                     "store": str(store_path("concepts"))}


# --- solver tools -----------------------------------------------------------

def tool_check(args):
    user = load("concepts")
    premises = resolve_all(args["premises"], user)
    goal = resolve(args["goal"], user)
    notes = signature_notes([i.formula for i in premises + [goal]])
    pool = premises + background([i.formula for i in premises + [goal]])
    r = solver.prove([i.formula for i in pool], goal.formula, TIMEOUT_MS)
    gl = glosses(user)
    data = {"status": r.status, "goal": describe(goal, gl),
            "support": [describe(i, gl) for i in pick(r.support, pool)],
            "countermodel": str(r.countermodel).splitlines() if r.countermodel else None,
            "notes": notes + r.notes}
    return check_summary(r, len(data["support"])), data


def check_summary(r, n_support):
    if r.status == "proved":
        return f"Proved: the goal follows from {n_support} sentence(s) (listed in support)."
    if r.status == "refuted":
        return (f"Refuted: {n_support} sentence(s) (listed in support) prove that the goal "
                "is false.")
    if r.countermodel:
        return ("Open: the premises do not prove the goal. The countermodel is a finite "
                "situation where every premise is true and the goal is false.")
    return "Open: the solver found no proof and no disproof within the time limit."


def tool_conflicts(args):
    user = load("concepts")
    items = resolve_all(args["sentences"], user)
    notes = signature_notes([i.formula for i in items])
    pool = items + background([i.formula for i in items])
    found = solver.minimal_conflicts([i.formula for i in pool], CONFLICT_LIMIT, TIMEOUT_MS)
    gl = glosses(user)
    rows = [[describe(i, gl) for i in pick(c, pool)] for c in found]
    if rows:
        summary = (f"{len(rows)} minimal conflicting subset(s): the sentences of each cannot "
                   "all be true, and every proper part of it can.")
    else:
        ok = solver.consistent([i.formula for i in pool], TIMEOUT_MS)[0]
        summary = "No minimal conflict found within the time limit. " + consistency_phrase(ok)
    return summary, {"conflicts": rows, "limit": CONFLICT_LIMIT, "notes": notes}


def consistency_phrase(ok):
    return {True: "The solver found a model: the sentences can all be true together.",
            False: "The solver shows the sentences are inconsistent.",
            None: "The solver could not decide consistency within the time limit."}[ok]


@cache
def lifted_claim(cid):
    f = lift(CLAIMS[cid].formula)
    return f, frozenset(symbols(f))


def candidate_claims(items, scope):
    """Atlas claim ids to test: the scope's debates, or claims sharing predicates."""
    skip = {i.label for i in items}
    if scope:
        bad = [s for s in scope if s not in CLUSTER_NAMES]
        if bad:
            raise ValueError(f"unknown debate(s) {bad}; search_atlas lists debate names")
        ids = [a.id for c in joint.CLUSTERS if c.__name__ in scope for a in c.AXIOMS]
        return [i for i in dict.fromkeys(ids) if i not in skip]
    preds = preds_of([i.formula for i in items])
    shared = {cid: len(lifted_claim(cid)[1] & preds) for cid in CLAIMS if cid not in skip}
    return sorted((c for c, n in shared.items() if n), key=lambda c: -shared[c])


def settle(pool, cids, gl):
    """Prove each candidate claim from pool until the budget ends."""
    stop, done, rows = time.monotonic() + BUDGET_S, 0, []
    formulas = [i.formula for i in pool]
    for cid in cids:
        if time.monotonic() > stop:
            break
        r = solver.prove(formulas, lifted_claim(cid)[0], QUICK_MS)
        done += 1
        if r.status != "open":
            rows.append({"id": cid, "claim": CLAIMS[cid].claim, "status": r.status,
                         "support": [describe(i, gl) for i in pick(r.support, pool)]})
    return rows, done


def claim_consequences(items, scope, user):
    """(summary, data) for what items settle among atlas claims."""
    gl = glosses(user)
    pool = items + background([i.formula for i in items])
    ok, core = solver.consistent([i.formula for i in pool], TIMEOUT_MS)
    if ok is False:
        rows = [describe(i, gl) for i in pick(core, pool)]
        return ("The sentences are inconsistent, so they prove every claim. Fix this "
                "conflict first.", {"consistent": False, "conflict": rows})
    cids = candidate_claims(items, scope)
    rows, done = settle(pool, cids, gl)
    proved = sum(r["status"] == "proved" for r in rows)
    summary = (f"Checked {done} of {len(cids)} candidate atlas claims "
               f"({QUICK_MS} ms per check, {BUDGET_S} s budget): {proved} proved, "
               f"{len(rows) - proved} refuted, {done - len(rows)} open"
               + (f", {len(cids) - done} not checked." if done < len(cids) else "."))
    return summary, {"consistent": ok, "candidates": len(cids), "checked": done,
                     "open": done - len(rows), "settled": rows}


def tool_consequences(args):
    user = load("concepts")
    items = resolve_all(args["premises"], user)
    notes = signature_notes([i.formula for i in items])
    summary, data = claim_consequences(items, args.get("scope") or [], user)
    data["notes"] = notes
    return summary, data


# --- views ------------------------------------------------------------------

def tool_formalize_view(args):
    name, user = args["name"].strip(), load("concepts")
    if not name:
        raise ValueError("give the view a name")
    items = resolve_all(args["statements"], user)
    notes = signature_notes([i.formula for i in items])
    views = load("views")
    views[name] = {"statements": [i.label for i in items]}
    save("views", views)
    summary, data = claim_consequences(items, [], user)
    if data["consistent"] is False:
        pool = items + background([i.formula for i in items])
        found = solver.minimal_conflicts([i.formula for i in pool], CONFLICT_LIMIT, TIMEOUT_MS)
        data["conflicts"] = [[describe(i, glosses(user)) for i in pick(c, pool)] for c in found]
        del data["conflict"]
        summary = f"Stored view {name!r}. It is inconsistent: see the minimal conflicts."
    else:
        summary = f"Stored view {name!r} ({len(items)} statements). " + summary
    data.update(view=name, statements=[describe(i, glosses(user)) for i in items], notes=notes)
    return summary, data


def view_items(name, user):
    views = load("views")
    if name not in views:
        raise ValueError(f"no view named {name!r}; stored views: {sorted(views)}")
    return resolve_all(views[name]["statements"], user)


def judge(items, others, gl):
    """How the other view (with postulates) judges each sentence of one view."""
    pool = others + background([i.formula for i in items + others])
    formulas, out = [i.formula for i in pool], {"proved": [], "refuted": [], "open": []}
    for item in items:
        r = solver.prove(formulas, item.formula, TIMEOUT_MS)
        row = describe(item, gl)
        row["support"] = [describe(i, gl) for i in pick(r.support, pool)]
        out[r.status].append(row)
    return out


def origins(a, b):
    """Union of two views without repeats, and where each label comes from."""
    labels_b = {i.label for i in b}
    labels_a = {i.label for i in a}
    union = a + [i for i in b if i.label not in labels_a]
    side = {i.label: ("both" if i.label in labels_b else "a") for i in a}
    side.update({i.label: "b" for i in b if i.label not in labels_a})
    return union, side


def cruxes(a, b, gl):
    """Minimal conflicts of the union; a crux needs members from each side."""
    union, side = origins(a, b)
    pool = union + background([i.formula for i in union])
    found = solver.minimal_conflicts([i.formula for i in pool], CONFLICT_LIMIT, TIMEOUT_MS)
    rows = []
    for c in found:
        members = [{**describe(i, gl), "from": side.get(i.label, "postulate")}
                   for i in pick(c, pool)]
        froms = {m["from"] for m in members}
        kind = "crux" if {"a", "b"} <= froms else (
            "internal to a" if "b" not in froms else "internal to b")
        rows.append({"kind": kind, "members": members})
    return rows


def judged(name, other, verdicts):
    n = {k: len(v) for k, v in verdicts.items()}
    return (f"Of the {sum(n.values())} sentences of view {name}, view {other} proves "
            f"{n['proved']}, refutes {n['refuted']} and leaves {n['open']} open.")


def tool_compare_views(args):
    user = load("concepts")
    gl = glosses(user)
    a, b = view_items(args["a"], user), view_items(args["b"], user)
    signature_notes([i.formula for i in a + b])
    a_by_b, b_by_a = judge(a, b, gl), judge(b, a, gl)
    shared = sorted({r["input"] for r in a_by_b["proved"]} | {r["input"] for r in b_by_a["proved"]})
    rows = cruxes(a, b, gl)
    n_crux = sum(r["kind"] == "crux" for r in rows)
    summary = (f"{len(shared)} shared commitment(s). {judged(args['a'], args['b'], a_by_b)} "
               f"{judged(args['b'], args['a'], b_by_a)} {n_crux} crux(es): each is a minimal "
               "conflict with members from both views, so one side must give up one of its "
               "members there.")
    data = {"a": args["a"], "b": args["b"], "shared": shared,
            "a_judged_by_b": a_by_b, "b_judged_by_a": b_by_a, "conflicts": rows}
    return summary, data


# --- MCP --------------------------------------------------------------------

def _schema(props, required):
    return {"type": "object", "properties": props, "required": required}


STR = {"type": "string"}
LIST = {"type": "array", "items": {"type": "string"}}
SENTENCES = ("Each sentence is an atlas claim id (e.g. LEEWAY), or first-order syntax: "
             "P(t1, ..., tn), not, and, or, ->, <->, forall x. A, exists x. A; variables "
             "are one letter plus digits, other names are constants. Inside a formula, "
             "a claim id or an atom name (e.g. L) stands for its sentence. User concepts "
             "work as name(term).")

TOOLS = {
    "search_atlas": (tool_search_atlas, "Find atlas atoms, claims and debates whose text "
                     "contains every word of the query.", _schema({"query": STR}, ["query"])),
    "primitives": (tool_primitives, "List primitive predicates (name, arity, English "
                   "template, gloss, loaded). Optional query filters by words.",
                   _schema({"query": STR}, [])),
    "concept_definitions": (tool_concept_definitions, "Show the competing definitions of a "
                            "contested concept (e.g. free will), in formula and English.",
                            _schema({"name": STR}, ["name"])),
    "define_concept": (tool_define_concept, "Store a user concept: name(variable) holds iff "
                       "formula. The formula may have only that one free variable. "
                       "Later sentences may use name(term).",
                       _schema({"name": STR, "variable": STR, "formula": STR, "note": STR},
                               ["name", "variable", "formula"])),
    "check": (tool_check, "Does the goal follow from the premises? Answers proved, refuted "
              "(with minimal support) or open (with a countermodel when one is found). "
              + SENTENCES, _schema({"premises": LIST, "goal": STR}, ["premises", "goal"])),
    "consequences": (tool_consequences, "Which atlas claims the premises prove or refute. "
                     "Default scope: claims that share predicates with the premises; or give "
                     "debate names. " + SENTENCES,
                     _schema({"premises": LIST, "scope": LIST}, ["premises"])),
    "conflicts": (tool_conflicts, "Minimal subsets of the sentences that cannot all be true. "
                  + SENTENCES, _schema({"sentences": LIST}, ["sentences"])),
    "formalize_view": (tool_formalize_view, "Store a named viewpoint (a list of sentences); "
                       "report its consistency or conflicts and the atlas claims it settles. "
                       + SENTENCES, _schema({"name": STR, "statements": LIST},
                                            ["name", "statements"])),
    "compare_views": (tool_compare_views, "Debate two stored views: shared commitments, what "
                      "each refutes or leaves open in the other, and the cruxes (minimal "
                      "conflicts of their union, with each member's side).",
                      _schema({"a": STR, "b": STR}, ["a", "b"])),
    "explain": (tool_explain, "Explain an atlas claim id (or atom): text, formula, "
                "first-order form in English, debate and depth kind.",
                _schema({"id": STR}, ["id"])),
}


def call_tool(params):
    name, args = params.get("name"), params.get("arguments") or {}
    if name not in TOOLS:
        return None
    try:
        summary, data = TOOLS[name][0](args)
    except KeyError as e:
        return text_result(f"Missing argument {e}.", True)
    except Exception as e:  # report every tool failure to the client; never die
        return text_result(f"Error: {e}", True)
    body = json.dumps(data, indent=1, ensure_ascii=False)
    return text_result(f"{summary}\n\n```json\n{body}\n```", False)


def text_result(text, is_error):
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def initialize(_params):
    return {"protocolVersion": PROTOCOL, "capabilities": {"tools": {}},
            "serverInfo": {"name": "axiom-lattice", "version": "0.1.0"},
            "instructions": "Formal philosophy atlas over first-order logic. Start with "
                            "search_atlas or primitives. " + SENTENCES}


def list_tools(_params):
    return {"tools": [{"name": n, "description": d, "inputSchema": s}
                      for n, (_, d, s) in TOOLS.items()]}


METHODS = {"initialize": initialize, "ping": lambda _p: {}, "tools/list": list_tools,
           "tools/call": call_tool}


def handle(msg):
    """The reply to one message, or None for a notification."""
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
        return error(None, -32600, "invalid request")
    if "id" not in msg:
        return None
    method, mid = msg.get("method"), msg["id"]
    if method not in METHODS:
        return error(mid, -32601, f"method not found: {method}")
    result = METHODS[method](msg.get("params") or {})
    if result is None:
        return error(mid, -32602, f"unknown tool: {(msg.get('params') or {}).get('name')}")
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def error(mid, code, message):
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}


def main():
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            reply = handle(json.loads(line))
        except json.JSONDecodeError:
            reply = error(None, -32700, "parse error")
        if reply is not None:
            sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
