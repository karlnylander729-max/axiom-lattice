"""Engine tests. Run: uv run test_lattice.py"""
import re
from lattice import Axiom, commitments, conflicts, models, positions

ATOMS = ["p", "q"]
TRIAD = [
    Axiom("A", "p", "p", lambda w: w["p"]),
    Axiom("B", "q", "q", lambda w: w["q"]),
    Axiom("C", "not both", "¬(p ∧ q)", lambda w: not (w["p"] and w["q"])),
]


def test_triad_has_one_conflict():
    assert conflicts(TRIAD, ATOMS) == [frozenset("ABC")]


def test_triad_has_three_positions():
    found = positions(TRIAD, ATOMS)
    assert set(found) == {frozenset("AB"), frozenset("AC"), frozenset("BC")}


def test_consistent_set_has_no_conflicts():
    assert conflicts(TRIAD[:2], ATOMS) == []


def test_commitments_mark_forced_and_open_atoms():
    assert commitments(TRIAD[:1], ATOMS) == {"p": True, "q": None}
    assert commitments([TRIAD[0], TRIAD[2]], ATOMS) == {"p": True, "q": False}


def test_empty_set_is_consistent():
    assert len(models([], ATOMS)) == 4


def joint_equals_brute_force(modules):
    from lattice import joint_conflicts
    axioms = list(dict.fromkeys(a for m in modules for a in m.AXIOMS))
    atoms = list(dict.fromkeys(a for m in modules for a in m.ATOMS))
    clusters = [(list(m.ATOMS), m.AXIOMS) for m in modules]
    return set(joint_conflicts(clusters)) == set(conflicts(axioms, atoms))


def test_joint_matches_brute_force():
    import freewill
    import mind
    assert joint_equals_brute_force([freewill, mind])


def test_joint_matches_brute_force_three_clusters():
    import freewill
    import laws
    import time_fatalism
    assert joint_equals_brute_force([freewill, laws, time_fatalism])


def test_hitting_sets_are_minimal():
    from lattice import hitting_sets
    found = hitting_sets([frozenset("ab"), frozenset("bc")])
    assert set(found) == {frozenset("b"), frozenset("ac")}


def test_dictionary_has_no_duplicate_keys():
    """A repeated key in a dict literal silently overrides the first one."""
    import ast
    from pathlib import Path
    tree = ast.parse(Path("dictionary.py").read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
            assert len(keys) == len(set(keys)), {k for k in keys if keys.count(k) > 1}


def test_dictionary_is_tight():
    """Every term is used by some atom, axiom or other term; every atom is used by
    some cluster."""
    import dictionary
    import joint
    texts = [v.lower() for v in dictionary.ATOMS.values()]
    texts += [a.claim.lower() for c in joint.CLUSTERS for a in c.AXIOMS]
    defs = {t: e[0].lower() for t, e in dictionary.TERMS.items()}
    unused = [t for t in dictionary.TERMS if not any(t.lower() in x for x in texts)
              and not any(t.lower() in d for u, d in defs.items() if u != t)]
    assert not unused, unused
    used = {a for c in joint.CLUSTERS for a in c.ATOMS}
    assert used == set(dictionary.ATOMS)


def test_vocabulary_closed():
    """Every word in an atom text or term definition is covered, and no term
    definition is circular."""
    import dictionary
    import vocabulary
    texts = list(dictionary.ATOMS.values()) + [e[0] for e in dictionary.TERMS.values()]
    missing = {w for t in texts for w in vocabulary.uncovered(t)}
    assert not missing, sorted(missing)
    assert not vocabulary.cycles(), sorted(vocabulary.cycles())


def test_formal_pointers_exist():
    """Every term's Lean pointer names something defined in that file."""
    from pathlib import Path
    import dictionary
    for term in dictionary.TERMS:
        pointer = dictionary.formal(term)
        if pointer:
            path, name = (p.strip() for p in pointer.split(":"))
            assert name.split(".")[-1] in Path(path).read_text(), (term, pointer)


def test_formula_text_matches_logic():
    """Each formula string, parsed, agrees with its axiom's code in every world."""
    from itertools import product
    import joint
    import render
    for c in joint.CLUSTERS:
        atoms = list(c.ATOMS)
        for a in c.AXIOMS:
            tree = render.parse(a.formula)
            assert render.atoms_in(tree) <= set(atoms), (c.__name__, a.id)
            for vals in product([True, False], repeat=len(atoms)):
                w = dict(zip(atoms, vals))
                assert render.evaluate(tree, w) == a.holds(w), (c.__name__, a.id, w)


def test_depth_complete():
    """Every atom has a depth status and every axiom a kind, consistent with
    its proof field; every 'defined' pointer names a real Lean def."""
    import depth
    assert depth.problems() == [], depth.problems()


def test_lean_proofs_pass():
    """Every ✓ axiom points at a Lean file that must type-check cleanly."""
    import subprocess
    from pathlib import Path
    import joint
    import leancheck
    assert not leancheck.build()
    files = {a.proof.split(":")[0] for c in joint.CLUSTERS for a in c.AXIOMS if a.proof}
    lake = Path.home() / ".elan/bin/lake"
    for f in files:
        run = subprocess.run([str(lake), "env", "lean", Path(f).name], cwd="lean",
                             capture_output=True, text=True)
        assert run.returncode == 0 and not run.stdout.strip(), run.stdout
        assert "sorry" not in Path(f).read_text()
    roots = set(re.search(r"roots = \[(.*)\]", Path("lean/lakefile.toml").read_text()).group(1)
                .replace('"', "").replace(" ", "").split(","))
    assert roots == {p.stem for p in Path("lean").glob("*.lean")}, "update lean/lakefile.toml roots"


def test_formula_checked_proofs():
    """Every proof in the NS.ID convention proves exactly the engine's formula."""
    import depth
    import leancheck
    assert not leancheck.check(list(depth.all_axioms().values()))


def displayed_texts():
    """Every text the atlas shows: atom texts, term definitions, primitive glosses,
    axiom claims and the idea part of every position label."""
    import dictionary
    import hub
    import joint
    import report
    import vocabulary
    texts = list(dictionary.ATOMS.values()) + [e[0] for e in dictionary.TERMS.values()]
    texts += list(vocabulary.PRIMITIVES.values())
    texts += [a.claim for c in joint.CLUSTERS for a in c.AXIOMS] + [hub.NATONLY.claim]
    for c in joint.CLUSTERS:
        for d in (getattr(c, "LABELS", {}), getattr(c, "MODIFIERS", {})):
            texts += [report.split_label(v)[0] for v in d.values()]
    import depth
    texts += [detail for _, detail in depth.ATOM_STATUS.values() if not detail.startswith("lean/")]
    texts += [note for _, note in depth.AXIOM_KIND.values() if note]
    import explanations
    texts += [q + " " + s for q, s in explanations.EXPLANATIONS.values()]
    return texts


def banned_hits(texts):
    import vocabulary
    return sorted({(w, t) for t in texts for w in vocabulary.WORD.findall(t.lower())
                   if set(vocabulary.lemmas(w)) & vocabulary.BANNED.keys()})


def test_no_banned_words():
    """No banned near-synonym (or an inflection of it) appears in displayed text."""
    import vocabulary
    assert banned_hits(["Weakness of will occurs.", "a mistake"]), "check is blind"
    assert not set(vocabulary.BANNED) & set(vocabulary.PRIMITIVES)
    hits = banned_hits(displayed_texts())
    assert not hits, hits


def test_every_debate_has_a_subfield_and_title():
    import joint
    from subfields import FIELD, TITLES
    names = {c.__name__ for c in joint.CLUSTERS}
    assert names == set(FIELD), (names - set(FIELD), set(FIELD) - names)
    assert names == set(TITLES), (names - set(TITLES), set(TITLES) - names)
    from explanations import EXPLANATIONS
    assert names == set(EXPLANATIONS)


def test_segments_keep_text_and_link_terms():
    """Telescope links: joining the pieces gives the text back, and every
    term in a text becomes a link."""
    import dictionary
    from vocabulary import segments
    texts = [a.claim for c in __import__("joint").CLUSTERS for a in c.AXIOMS]
    texts += list(dictionary.ATOMS.values()) + [e[0] for e in dictionary.TERMS.values()]
    for t in texts:
        segs = segments(t)
        assert "".join(s if isinstance(s, str) else s[0] for s in segs) == t, t
    linked = [s[2] for s in segments("Some composite objects exist.") if not isinstance(s, str)]
    assert linked == ["composite objects"], linked


def test_variant_conflicts_reduce_to_their_base():
    """{Z: q, W: q → p, Y: ¬p} is a variant of {X: p, Y: ¬p}; {V: r, Y} is not."""
    from twins import bases
    ax = {a.id: a for a in [
        Axiom("X", "p", "p", lambda w: w["p"]),
        Axiom("Y", "not p", "¬p", lambda w: not w["p"]),
        Axiom("Z", "q", "q", lambda w: w["q"]),
        Axiom("W", "q gives p", "q → p", lambda w: not w["q"] or w["p"]),
        Axiom("V", "r", "r", lambda w: w["r"]),
    ]}
    found = [frozenset("XY"), frozenset("ZWY"), frozenset("VY")]
    assert bases(found, ax) == [[], [0], []]


def test_claims_read_as_their_formulas():
    """Every claim's English, read alone, gives its formula, except reviewed cases."""
    import backtranslate
    assert not backtranslate.unexplained(), backtranslate.unexplained()


def test_site_data_current():
    """site/data.js matches the atlas. Regenerate with: uv run export.py"""
    import json
    import export
    current = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])
    assert current == json.loads(json.dumps(export.build())), "run: uv run export.py"


def test_site_logic():
    """Runs site/test.html in headless Chrome; the page prints ok or the failures."""
    import subprocess
    from pathlib import Path
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    page = (Path(__file__).parent / "site" / "test.html").resolve().as_uri()
    dom = subprocess.run([chrome, "--headless=new", "--dump-dom", page],
                         capture_output=True, text=True, timeout=60).stdout
    assert '<pre id="out">ok</pre>' in dom, dom[:2000]


FOL_SAMPLES = [
    "forall x. (free(x) -> wills(x))",
    "exists y. causes(y, x) or not p and q -> r <-> s",
    "a -> b -> c",
    "(a -> b) -> c",
    "not (forall x. P(x)) and (exists x y. R(x, y)) or wills(the_actual_world)",
]


def test_fol_parse_round_trip_and_precedence():
    from engine.logic import Bin, Not, Pred, parse, show
    for text in FOL_SAMPLES:
        f = parse(text)
        assert parse(show(f)) == f, text
    p, q, r = Pred("p"), Pred("q"), Pred("r")
    assert parse("not p and q or r") == Bin("or", Bin("and", Not(p), q), r)
    assert parse("p -> q -> r") == Bin("->", p, Bin("->", q, r))
    assert parse("p or q <-> r") == Bin("<->", Bin("or", p, q), r)
    assert parse("∀x. ¬P(x) ∧ Q(x)") == parse("forall x. (not P(x) and Q(x))")


def test_fol_checks_and_substitution():
    from engine.logic import Var, check, parse, predicates_used, substitute
    sig = {"causes": 2, "free": 1}
    assert check(parse("forall x. exists y. causes(y, x)"), sig) == []
    found = check(parse("causes(x) and wills(we)"), sig)
    assert found == ["causes takes 2 argument(s), given 1",
                     "unknown predicate wills", "free variable x"], found
    assert predicates_used(parse("forall x. (free(x) -> p)")) == {"free": 1, "p": 0}
    moved = substitute(parse("exists y. causes(y, x)"), "x", Var("y"))
    assert moved == parse("exists y1. causes(y1, y)")


def test_fol_english():
    from engine.english import english
    from engine.logic import parse
    glosses = {"free": "{0} is free", "causes": "{0} causes {1}"}
    text = english(parse("forall x. (free(x) -> exists y. causes(y, x))"), glosses)
    assert text == ("every thing x is such that if x is free, then "
                    "(some thing y is such that y causes x)"), text


def test_fol_syllogism_proved_with_both_premises():
    from engine.solver import prove
    premises = ["forall x. (human(x) -> mortal(x))", "human(socrates)", "wise(plato)"]
    r = prove(premises, "mortal(socrates)")
    assert r.status == "proved" and r.support == tuple(premises[:2]), r


def test_fol_non_consequence_is_open_with_countermodel():
    from engine.logic import parse
    from engine.solver import prove
    premises = ["forall x. (human(x) -> mortal(x))", "mortal(socrates)"]
    r = prove(premises, "human(socrates)")
    assert r.status == "open" and r.countermodel is not None, r
    assert not r.countermodel.satisfies(parse("human(socrates)"))
    assert all(r.countermodel.satisfies(parse(p)) for p in premises)


def test_fol_minimal_conflicts():
    from engine.solver import consistent, minimal_conflicts
    s = ["forall x. (free(x) -> uncaused(x))", "free(we)",
         "forall x. exists y. causes(y, x)", "forall x. (uncaused(x) <-> not exists y. causes(y, x))",
         "p"]
    assert consistent(s)[0] is False
    assert minimal_conflicts(s) == [tuple(s[:4])]
    assert consistent(s[1:])[0] is True


def test_fol_quantifier_facts():
    from engine.solver import equivalent, prove
    assert equivalent("forall x. (P(x) and Q(x))", "forall x. P(x) and forall x. Q(x)").status == "proved"
    assert equivalent("forall x. (P(x) or Q(x))", "forall x. P(x) or forall x. Q(x)").status == "open"
    assert prove(["exists x. forall y. L(x, y)"], "forall y. exists x. L(x, y)").status == "proved"
    assert prove(["forall y. exists x. L(x, y)"], "exists x. forall y. L(x, y)").countermodel
    assert prove([], "not exists x. forall y. (S(x, y) <-> not S(y, y))").status == "proved"
    assert prove(["forall x. P(x)"], "not P(god)").status == "refuted"


def _mcp_session(calls):
    """Run the MCP server on initialize, tools/list and the tool calls; return replies by id."""
    import json, os, subprocess, sys, tempfile
    from pathlib import Path
    msgs = [{"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                        "clientInfo": {"name": "test", "version": "0"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}]
    msgs += [{"jsonrpc": "2.0", "id": 10 + i, "method": "tools/call",
              "params": {"name": name, "arguments": args}} for i, (name, args) in enumerate(calls)]
    here = Path(__file__).parent
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "AXIOM_LATTICE_CONCEPTS": str(Path(tmp) / "concepts.json")}
        out = subprocess.run([sys.executable, str(here / "mcp_server.py")], cwd=here, env=env,
                             input="".join(json.dumps(m) + "\n" for m in msgs),
                             capture_output=True, text=True, timeout=120)
    replies = [json.loads(line) for line in out.stdout.splitlines()]
    return {r["id"]: r for r in replies}


def _mcp_data(reply):
    """The JSON block of a tool result."""
    import json
    text = reply["result"]["content"][0]["text"]
    return json.loads(text.split("```json\n", 1)[1].rsplit("\n```", 1)[0])


def test_mcp_server_check_and_conflicts():
    r = _mcp_session([
        ("check", {"premises": ["forall x. (human(x) -> mortal(x))", "human(socrates)"],
                   "goal": "mortal(socrates)"}),
        ("conflicts", {"sentences": ["glim(abe)", "forall x. (glim(x) -> blik(x))",
                                     "not blik(abe)", "P(abe)"]}),
    ])
    assert len(r) == 4  # the notification gets no reply
    assert r[1]["result"]["protocolVersion"] == "2024-11-05"
    names = {t["name"] for t in r[2]["result"]["tools"]}
    assert {"check", "conflicts", "define_concept", "compare_views", "explain"} <= names
    check = _mcp_data(r[10])
    assert not r[10]["result"]["isError"] and check["status"] == "proved"
    assert len(check["support"]) == 2
    found = _mcp_data(r[11])["conflicts"]
    assert [[m["input"] for m in c] for c in found] == [
        ["glim(abe)", "forall x. (glim(x) -> blik(x))", "not blik(abe)"]]


def test_mcp_server_concepts_and_views():
    r = _mcp_session([
        ("define_concept", {"name": "sage", "variable": "x", "formula": "wise(x) and good(x)"}),
        ("check", {"premises": ["sage(socrates)"], "goal": "exists y. wise(y)"}),
        ("formalize_view", {"name": "a", "statements": ["LEEWAY", "sage(socrates)"]}),
        ("formalize_view", {"name": "b", "statements": ["not L", "not good(socrates)"]}),
        ("compare_views", {"a": "a", "b": "b"}),
        ("check", {"premises": ["free(x)"], "goal": "p"}),
    ])
    assert _mcp_data(r[11])["status"] == "proved"
    kinds = sorted(c["kind"] for c in _mcp_data(r[14])["conflicts"])
    assert kinds == ["crux", "crux"]
    assert r[15]["result"]["isError"]


def test_fol_equality_round_trip_and_english():
    from engine.english import english
    from engine.logic import Eq, Func, Not, Var, check, free_vars, parse, show, substitute
    for text in ["x = y", "a != b", "not a != b", "forall x. (x = x)",
                 "P(f(x, g(y)), we) and godel_sentence(s) = s", "f(a1) = b1 -> R(f(f(a1)))"]:
        f = parse(text)
        assert parse(show(f)) == f, text
    assert parse("x ≠ y") == parse("not x = y") == Not(Eq(Var("x"), Var("y")))
    assert free_vars(parse("exists x. f(x) = y")) == {"y"}
    moved = substitute(parse("exists y. R(y, x)"), "x", Func("f", (Var("y"),)))
    assert moved == parse("exists y1. R(y1, f(y))"), show(moved)
    assert check(parse("forall x. P(f(x, x))"), {"P": 1}, {"f": 1}) == [
        "f takes 1 argument(s), given 2"]
    gl = {"f": "the father of {0}", "P": "{0} is P"}
    text = english(parse("forall x. (P(f(x)) -> x != f(x))"), gl)
    assert text == ("every thing x is such that if the father of x is P, then "
                    "x is not the same thing as the father of x"), text


def test_fol_equality_facts():
    from engine.solver import prove
    assert prove([], "forall x. x = x").status == "proved"
    r = prove(["alice = bob", "P(alice)", "Q(carol)"], "P(bob)")
    assert r.status == "proved" and r.support == ("alice = bob", "P(alice)"), r
    at_least_two, at_most_one = "exists x y. x != y", "forall x y. x = y"
    assert prove([at_most_one], at_least_two).status == "refuted"
    assert prove([], at_least_two).status == "open"


def test_fol_function_terms():
    from engine.logic import parse
    from engine.solver import prove
    assert prove(["forall x. P(f(x))"], "P(f(socrates))").status == "proved"
    r = prove(["forall x. P(f(x))"], "f(socrates) = socrates")
    assert r.status == "open" and r.countermodel is not None, r
    m = r.countermodel
    assert not m.satisfies(parse("f(socrates) = socrates"))
    assert m.satisfies(parse("forall x. P(f(x))"))
    lines = str(m).splitlines()
    assert any(line.startswith("f: ") and "->" in line for line in lines), str(m)


def test_primitive_functions_sound():
    import engine.primitives as p
    assert p.problems() == [], p.problems()
    assert p.FUNCTIONS and all(n not in p.PREDICATES for n in p.FUNCTIONS)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
