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


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
