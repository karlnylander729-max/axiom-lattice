"""Engine tests. Run: uv run test_lattice.py"""
import re
from pathlib import Path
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


def glossary_texts():
    """Texts a student reads whose technical words the glossary must define."""
    import explanations
    import joint
    import subfields
    from plain import PLAIN, POSITIONS
    from reasons import REASONS
    texts = list(subfields.TITLES.values()) + list(PLAIN.values())
    texts += [q + " " + s for q, s in explanations.EXPLANATIONS.values()]
    texts += [k + " " + v for d in POSITIONS.values() for k, v in d.items()]
    texts += [r["for"] + " " + r["against"] for r in REASONS.values()]
    for c in joint.CLUSTERS:
        for d in (getattr(c, "LABELS", {}), getattr(c, "MODIFIERS", {}), getattr(c, "CORES", {}),
                  getattr(c, "SIDE", {})):
            texts += [t for v in d.values() for t in ((v,) if isinstance(v, str) else v)]
    return texts


def test_dictionary_is_tight():
    """Every term is used by some atom, axiom, other term or glossary text (a
    text a student reads: titles, intros, labels, plain lines, reasons); every
    atom is used by some cluster."""
    import dictionary
    import joint
    texts = [v.lower() for v in dictionary.ATOMS.values()]
    texts += [a.claim.lower() for c in joint.CLUSTERS for a in c.AXIOMS]
    texts += [t.lower() for t in glossary_texts()]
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


def test_site_script_order():
    """app.js loads the saved route at startup, and Route.ifRuledOut calls satisfiable()
    from sat.js and engine.js: the route loads in input.js, the last script (a saved if-claim
    once blanked the site)."""
    site = Path(__file__).parent / "site"
    order = re.findall(r'<script src="([\w.]+)"', (site / "index.html").read_text())
    assert order[-1] == "input.js", order
    assert "route.load()" not in (site / "app.js").read_text()
    assert "route.load()" in (site / "input.js").read_text()


def test_site_saved_view_loads_at_startup():
    """Round 33: concepts.js loaded the saved concepts at its own load time, before the consts
    further down (FOL_TEXT, DEPTH, slotOk) existed; a reading threw and was lost on reload. The
    saved concepts and own statements load in input.js, once every script is in."""
    site = Path(__file__).parent / "site"
    loads = re.compile(r"^(?:let|const|var)\s+\w+\s*=\s*(?:loadSavedConcepts|loadConcepts|loadOwn)\(", re.M)
    calls = re.compile(r"^(?:loadSavedConcepts|loadOwn)\(", re.M)
    for js in site.glob("*.js"):
        if js.name in ("input.js", "data.js"):
            continue
        text = js.read_text()
        assert not loads.search(text) and not calls.search(text), js.name
    start = (site / "input.js").read_text()
    assert start.index("loadSavedConcepts();") < start.index("myStatements = loadOwn(concepts);")
    assert "let concepts = new Concepts()" in (site / "concepts.js").read_text()


def test_site_loading_line():
    """Round 33: index.html shows a loading line in the panel; a stub page passes the debate's
    title (?loading=) and the line names it before any site script runs. Round 34: the title is
    read by a script before the stylesheet."""
    import subprocess
    import tempfile
    import stubs
    site = Path(__file__).parent / "site"
    tmp_path = Path(tempfile.mkdtemp())
    index = (site / "index.html").read_text()
    assert '<main id="panel" aria-label="A White Whale"><p id="loading" role="status">Loading A White Whale…</p></main>' in index
    (tmp_path / "index.html").write_text(re.sub(r'<script src="[\w.]+"></script>\n', "", index))
    (tmp_path / "d").mkdir()
    (tmp_path / "d" / "x.html").write_text(stubs.stub({"id": "x", "title": "Free will </script>", "question": "Q?", "summary": "S."}))
    dom = subprocess.run([CHROME, "--headless=new", "--dump-dom", (tmp_path / "d" / "x.html").as_uri() + "#t=x"],
                         capture_output=True, text=True, timeout=60).stdout
    assert "Loading «Free will &lt;/script&gt;»…" in dom, dom[:500]
    css = (site / "style.css").read_text()
    light = re.search(r"@media \(prefers-color-scheme: light\) \{\s*body:not\(\.dark\) \{ background: (#\w+); color: (#\w+); \}", css)
    assert light and light.groups() == ("#ffffff", "#111118"), "the OS theme's colours before the scripts run"
    assert "document.body.classList.toggle('dark', !light);" in (site / "input.js").read_text()


CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def body_classes(page, size, store="", hash=""):
    """The body's classes of index.html without its site scripts (only the inline ones), after
    localStorage gets store (JS assignments) before the page's own scripts."""
    import subprocess
    import tempfile
    tmp = Path(tempfile.mkdtemp()) / "index.html"
    head = f"<script>localStorage.clear(); {store}</script>"
    tmp.write_text(re.sub(r'<script src="[\w.]+"></script>\n', "", page).replace("<head>", "<head>" + head, 1))
    dom = subprocess.run([CHROME, "--headless=new", f"--window-size={size}", "--dump-dom", tmp.as_uri() + hash],
                         capture_output=True, text=True, timeout=60).stdout
    return set(re.search(r'<body class="([^"]*)"', dom).group(1).split())


def test_site_incomplete_link():
    """Round 36: a cut-off link (here a thread link whose debate id lost its end) opened through a
    stub page lands on the stub's debate (?d=) with a line that says the link is incomplete; without
    a stub, the home page says so. Before, both landed home without a word."""
    import subprocess
    site = Path(__file__).parent / "site"

    def dom(url):
        return subprocess.run([CHROME, "--headless=new", "--virtual-time-budget=3000", "--dump-dom", url],
                              capture_output=True, text=True, timeout=120).stdout
    stub = dom((site / "d" / "freewill.html").as_uri() + "#t=freew")
    assert '<div class="alert soft link-incomplete">This link is incomplete. It opens «Free will».</div>' in stub, stub[-1500:]
    assert re.search(r'<h1 class="name"[^>]*>Free will', stub), "the stub's debate opens"
    home = dom((site / "index.html").as_uri() + "#/debate/nope")
    assert '<div class="alert soft link-incomplete">This link is incomplete.</div>' in home, home[-1500:]


def test_site_first_paint():
    """Round 34: a script before the stylesheet chooses the theme (projector mode: light; else the
    system's); the body takes it at once, so a slow load shows no theme flip. Search-first home
    (2026-12-01): the same script marks home (no hash, or #/home) with body.home, so the search shows
    at once on home and never flashes before a linked page. No menu (2026-12-01): a theme once chosen
    in the old Menu (localStorage.atlasTheme) is ignored."""
    page = (Path(__file__).parent / "site" / "index.html").read_text()
    head = page[:page.index("</head>")]
    assert head.index("const PRE =") < head.index('<link rel="stylesheet" href="style.css">'), "the script comes before the stylesheet"
    assert page.index("<body>\n<script>document.body.className = PRE.classes;</script>\n<div id=\"home\">") > 0
    assert page.index('<div id="home">') < page.index('<main id="panel"') < page.index('<p class="site-note">'), "home first: the Tab order follows the screen"
    assert page.index("PRE.title") < page.index('<script src="data.js">')
    system = body_classes(page, "1280,800") & {"light", "dark"}
    assert len(system) == 1
    assert body_classes(page, "1280,800") == system | {"home"}
    assert body_classes(page, "1280,800", "localStorage.atlasTheme = 'light'") & {"light", "dark"} == system
    assert body_classes(page, "1280,800", "localStorage.atlasTheme = 'dark'") & {"light", "dark"} == system
    assert body_classes(page, "1280,800", "localStorage.atlasTheme = 'dark'; sessionStorage.atlasProjector = '1'") == {"light", "home"}
    assert body_classes(page, "390,800", "", "#t=freewill&p=A:LEEWAY:9") == system
    assert body_classes(page, "390,800", "", "#/debate/freewill") == system
    assert body_classes(page, "390,800", "", "#/home") == system | {"home"}
    assert body_classes(page, "1280,800", "", "#/debate/freewill") == system


def test_site_search_home():
    """Search-first home (2026-12-01): index.html holds home before the panel (the search region with its
    field and the fields' nav), then the analytics line; no top bar, no menu; the old
    canvas map and board code (map.js, layout.py, #map, the top bar, tooltips, overlays) stay gone; no UI
    text names the site «the atlas» (content in data.js may still speak of «the atlas's reading»). Atlas-only
    home (2026-12-01): the tile board is a page (#/atlas, panel.js mapView; #/map stays as an older address),
    reached by older links only. Field rows (2026-12-02): home is the search, then one tinted row per
    field (no Resume, no Party since the one-link-per-Send overhaul) (panel.js fieldLinks); a block opens the field's tiles (#/field/<name>)."""
    root = Path(__file__).parent
    site = root / "site"
    page, css = (site / "index.html").read_text(), (site / "style.css").read_text()
    home = page[page.index('<div id="home">'):page.index('<main id="panel"')]
    assert home.index('role="search"') < home.index('id="fieldLinks"') and 'id="homeNote"' not in home and 'id="partyBtn"' not in home
    assert 'aria-label="Search debates and claims"' in home and 'placeholder="Search"' in home and 'aria-label="Fields"' in home
    for gone in ('id="map"', 'id="tools"', "mapToggle", "viewMenu", "viewItems", "map.js", "Menu"):
        assert gone not in page, gone
    for gone in ("#map", "#tools", "#maptip", "overlayLegend", "nomap"):
        assert gone not in css, gone
    assert not (site / "map.js").exists() and not (root / "layout.py").exists()
    panel, app = (site / "panel.js").read_text(), (site / "app.js").read_text()
    links = panel[panel.index("function fieldLinks()"):panel.index("function debateTile(")]
    assert "ATLAS.fields.map(row)" in links and "fcount" not in links and 'class="field-block ft${i}"' in links and "#/field/" in links and "#/atlas" not in links
    assert "  atlas: () => app.openMap()," in app and "  map: () => app.openMap()," in app
    assert ".sep" not in css[css.index(".field-blocks {"):css.index("/* ---- Round 41")]
    assert '</main>\n<p class="site-note">Visits are counted without cookies or personal data (Cloudflare Web Analytics).</p>' in page
    assert "static.cloudflareinsights.com/beacon.min.js" in page
    ui = [f for f in site.glob("*.js") if f.name != "data.js"] + [site / "index.html"]
    named = [(f.name, m.group(0)) for f in ui for m in re.finditer(r"[^\n]*\b[Tt]he atlas\b[^\n]*", f.read_text())
             if not m.group(0).lstrip().startswith("//")]
    assert not named, named[:5]


def test_formula_checked_proofs():
    """Every proof in the NS.ID convention proves exactly the engine's formula."""
    import depth
    import leancheck
    axioms = list(depth.all_axioms().values())
    assert not leancheck.check(axioms)
    # A proof string that names a Lean theorem must keep the exact "file: NS.ID" form, or
    # leancheck silently skips it (a note inside the string once dropped PREEMPTFAIL).
    loose = [a.id for a in axioms if re.match(r"lean/\w+\.lean: \w+\." + a.id + r"\b", a.proof or "")
             and not leancheck.checked(a)]
    assert not loose, loose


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
        for d in (getattr(c, "LABELS", {}), getattr(c, "MODIFIERS", {}), getattr(c, "CORES", {}),
                  getattr(c, "SIDE", {})):
            texts += [report.split_label(t)[0] for v in d.values() for t in ((v,) if isinstance(v, str) else v)]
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


def test_no_board_layout():
    """The board went with the map (2026-12-01): data.js holds no hex places (hq, hr), no territory
    cells and no field-name hexes; export.py no longer lays debates out."""
    import json
    import export
    atlas = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])
    assert not [d["id"] for d in atlas["debates"] if "hq" in d or "hr" in d]
    assert "hexCells" not in atlas and "fieldHex" not in atlas
    assert "layout" not in (Path(__file__).parent / "export.py").read_text()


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


def test_plain_sentences_read_as_their_formulas():
    """A blind reader's formula for each plain sentence equals the claim's formula."""
    import json
    import backtranslate
    import joint
    import plain
    axioms = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    readings = json.load(open("backtranslation_plain.json", encoding="utf-8"))
    assert set(readings) == set(plain.PLAIN), "re-read changed plain sentences"
    bad = [i for i, f in readings.items() if backtranslate.compare(axioms[i].formula, f) != "equivalent"]
    assert not bad, bad


def test_meaning_postulates_have_a_model():
    """All meaning postulates hold in a saved finite model, checked by direct
    evaluation: a witness that they are consistent. After changing postulates,
    regenerate it with: uv run python -m engine.witness"""
    from engine.atoms import postulate_sentences
    from engine.logic import parse
    from engine.witness import load
    m = load()
    failed = [p for p in postulate_sentences() if not m.satisfies(parse(p))]
    assert not failed, failed


def test_site_data_current():
    """site/data.js matches the atlas. Regenerate with: uv run export.py"""
    import json
    import export
    current = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])
    built = json.loads(json.dumps(export.build()))
    current.pop("version", None)  # the commit hash moves with every commit
    built.pop("version")
    assert current == built, "run: uv run export.py"


def test_english_layer():
    """site/en.js (cnl/site_export.py): the controlled-English layer loads on demand (english.js),
    not with the page; its claims are atlas claims; every conflict it annotates is an atlas
    conflict; every need is a logic pack it explains or an unstated premise sentence."""
    import json
    import export
    site = Path(__file__).parent / "site"
    order = re.findall(r'<script src="([\w.]+)"', (site / "index.html").read_text())
    assert "en.js" not in order and order.index("english.js") < order.index("panel.js")
    en = json.loads((site / "en.js").read_text()[len("const ATLAS_EN = "):-2])
    atlas = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])
    assert set(en["claims"]) <= set(atlas["claims"])
    assert len(en["claims"]) >= 1200
    found = {"|".join(sorted(k)) for k in atlas["conflicts"]}
    assert set(en["needs"]) <= found, sorted(set(en["needs"]) - found)[:3]
    for need in en["needs"].values():
        for n in need:
            assert n in en["packs"] or n.endswith("."), n


def test_atlas_version():
    """data.js carries the atlas version for citations: a short commit hash and a date."""
    import json
    import re
    import export
    v = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])["version"]
    assert re.fullmatch(r"[0-9a-f]{7,12}", v["hash"]) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v["date"]), v
    assert export.version().keys() == v.keys()


def test_constant_labels():
    """Every constant of the first-order layer has a readable label, not its raw id."""
    import export
    from engine import atoms as fo
    from engine.logic import constants, parse as fo_parse
    layer = export.fol()
    labels = layer["constLabels"]
    formulas = [*fo.DEFS.values(), *(f for ds in fo.CONCEPTS.values() for _, _, f in ds),
                *(f for _, f, _ in fo.POSTULATES)]
    used = {c for f in formulas for c in constants(fo_parse(f))}
    missing = (used | set(layer["consts"])) - set(labels)
    assert not missing, f"constants without label: {sorted(missing)}"
    raw = [c for c, label in labels.items() if not label.strip() or "_" in label]
    assert not raw, f"labels empty or raw ids: {raw}"


def test_site_viewport():
    """Phones: index.html sets the viewport, and the style sheet has a narrow-screen layout."""
    from pathlib import Path
    site = Path(__file__).parent / "site"
    assert '<meta name="viewport" content="width=device-width, initial-scale=1">' in (site / "index.html").read_text()
    assert "@media (max-width: 700px)" in (site / "style.css").read_text()


def test_site_logic():
    """Runs site/test.html in headless Chrome; the page prints ok or the failures."""
    import subprocess
    from pathlib import Path
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    page = (Path(__file__).parent / "site" / "test.html").resolve().as_uri()
    dom = subprocess.run([chrome, "--headless=new", "--dump-dom", page],
                         capture_output=True, text=True, timeout=240).stdout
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


def test_seminar_questions():
    """Every debate has 3 seminar questions, in neutral voice, with no banned word."""
    import re
    import joint
    import vocabulary
    from seminar import SEMINAR
    names = {c.__name__ for c in joint.CLUSTERS}
    assert set(SEMINAR) == names, sorted(set(SEMINAR) ^ names)
    for name, questions in SEMINAR.items():
        assert len(questions) == 3, name
        for q in questions:
            assert not re.search(r"\byou(r|rs|rself)?\b", q.lower()), (name, q)
            banned = [w for w in vocabulary.WORD.findall(q.lower())
                      if set(vocabulary.lemmas(w)) & vocabulary.BANNED.keys()]
            assert not banned, (name, banned)


def test_cores_name_positions():
    """CORES use the module's claims; every debate with cores has a position they name;
    a core-named position keeps its negation label as rejects."""
    import export
    import joint
    for m in joint.CLUSTERS:
        cores = getattr(m, "CORES", {})
        if not cores:
            continue
        ids = {a.id for a in m.AXIOMS}
        assert all(c and c <= ids for c in cores), m.__name__
        named = [p for p in export.debate(m)["positions"] if p.get("rejects")]
        assert named and all(p["named"] for p in named), m.__name__


def test_identity_and_freewill_names():
    """Identity names the familiar views; free will lists the textbook views first."""
    import export
    import freewill
    import identity
    names = [p["name"] for p in export.debate(identity)["positions"] if p.get("named")]
    # Final fixes B: the constitution view is a cf. line beside the psychological continuity view.
    also = [a["text"] for p in export.debate(identity)["positions"] for a in p.get("also", [])]
    assert any(t.startswith("constitution view") for t in also), also
    assert any(n.startswith("psychological continuity view; ") for n in names), names
    assert any(n.startswith("animalism") for n in names), names
    fw = [p["name"] for p in export.debate(freewill)["positions"] if p.get("named")]
    assert fw[:5] == ["hard determinism", "classical compatibilism (conditional analysis)",
                      "agent-causal libertarianism", "event-causal libertarianism",
                      "hard incompatibilism, if indeterminism: no one is morally responsible in the "
                      "basic-desert sense"], fw


def undated_sources(text):
    """The parts of a source string that name an author without a year: a part (split at ";")
    that starts with a capital needs a digit (a year, "c. 350 BC", or a classical passage
    such as "Proslogion 2"), or a classical title after the author ("Gaunilo, On Behalf of
    the Fool"). "Kane, Pereboom" fails: a bare list of names."""
    parts = [s.strip() for s in text.split(";")]
    def dated(s):
        head, _, title = s.partition(", ")
        return any(c.isdigit() for c in s) or len(title.split()) > 1 or not s[:1].isupper()
    return [s for s in parts if s and not dated(s)]


def test_sources_have_years():
    """Every source the site shows names its authors with years: claim sources ("Discussed
    in"), position sources and side sources, readings and glossary sources."""
    import export
    import joint
    from dictionary import TERMS
    from reasons import REASONS
    assert undated_sources("Mackie; Kane, Pereboom") == ["Mackie", "Kane, Pereboom"]
    assert not undated_sources("Mackie 1955; Gaunilo, On Behalf of the Fool; contested")
    texts = [a.sources for c in joint.CLUSTERS for a in c.AXIOMS if a.sources]
    texts += [r["read"] for r in REASONS.values()] + [e[1] for e in TERMS.values() if e[1]]
    for m in joint.CLUSTERS:
        for p in export.debate(m)["positions"]:
            texts += [v["sources"] for v in p.get("sources", [])] + [a.get("sources", "") for a in p.get("also", [])]
    bad = [(t, undated_sources(t)) for t in texts if undated_sources(t)]
    assert not bad, bad


def test_double_effect_names():
    """Double effect: the textbook doctrine keeps SWITCH and drops LOOPCASE; triple effect keeps
    SWITCH; the Thomson 2008 verdict names only positions that drop SWITCH and joins no other
    name; side drops (the self-sacrifice argument) are an also line, not the name."""
    import double_effect
    import export
    named = [p for p in export.debate(double_effect)["positions"] if p.get("named")]
    dde = [p for p in named if p["name"] == "the doctrine of double effect"]
    assert dde and all("SWITCH" not in p["drop"] and "LOOPCASE" in p["drop"] for p in dde), dde
    assert all(p.get("also") for p in dde), dde
    tri = [p for p in named if "triple effect" in p["name"]]
    assert tri and all("SWITCH" not in p["drop"] for p in tri), tri
    for p in named:
        assert ("Thomson 2008" in export.source_text(p)) == ("SWITCH" in p["drop"]), p
        assert not ("Thomson 2008" in export.source_text(p) and "Kamm" in export.source_text(p)), p
        assert p.get("sources"), p
    assert {"pushing is permissible too (the consequentialist answer)",
            "a bystander may not turn the trolley"} <= {p["name"] for p in named}


def test_theology_main_positions_first():
    """Theology: atheism, evidential atheism and the three answers to the logical problem come
    first; skeptical theism joins an answer to the logical problem; hiddenness and the other
    secondary answers are also lines, not names."""
    import export
    import theology
    pos = export.debate(theology)["positions"]
    named = list(dict.fromkeys(p["name"] for p in pos if p.get("named")))
    want = ["atheism: the problems of evil and hiddenness succeed",
            "evidential atheism: the logical problem of evil fails, the evidential problem succeeds",
            "the free will defense; skeptical theism", "free will theodicy",
            "greater-good theodicy, such as soul-making", "greater-good theodicy, such as soul-making; skeptical theism",
            "God need not create the best world (no duty to create the best; no minimum of evil)"]
    assert named == want, named
    assert [p["name"] for p in pos[:7]] == want and all(p.get("sources") for p in pos[:7])
    assert not any("hidd" in p["name"] or "nonbelief" in p["name"] for p in pos[1:] if p.get("named"))


# Encoding batch: theology evil gaps (2026-11-29).
def test_theology_evil_gaps():
    """Rowe's evidential argument is its own minimal conflict through inscrutable evil and the
    noseeum step; skeptical theism rejects the step, theodicy rejects inscrutability; Rowe
    (who grants the free will defense) holds evidential atheism; per-view sources."""
    import export
    import joint
    import theology
    from lattice import conflicts
    from plain import PLAIN
    from reasons import REASONS
    ax = {a.id: a for a in theology.AXIOMS}
    assert ax["INSCRUTABLE"].formula == "Uv" and ax["NOSEEUM"].formula == "Uv → Gr"
    assert ax["NOSEEUM"].proof == "lean/AuditTheology.lean: TheoGod.NOSEEUM"
    found = {frozenset(c) for c in conflicts(theology.AXIOMS, list(theology.ATOMS))}
    assert frozenset({"THEISM", "BESTCREATION", "NOGRATUITOUS", "INSCRUTABLE", "NOSEEUM"}) in found
    for c in ("INSCRUTABLE", "NOSEEUM"):
        assert c in PLAIN and {"for", "against", "read"} <= set(REASONS[c]), c
    by = {tuple(p["drop"]): p for p in export.debate(theology)["positions"] if p.get("named")}
    rowe = by[("ALLFEASIBLE", "THEISM")]
    assert rowe["name"].startswith("evidential atheism") and rowe["extra"] == ["ALLFEASIBLE"]
    assert export.source_text(rowe) == "Rowe 1979" and rowe.get("plain")
    atheism = by[("THEISM",)]
    assert "Rowe" not in export.source_text(atheism) and "Mackie 1955" in export.source_text(atheism)
    st = by[("ALLFEASIBLE", "GRATUITOUS", "HIDDEN", "NATONLY", "NOANGELS", "NOSEEUM")]
    assert st["name"] == "the free will defense; skeptical theism"
    assert {v["view"]: v["sources"] for v in st["sources"]} == {
        "the free will defense": "Plantinga 1974", "skeptical theism": "Wykstra 1984; Bergmann 2001"}
    hick = by[("BETTERNOEVIL", "GRATUITOUS", "INSCRUTABLE", "LOVENOHIDING", "NATFREE", "NATONLY")]
    assert hick["name"] == "greater-good theodicy, such as soul-making"
    assert any(a["text"].startswith("no evil is gratuitous, and we know") and "Hick 1966" in a["sources"]
               for a in hick["also"])
    for p in by.values():
        assert not any("Wykstra" in a.get("sources", "") for a in p.get("also", [])), p["name"]
    refs = export.refs([export.debate(m) for m in joint.CLUSTERS],
                       {a.id: {"sources": a.sources} for m in joint.CLUSTERS for a in m.AXIOMS})[0]
    assert "Bergmann 2001" in refs and "Wykstra 1984" in refs


def test_ethics_names():
    """Harming one to save many: a plain act-consequentialist name for pushing; demandingness
    is an also line; the side-effects reply and consequentializing are separate names."""
    import ethics
    import export
    named = [p for p in export.debate(ethics)["positions"] if p.get("named")]
    names = [p["name"] for p in named]
    assert "act consequentialism: pushing is permissible" in names, names
    assert not any("demanding" in n for n in names), names
    assert not any("side effects" in n and "consequentializing" in n for n in names), names
    acts = [p for p in named if "ACTCONS" not in p["drop"]]
    assert all(p.get("also") for p in acts), acts


def test_labels_have_no_duplicate_parts():
    """No position label repeats a part, even with a different bracket."""
    import joint
    from lattice import positions
    for m in joint.CLUSTERS:
        ids = frozenset(a.id for a in m.AXIOMS)
        for kept in positions(m.AXIOMS, list(m.ATOMS)):
            bases = [p.split(" (")[0] for p in m.NAME.parts(ids - kept)]
            assert len(bases) == len(set(bases)), (m.__name__, bases)


def test_named_positions_carry_sources():
    """Every named position whose core or label text had a source bracket exports it as a
    non-empty sources list (the site's Essay brief shows it)."""
    import export
    import joint
    from report import split_label
    for m in joint.CLUSTERS:
        for p in export.debate(m)["positions"]:
            if not p.get("named"):
                continue
            # as export.position: a variant core's own extras stay in the set its cores match against
            drop, extra = frozenset(p["drop"]), frozenset(p.get("extra", []))
            variant = frozenset().union(*(k & e for k, e in getattr(m, "REJECTS", {}).items()
                                          if k & e and k <= drop))
            dropped = drop - (extra - variant)
            main, _ = export.matched_cores(m, dropped)
            texts = [t for c in main for t in export.core_texts(m.CORES[c])] or [m.LABELS[dropped]]
            if any(split_label(t)[1] for t in texts):
                assert p.get("sources"), (m.__name__, p["name"])


# Philosophy-of-mind professor's spot-check (2026-11-28).
def _named(mod):
    import export
    return [p for p in export.debate(mod)["positions"] if p.get("named")]


def test_position_sources_per_view():
    """sources is one {view, sources} per component view, never one merged list: each source stays
    with its own view, and no view repeats a work."""
    import export
    import joint
    import mind
    for m in joint.CLUSTERS:
        for p in export.debate(m)["positions"]:
            for v in p.get("sources", []):
                assert set(v) == {"view", "sources"} and v["view"] and v["sources"], (m.__name__, p)
                ks = export.work_keys(v["sources"])
                assert len(ks) == len(set(ks)), (m.__name__, v)
    for p in _named(mind):
        by = {v["view"]: v["sources"] for v in p.get("sources", [])}
        if "naturalistic dualism" in by:
            assert by["naturalistic dualism"] == "Chalmers 1996", p
        assert all("Chalmers" not in s for w, s in by.items() if w != "naturalistic dualism"), p
        text = export.source_text(p)
        assert "Chisholm" not in text and "O'Connor" not in text, p
        if "GAP" not in p["drop"]:
            assert "List & Menzies" not in text and "Yablo" not in text, p
    bennett = [p for p in _named(mind) if "Bennett 2003" in export.source_text(p)]
    assert bennett and all("not genuine overdetermination" in p["name"] for p in bennett), bennett


def test_hard_problem_sources():
    """Chalmers 2018 is "see" on the debunking also line, never a holder of a main view."""
    import export
    import hard_problem
    for p in _named(hard_problem):
        assert all("Chalmers 2018" not in v["sources"] for v in p.get("sources", [])), p
        if "DEBUNKING" in p["drop"]:
            assert any(a.get("sources") == "see Chalmers 2018" for a in p.get("also", [])), p


def test_identity_sources():
    """Lewis 1976 only on the multiple-occupancy route (drops ONEORIGINAL and ENDURANCE, keeps
    BRANCH, IDMATTERS and FISSIONGOOD), never where fission is worse; Baker 2000 only on the
    constitution view, whose plain line does not assert psychological continuity; no repeated
    plain sentence."""
    import export
    import identity
    named = _named(identity)
    for p in named:
        text = export.source_text(p)
        if "Lewis" in text:
            assert {"ONEORIGINAL", "ENDURANCE"} <= set(p["drop"]) and not (
                {"FISSIONGOOD", "BRANCH", "IDMATTERS"} & set(p["drop"])), p
        for v in p.get("sources", []):
            assert ("Baker 2000" in v["sources"]) == (v["view"] == "constitution view"), p
        sentences = [x for x in p.get("plain", "").split(". ") if x]
        assert len(sentences) == len(set(sentences)), p
    assert any("Lewis 1976" in export.source_text(p) for p in named)
    from plain import POSITIONS
    assert "continuity" not in POSITIONS["identity"]["constitution view (Baker 2000)"]


def leancheck_ok(axiom):
    import leancheck
    return bool(leancheck.checked(axiom))


def test_causation_exclusion_vs_production():
    """PRODUCTION is the exclusion principle (Kim), not Hall's production; the simple
    counterfactual definition carries SIMPLEDEP and PREEMPTFAIL; DIFFMAKING is the wide sense."""
    import causation
    import export
    from explanations import EXPLANATIONS
    from reasons import REASONS
    summary = EXPLANATIONS["causation"][1]
    assert "exclusion principle" in summary and "production view" not in summary
    ax = {a.id: a for a in causation.AXIOMS}
    assert "every other cause of it is also a sufficient cause" in ax["PRODUCTION"].claim and "Kim" in ax["PRODUCTION"].sources
    assert "exclusion principle" not in ax["PRODUCTION"].claim and "compete" not in ax["PRODUCTION"].claim
    assert "Hall's production concept, both" in REASONS["PRODUCTION"]["against"]
    assert "Woodward" not in ax["SIMPLEDEP"].sources and "Hume 1748" in ax["SIMPLEDEP"].sources
    assert "Woodward 2003" in ax["DIFFMAKING"].sources and ax["DIFFMAKING"].formula == "Ww"
    assert "simple" in str(REASONS["PREEMPTFAIL"]) and leancheck_ok(ax["PREEMPTFAIL"])
    inter = [p for p in _named(causation) if "interventionist" in p["name"]]
    assert inter and all("simple" in p["name"] for p in inter), inter


def test_proven_claims_name_the_model_reading():
    """A proven claim with a substantive Why reject says that rejecting it rejects the atlas's
    reading of a named term."""
    from reasons import REASONS
    terms = {"NEEDSRC": "'source freedom'", "LUCK": "'source freedom'", "CONSEQ": "'can'",
             "ONEONE": "'identical to both'", "PREEMPTFAIL": "'simple counterfactual dependence'",
             "EXCLUSION": "'sufficient cause'"}
    for c, t in terms.items():
        assert f"the atlas's reading of {t}" in REASONS[c]["against"], c
    assert "Multiple occupancy does not reject this claim" in REASONS["ONEONE"]["against"]


def test_seminar_clashes_are_minimal_conflicts():
    """Every first question that names a clash set (seminar.CLASHES) names exactly one minimal
    conflict of its debate."""
    import joint
    import seminar
    from lattice import conflicts
    mods = {m.__name__: m for m in joint.CLUSTERS}
    assert set(seminar.CLASHES) <= set(seminar.SEMINAR)
    for d, ids in seminar.CLASHES.items():
        m = mods[d]
        found = {frozenset(c) for c in conflicts(m.AXIOMS, list(m.ATOMS))}
        assert frozenset(ids) in found, (d, ids)
    assert "conceivable to possible" in seminar.SEMINAR["hard_problem"][0]
    assert "causes that compete" in seminar.SEMINAR["mind"][0]
    assert "Is the first thrower a cause" in seminar.SEMINAR["causation"][1]


def test_refs_cover_sources():
    """refs maps "Author Year" to "Author Year, Title" for cited works; works with no sure title
    are reported (printed), not faked. Source strings separate works with semicolons."""
    import re
    import export
    data = export.build()
    refs, untitled = export.refs(data["debates"], data["claims"])
    assert data["refs"] == refs
    assert all(v.startswith(k + ", ") for k, v in refs.items())
    for k in ["Baker 2000", "Snowdon 2014", "Johnston 1997", "Swinburne 1984", "Swinburne 1986",
              "Hitchcock 2001", "Salmon 1984", "Dowe 2000", "d'Holbach 1770", "Kim 2005"]:
        assert k in refs, k
    cited = export.cited(data["debates"], data["claims"])
    pos = [k for k in cited if "position" in cited[k]]
    missing = sorted(k for k in pos if k not in refs)
    print(f"refs: {len(refs)} of {len(cited)} cited works titled; position sources "
          f"{len(pos) - len(missing)}/{len(pos)}; untitled: {', '.join(missing)}")
    texts = [export.source_text(p) for d in data["debates"] for p in d["positions"]]
    texts += [c["sources"] for c in data["claims"].values() if c.get("sources")]
    two = re.compile(r"\d{4}[a-z]?, (?:[a-z]+ )?[A-Z][^,;]*? \d{4}")
    assert not [t for t in texts if two.search(t)]


# Ethics professor (usability round 21, 2026-11-28).
def test_rejects_extra_drops():
    """REJECTS: each key is a CORES or LABELS key and its claims are the module's, outside the key.
    A position with extra is named, its drop is a maximal drop set plus the extras, it is not
    itself maximal, and its kept claims are consistent; every other position is maximal; no two
    positions of a debate share a drop set."""
    import export
    import joint
    from lattice import models, positions
    for m in joint.CLUSTERS:
        ids = frozenset(a.id for a in m.AXIOMS)
        for key, extra in getattr(m, "REJECTS", {}).items():
            assert key in getattr(m, "CORES", {}) or key in m.LABELS, (m.__name__, key)
            # a key holding some of its extras is a variant core (export.variant_drops)
            assert extra and extra <= ids and (not extra & key or key - extra), (m.__name__, key)
        pos = export.debate(m)["positions"]
        drops = [frozenset(p["drop"]) for p in pos]
        assert len(drops) == len(set(drops)), m.__name__
        maximal = {ids - kept for kept in positions(m.AXIOMS, list(m.ATOMS))}
        for p, d in zip(pos, drops):
            extra = frozenset(p.get("extra", []))
            assert (d - extra) in maximal, (m.__name__, p["name"])
            if extra:
                kept = [a for a in m.AXIOMS if a.id not in d]
                assert p["named"] and extra <= d and d not in maximal, (m.__name__, p)
                assert any(True for _ in models(kept, list(m.ATOMS))), (m.__name__, p)


def test_ethics_professor_names():
    """Named views drop what their holders reject; punishment names the consequentialist views;
    error theory has sources; the two Strawsons are told apart."""
    import export
    import justice
    import metaethics
    import punishment
    import veil
    by = lambda mod: {p["name"]: p for p in _named(mod)}
    v = by(veil)
    assert v["justice as fairness"]["extra"] == ["WELFARIST"]
    assert v["the parties maximize expected (average) utility behind the veil"]["extra"] == ["ACTCONS"]
    assert by(justice)["justice as fairness: undeserved income, principles for the basic structure, not a pattern of holdings"]["drop"] == ["MERIT", "PATTERNED", "STRUCTUREPATTERN"]
    pn = by(punishment)
    assert pn["no punishment is justified (e.g. quarantine; restitution)"]["drop"] == ["HARSHER", "PUNISH"]
    assert pn["act-consequentialist deterrence"]["drop"] == ["NOMEANS", "NOSCAPEGOAT"]
    rule = [p for n, p in pn.items() if n.startswith("rule-consequentialist deterrence")]
    assert len(rule) == 1 and rule[0]["drop"] == ["NOMEANS", "SCAPEGOAT"]
    assert {s["view"]: s["sources"] for s in rule[0]["sources"]} == {"rule-consequentialist deterrence": "Rawls 1955"}
    mixed = [p for n, p in pn.items() if n.startswith("mixed theory")]
    assert len(mixed) == 1 and mixed[0]["drop"] == ["NOMEANS", "NORETLIMIT"]
    assert {s["view"]: s["sources"] for s in mixed[0]["sources"]} == {"mixed theory": "Hart 1968"}
    me = {export.source_text(p) for p in _named(metaethics) if p["name"].startswith("error theory")}
    assert me == {"", "Olson 2014; cf. Mackie 1977"}, me  # Final fixes B: Mackie as cf. on externalist error theory
    data = export.build()
    texts = [export.source_text(p) for d in data["debates"] for p in d["positions"]]
    texts += [c["sources"] for c in data["claims"].values() if c.get("sources")]
    texts += [r["read"] for r in data["reasons"].values()] + list(data["refs"])
    bare = [t for t in texts if re.search(r"(?<![.&] )Strawson \d{4}", t)]
    assert not bare, bare



# Epistemology professor (usability round 22).
def test_epistemology_professor_names():
    """Further analyses of knowledge are named per view; contextualism keeps NOBIV and is named
    without the Moorean answer; classical rationalism stands beside logical empiricism;
    entitlement rejects justified belief; NOBIV's against-reading cites no Nozick; Stroud is "see"."""
    import apriori
    import contextualism
    import epistemology
    import export
    import knowledge_analysis
    import skeptic_responses
    from reasons import REASONS
    by = lambda mod: {tuple(p["drop"]): p for p in _named(mod)}
    views = lambda p: {s["view"]: s["sources"] for s in p["sources"]}
    ka = by(knowledge_analysis)[("JTB", "KMENTAL", "NOBIV", "NOFALSELEMMA")]
    assert views(ka) == {"reliabilism about knowledge": "Goldman 1976; Armstrong 1973",
                         "the safety analysis": "Sosa 1999; Pritchard 2005",
                         "virtue epistemology": "Zagzebski 1996",
                         "the defeasibility analysis": "Lehrer & Paxson 1969"}, views(ka)
    cx = by(contextualism)[("DISAGREE", "DISQUOTATION")]
    assert cx["name"] == "contextualism: the speakers talk past each other"
    assert views(cx) == {"contextualism": "Cohen 1988; DeRose 1995; Lewis 1996"}
    assert not [p for p in _named(contextualism) if "contextualism" in p["name"] and "NOBIV" in p["drop"]]
    assert next(a for a in contextualism.AXIOMS if a.id == "CXANSWER").formula == "Cx → Xo"
    ap = by(apriori)
    kant = ap[("CONCEPTEMP", "EMPIRICISM", "REVISABLE")]
    assert kant["name"].startswith("classical rationalism") and "extra" not in kant
    assert views(kant)["classical rationalism"] == "Kant 1781"
    assert ap[("CONCEPTEMP", "MATHSYNTHETIC", "REVISABLE")]["name"].startswith("mathematics is analytic a priori")
    ent = by(skeptic_responses)[("BESTEXPLANATION", "EVIDENCENOTRUST", "JUSTIFIEDNOTBIV")]
    assert ent["name"] == "entitlement to trust" and ent["extra"] == ["JUSTIFIEDNOTBIV"]
    nobiv = next(a for a in epistemology.AXIOMS if a.id == "NOBIV")
    assert nobiv.claim.startswith("We do not know")
    assert "Nozick" not in REASONS["NOBIV"]["read"] and "Sosa 1999" in REASONS["NOBIV"]["read"]
    assert "Stroud 1994" in REASONS["NOPROCESSALONE"]["read"]
    for mod in (epistemology, skeptic_responses):
        sk = [p for p in _named(mod) if "external-world skepticism" in p["name"]]
        assert sk and all(views(p)["external-world skepticism"] == "Unger 1975; see Stroud 1984" for p in sk)
    data = export.build()
    texts = [export.source_text(p) for d in data["debates"] for p in d["positions"]]
    assert not [t for t in texts if re.search(r"(?<!see )Stroud 1984", t)]


def test_logic_professor_names():
    """Vagueness: the tolerance premise (¬Sh) is apart from 'no number is truly the cutoff' (¬Cl);
    supervaluationism and degree theory share a drop set; epistemicism also rejects HIGHERORDER.
    Truth: Kripke's gaps with expressive limits. Logic: Hjortland 2017 is no exceptionalist."""
    import logic
    import truth
    import vagueness
    by = lambda mod: {p["name"]: p for p in _named(mod)}
    v = by(vagueness)
    sv = v["supervaluationism: true on every sharpening; degree theory: truth comes in degrees"]
    assert sv["drop"] == ["GAPSHARP", "GENBIV", "TOLERANCE"] and sv["extra"] == ["TOLERANCE"]
    assert {s["view"]: s["sources"] for s in sv["sources"]} == {
        "supervaluationism": "Fine 1975; Keefe 2000", "degree theory": "Machina 1976; Smith 2008"}
    assert v["epistemicism: sharp cutoffs that no one can know"]["drop"] == ["HIGHERORDER", "NOCUTOFF", "TOLERANCE"]
    assert "bivalence without a true cutoff number" not in v
    assert by(truth)["truth-value gaps with expressive limits"]["drop"] == ["EXPRESSIVE", "GENBIV"]
    for p in _named(logic):
        views = {s["view"]: s["sources"] for s in p.get("sources", [])}
        assert "Hjortland" not in views.get("exceptionalism about logic", ""), p["name"]
        if "TOLERANCE" in p["drop"]:
            assert "supervaluationism" in views and "epistemicism" in views, p["name"]

def test_science_professor_names():
    """Induction: Hume, Popper and the no-non-circular-justification view (sources per view).
    Causation: process theorists also reject the exclusion principle. Science: constructive
    empiricism also rejects PMI. Values: the value-free ideal is named. Sources: SEMUNIF,
    ALLRISKY, the two Wrights, LOGICNOEXISTENCE; REALISM's home is science."""
    import causation
    import export
    import induction
    import joint
    import mathematics
    import science
    import science_values
    by = lambda mod: {p["name"]: p for p in _named(mod)}
    views = lambda p: {s["view"]: s["sources"] for s in p["sources"]}
    ind = by(induction)
    assert ind["inductive skepticism: neither induction nor explanatory inference is justified"]["drop"] == ["CORROBORATION", "IBE", "INDUCTIONJ"]
    assert ind["deductivism or falsificationism: science needs no inductive inference, only conjectures and tests"]["drop"] == ["IBE", "INDUCTIONJ", "PREFERNEEDSIND"]
    nc = ind["induction needs no non-circular justification (rule-circular or reliabilist; dissolution)"]
    assert nc["drop"] == ["NEEDSNONCIRC"] and views(nc) == {
        "rule-circular or reliabilist": "Braithwaite 1953; Van Cleve 1984", "dissolution": "P. F. Strawson 1952; Goodman 1955"}
    pr = by(causation)["process theory: causation is a physical process, not difference-making"]
    assert pr["drop"] == ["DIFFMAKING", "PRODUCTION", "SIMPLEDEP"] and pr["extra"] == ["PRODUCTION"]
    assert by(science)["constructive empiricism"]["drop"] == ["IBE", "PMI", "REALISM", "REASONTOBELIEVE"]
    assert views(by(science)["structural realism: our best theories are approximately true about structure"])["structural realism"] == "Worrall 1989"
    vf = {p["name"].split(": ")[1]: p["drop"] for p in _named(science_values) if p["name"].startswith("the value-free ideal")}
    assert sorted(vf.values()) == [["ACCEPTANCE", "PURERESEARCH", "TOXICLADEN"], ["INDUCTIVERISK", "PURERESEARCH", "TOXICLADEN"]]
    ax = {a.id: a for m in joint.CLUSTERS for a in m.AXIOMS}
    assert ax["SEMUNIF"].sources == "Benacerraf 1973" and ax["ALLRISKY"].sources == "Rudner 1953"
    assert "Russell 1902" not in ax["LOGICNOEXISTENCE"].sources
    texts = [a.sources or "" for a in ax.values()] + [export.source_text(p) for m in joint.CLUSTERS for p in _named(m)]
    assert not any(re.search(r"(?<![A-Z]\. )Wright 1983", t) for t in texts)
    assert "Quine 1948" not in export.source_text(by(mathematics)["naturalized platonism"])
    assert export.build()["claims"]["REALISM"]["home"] == "science"


# Theology professor (usability round 24, 2026-11-28).
def test_theology_professor_names():
    """Molinism: true counterfactuals alone make some world infeasible; transworld depravity
    only rules out a feasible world with moral good and no moral evil. A Flint-style Molinist
    (no actual depravity) and Hasker are named; middle knowledge without true counterfactuals is
    not. Foreknowledge may be timeless; the hiddenness claim gives no reason. Sources: Plantinga
    1986 on backtracking, no Wykstra on "no gratuitous evil", Adams initials everywhere."""
    import export
    import joint
    import molinism
    import theology
    import time_fatalism
    from plain import PLAIN
    from reasons import REASONS
    ax = {a.id: a for m in joint.CLUSTERS for a in m.AXIOMS}
    assert ax["CCFINFEAS"].formula == "Cc → ¬Fe" and ax["TWDNOGOOD"].formula == "Tw → ¬Fw"
    assert ax["GOODFEASIBLE"].formula == "Fw"
    by = {tuple(p["drop"]): p for p in _named(molinism)}
    assert ("ALLFEASIBLE", "GROUNDING", "HARDCCF", "TRANSWORLD") in by
    assert by[("MIDDLEKNOW", "TRANSWORLD")]["name"].startswith("no middle knowledge")
    assert not any("MKCCF" in p["drop"] for p in _named(molinism))
    assert "advance" not in ax["OMNISCIENT"].claim and "outside time" in ax["OMNISCIENT"].claim
    assert "since" not in PLAIN["LOVENOHIDING"] and "since" not in ax["LOVENOHIDING"].claim
    assert "privation" not in REASONS["EVIL"]["against"].lower()
    for m in (molinism, time_fatalism):
        bt = [p for p in _named(m) if "KEEPPAST" in p["drop"]]
        assert bt and all("Plantinga 1986" in export.source_text(p) for p in bt), m.__name__
    for p in _named(theology):
        for a in p.get("also", []):
            assert not ("gratuitous" in a["text"] and "Wykstra" in a.get("sources", "")), a
    best = [p for p in _named(theology) if "BESTCREATION" in p["drop"]][0]
    assert {v["view"]: v["sources"] for v in best["sources"]} == {
        "no duty to create the best": "R. M. Adams 1972", "no minimum of evil": "van Inwagen 2006"}
    texts = [a.sources or "" for a in ax.values()] + [r.get("read", "") for r in REASONS.values()]
    texts += [export.source_text(p) for m in joint.CLUSTERS for p in export.debate(m)["positions"]]
    assert not [t for t in texts if re.search(r"(?<![A-Z]\. )Adams 19", t)]
    assert "Plantinga 1986" in export.refs([export.debate(m) for m in joint.CLUSTERS],
                                           {i: {"sources": a.sources} for i, a in ax.items()})[0]


def test_named_headings_unique():
    """No two named positions in a debate show the same heading (name, then " – " suffix)."""
    import export
    import joint
    for m in joint.CLUSTERS:
        heads = [p["name"] + (" – " + p["suffix"] if p.get("suffix") else "")
                 for p in export.debate(m)["positions"] if p.get("named")]
        assert len(heads) == len(set(heads)), (m.__name__, [h for h in heads if heads.count(h) > 1])
        assert all(p.get("suffix") != "" for p in export.debate(m)["positions"]), m.__name__


def test_metaphysics_professor_names():
    """Round 25. Persistence: perdurantism (Lewis) and stage theory (Sider) are named; presentism
    with an equally real future is not; relationalism and adverbialism keep their own sources.
    Composition: nihilism is named. McTaggart: ACONTRA is the bare denial, the contradiction
    argument is its own claim. Sources: spotlight holders, Forbes 1989, Quine 1951. NOPASTTOVISIT:
    the text's antecedent is the formula's."""
    import composition
    import dictionary
    import export
    import joint
    import mctaggart
    import persistence
    from plain import PLAIN
    from reasons import REASONS
    ax = {a.id: a for m in joint.CLUSTERS for a in m.AXIOMS}
    by = {tuple(p["drop"]): p for p in _named(persistence)}
    assert by[("ENDURANCE", "GENUINECHANGE")]["name"] == "perdurantism (worm theory)"
    assert export.source_text(by[("ENDURANCE", "GENUINECHANGE")]) == "Lewis 1986; Heller 1990"
    assert by[("ENDURANCE", "PARTSCHANGE")]["name"] == "stage theory"
    assert export.source_text(by[("ENDURANCE", "PARTSCHANGE")]) == "Sider 1996; Sider 2001; Hawley 2001"
    assert ("PRESENTNOTETERNAL",) not in by
    rel = by[("TEMPINTR",)]
    assert rel["name"].startswith("temporary intrinsics relativized to times")
    assert {v["view"]: v["sources"] for v in rel["sources"]} == {
        "relationalism": "Mellor 1981; van Inwagen 1990", "adverbialism": "Johnston 1987; Lowe 1988; Haslanger 1989"}
    assert "adverbialism" not in dictionary.TERMS
    assert "adverbialism about temporary intrinsics" in REASONS["TEMPINTR"]["against"].lower()
    nih = {tuple(p["drop"]): p for p in _named(composition)}[("ANIMAL", "COMPOSITES")]
    assert nih["name"] == "mereological nihilism" and "van Inwagen" not in export.source_text(nih)
    assert ax["ACONTRA"].formula == "¬As" and "contradict" not in ax["ACONTRA"].claim + PLAIN["ACONTRA"]
    assert ax["MCTAGGART"].formula == "As → Xa" and ax["NOINCOMPAT"].formula == "¬Xa"
    for p in _named(mctaggart):
        if "spotlight" in p["name"]:
            assert not re.search(r"(?<!see )Broad 1923", export.source_text(p)), p
    assert not any("Broad" in v for v in [REASONS["APRESENT"]["read"]])
    texts = [a.sources or "" for a in ax.values()] + [r.get("read", "") for r in REASONS.values()]
    texts += [export.source_text(p) for m in joint.CLUSTERS for p in export.debate(m)["positions"]]
    assert not [t for t in texts if "Forbes 1985" in t or "Quine 1953" in t]
    assert "Quine 1951" in ax["COEXTENSION"].sources
    assert any("Forbes 1989" in export.source_text(p) for p in _named(__import__("modality")))
    npv = ax["NOPASTTOVISIT"]
    assert npv.formula == "Pz → ¬Tt" and npv.claim.startswith("If only the present exists")
    assert PLAIN["NOPASTTOVISIT"].startswith("If only the present exists")
    assert "brutal composition" in REASONS["VAGUECOMP"]["against"] and "life" not in REASONS["VAGUECOMP"]["against"]
    assert "growing block or" not in REASONS["BETERNAL"]["against"] and "Tooley" in REASONS["BETERNAL"]["against"]



# Applied ethics lecturer (usability round 26, 2026-11-28).
def _holders(p):
    """{"Author Year"} of a position's views, without "see" and "cf." entries."""
    import export
    segs = [seg for v in p.get("sources", []) for seg in v["sources"].split("; ")]
    return {k for seg in segs if not seg.startswith(("see ", "cf. ")) for k in export.work_keys(seg)}


def test_applied_ethics_sides():
    """In each contested debate every major side is named with holders, and no holder sits on both
    sides of the debate's main claim (a holder's listed views never contradict each other)."""
    import animals, abortion, aesthetics, capital, gender_categories, meaning_of_life
    main = {animals: ["OMNIVORE"], meaning_of_life: ["GODNEED"], aesthetics: ["FAULTLESS"],
            gender_categories: ["KEEPMEANING", "INCLUSION"], capital: ["CAPITAL"], abortion: ["PERMISSIBLE"]}
    for mod, claims in main.items():
        named = _named(mod)
        for c in claims:
            sides = [set().union(*(_holders(p) for p in named if (c in p["drop"]) == gives_up))
                     for gives_up in (True, False)]
            assert all(sides) and not sides[0] & sides[1], (mod.__name__, c, sides)
    by = lambda mod: {p["name"]: p for p in _named(mod)}
    cap = [p for p in _named(capital) if "CAPITAL" in p["drop"]]
    assert cap and not any("Kant 1797" in _holders(p) for p in cap)
    assert "Kant 1797" in _holders(by(capital)["retributivist retentionism: murderers deserve death, "
                                                "and the risk of error does not forbid it"])
    om = next(p for p in _named(animals) if "contractualism" in p["name"])
    assert {v["view"]: v["sources"] for v in om["sources"]}["contractualism"] == "Carruthers 1992"
    assert not any("Boonin 2003" in _holders(p) for p in _named(abortion) if "responsibility" in p["name"])
    assert "BETTERFAULT" in [a.id for a in aesthetics.AXIOMS]
    hume = next(p for p in _named(aesthetics) if "Hume 1757" in _holders(p))
    assert sorted(hume["drop"]) == ["BETTERFACT", "FAULTLESS"]
    assert all("GODNEED" in p["drop"] for p in _named(meaning_of_life) if {"Wolf 2010", "Taylor 1970"} & _holders(p))



# Fairness audit (usability round 27), group B: every textbook side of these debates is named.
def test_fairness_group_b_names():
    """Each new name sits on its exact drop set with its own holders and a plain line; Sober &
    Lewontin 1982 hold no selection position (they grant that meiotic drive is gene selection);
    Chalmers 2018 stays off interactionist dualism; natural evil is suffering."""
    import attitudes, extended_mind, hard_problem, language, metaphilosophy, ontological, selection
    import export
    import theology
    want = [(selection, ["OUTLAWSELECTION", "REPLICATORS"], "the organism view", "Mayr 1997"),
            (selection, ["NOGENESELECTION", "REPLICATORS"], "multilevel selection", "Sober & Wilson 1998"),
            (ontological, ["GREATESTIDEA", "NATONLY", "POSSIBLENOGREAT"], "God exists, but", "Aquinas c. 1270"),
            (hard_problem, ["METAPROBLEM", "PHYSICALISM"], "interactionist dualism", "Popper & Eccles 1977"),
            (hard_problem, ["CONCEIVEPOSSIBLE", "DEBUNKING", "PHENOMENALCONCEPTS"], "brute-identity physicalism",
             "Block & Stalnaker 1999"),
            (attitudes, ["BELIEFNATURE", "FOLKFALSE"], "interpretationism", "Dennett 1987"),
            (attitudes, ["BELIEFNATURE", "ELIMINATION"], "interpretationism", "Davidson 1984"),
            (extended_mind, ["COUPLINGCONSTITUTES", "FUNCTIONALPARITY"], "coupling is not constitution, and",
             "Adams & Aizawa 2008"),
            (language, ["SEMANTICNOBIV", "WATERCONDITIONAL"], "compatibilism about self-knowledge",
             "McLaughlin & Tye 1998"),
            (metaphilosophy, ["NATURALEMPIRICAL", "VARIATIONDEFEATS"], "naturalism with a priori knowledge", "Rey 1998")]
    for mod, drop, name, holder in want:
        p = next((p for p in _named(mod) if p["drop"] == sorted(drop)), None)
        assert p and p["name"].startswith(name) and holder in export.source_text(p) and p.get("plain"), (mod.__name__, drop, p)
    multi = next(p for p in _named(selection) if p["name"].startswith("multilevel"))
    assert not multi.get("extra")
    assert any(p["drop"] == ["BOOKKEEPING", "NOGENESELECTION"] for p in _named(selection))
    assert not any("Sober & Lewontin" in export.source_text(p) for p in _named(selection))
    assert not any("Chalmers 2018" in v["sources"] for p in _named(hard_problem) for v in p.get("sources", []))
    natevil = next(a for a in theology.AXIOMS if a.id == "NATEVIL")
    assert "suffering" in natevil.claim and natevil.formula == "Ne"


GROUP_A = [  # (debate, exact drop set, name prefix, a holder in the sources)
    ("law", ["DISAGREENOTSOCIAL", "LEXINIUSTA", "PRINCIPLES", "RADBRUCH"], "exclusive positivism", "Shapiro 2011"),
    ("law", ["LEXINIUSTA", "PRINCIPLES", "RADBRUCH", "THEORYDISAGREE"], "exclusive positivism: the disagreement", "Leiter 2009"),
    ("law", ["AUTHORITYSOURCES", "DISAGREENOTSOCIAL", "LEXINIUSTA", "PRINCIPLESNOTSOCIAL", "RADBRUCH"],
     "inclusive positivism", "Waluchow 1994"),
    ("law", ["DISAGREENOTSOCIAL", "LAWAUTHORITY", "LEXINIUSTA", "PRINCIPLESNOTSOCIAL", "RADBRUCH"],
     "inclusive positivism: law need not", "Kramer 1999"),
    ("virtue", ["ACTCONS", "DEONTOLOGY", "NOGUIDE", "SELFIMPROVE"], "virtue ethics: virtue rules", "Hursthouse 1991"),
    ("mind", ["CLOSURE", "NATONLY", "NATURAL"], "substance dualism", "Swinburne 2013"),
    ("mind", ["BRIDGE", "CLOSURE", "NATONLY"], "interactionist dualism without agent causation", "Popper & Eccles 1977"),
    ("justification", ["ACCESSKIDS", "RELIABILISM"], "access internalism", "BonJour 1985"),
    ("population", ["IMPERSONAL", "NOOTHER", "WRONGCHOICE"], "narrow person-affecting", "Narveson 1967"),
    ("population", ["ACTCONS", "NOREPUGNANT", "WRONGCHOICE"], "accepting the non-identity conclusion", "Boonin 2014"),
    ("population", ["ACTCONS", "NONIDENTITY", "NOREPUGNANT"], "the choice is wrong though the child is not worse off", "Parfit 2017"),
    ("normative", ["REASONEXPLAIN", "WKRFIT"], "reasons-first", "Schroeder 2021"),
    ("normative", ["REASONEXPLAIN", "WRONGKIND"], "reasons-first: the demon", "Parfit 2011"),
    ("ought_can", ["GUIDEOUGHT", "OIC"], "ought does not imply can", "Graham 2011"),
    ("ought_can", ["GUIDEOIC", "OIC"], "ought does not imply can", "Sinnott-Armstrong 1984"),
    ("ought_can", ["DILEMMAS", "SELFDISABLED"], "no genuine moral dilemmas; strict ought implies can", "Howard-Snyder 2006"),
    ("capital", ["CAPITAL", "DEATHDESERT", "DETERCAP"], "abolitionism", "see Hart 1968"),
    ("justice", ["MERIT", "NOINTERFERE"], "the egalitarian reply", "Cohen 1977"),
    ("enhancement", ["BENEFICENCE", "EDUCATIONPARITY", "NOPRINCIPLEDLINE"], "the argument from authorship", "Habermas 2003"),
    ("abortion", ["BODYRIGHTS", "GOODSAMARITAN", "PERMISSIBLE", "PERSONFETUS", "PERSONINFANT"], "the killing versus letting die objection; the substance view", "Lee 1996"),
    ("libet", ["CONSCIOUSWILL", "SOURCEWILL"], "free will without a conscious start", "Dennett 2003"),
]


def test_fairness_group_a_names():
    """Round 27, group A: each textbook view sits on its exact drop set, named, with its holder,
    a plain line and titled sources; holders stay off the other side; reworded claims."""
    import export
    import joint
    from bibliography import TITLES
    mods = {m.__name__: m for m in joint.CLUSTERS}
    for deb, drop, name, holder in GROUP_A:
        p = next(p for p in export.debate(mods[deb])["positions"] if p["drop"] == drop)
        assert p.get("named") and p["name"].startswith(name) and p.get("plain"), (deb, p)
        assert holder in export.source_text(p), (deb, p)
        for k in export.work_keys(export.source_text(p)):
            assert k in TITLES or any(k in (r.get("read") or "") for r in __import__("reasons").REASONS.values()), k
    mind = {tuple(p["drop"]): p for p in _named(mods["mind"])}
    assert "Descartes" not in export.source_text(mind.get(("CLOSURE", "MINDNAT", "NATURAL"), {}))
    assert not any("Zimmerman 1996" in export.source_text(p) for p in _named(mods["ought_can"]) if "SELFDISABLED" in p["drop"])
    ax = {a.id: a for m in joint.CLUSTERS for a in m.AXIOMS}
    assert "cannot now reason" in ax["PERSONFETUS"].claim and ax["PERSONFETUS"].formula == "Pq → ¬Kf"
    assert "lives" not in ax["NOINTERFERE"].claim + ax["LIBERTYUPSETS"].claim
    assert " is irreducible agency" not in ax["BRIDGE"].claim



# Encoding batch B1: knowing (2026-11-29).
def test_encoding_b1_knowing():
    """Textbook profiles land on their own named positions after the B1 splits: the synthetic a
    priori (Kant vs Ayer, Carnap vs Reichenbach, BonJour), sensitivity vs the other analyses
    (closure), contextualism without disquotation, belief first split from credences as beliefs
    about probabilities; CXANSWER is in a conflict; the liar text; named drops."""
    import apriori
    import contextualism
    import credence
    import knowledge_analysis
    import logic
    import rules
    import skeptic_responses
    from lattice import conflicts
    by = lambda mod: {tuple(p["drop"]): p for p in _named(mod)}
    views = lambda p: {s["view"]: s["sources"] for s in p.get("sources", [])}
    ap = by(apriori)
    for drop, name, src in [
            (("CONCEPTEMP", "EMPIRICISM", "REVISABLE"), "classical rationalism", "Kant 1781"),
            (("CONCEPTEMP", "MATHSYNTHETIC", "REVISABLE"), "mathematics is analytic a priori", "Ayer 1936"),
            (("ANALYTICFIXED", "APUNREV", "CONCEPTEMP", "MATHSYNTHETIC"), "the relativized a priori",
             "Carnap 1950"),
            (("ANALYTICFIXED", "APUNREV", "CONCEPTEMP", "EMPIRICISM"), "the relativized a priori",
             "Reichenbach 1920; Friedman 2001"),
            ]:
        p = ap[drop]
        assert p["name"].startswith(name) and "extra" not in p and src in views(p).values(), p
    ka = by(knowledge_analysis)
    noz = ka[("JTB", "KCLOSURE", "KMENTAL", "NOFALSELEMMA")]
    assert noz["name"] == "the sensitivity analysis" and views(noz) == {"the sensitivity analysis": "Nozick 1981"}
    rest = ka[("JTB", "KMENTAL", "NOBIV", "NOFALSELEMMA")]
    assert "Nozick" not in str(views(rest)) and "Sosa 1999; Pritchard 2005" in views(rest).values()
    assert not [p for p in _named(knowledge_analysis) if p["name"] == "the sensitivity analysis"
                and "KCLOSURE" not in p["drop"]]
    cx = by(contextualism)
    assert cx[("DISAGREE", "DISQUOTATION")]["name"].startswith("contextualism")
    assert cx[("HIGHBANK", "KCLOSURE")]["name"].endswith("closure denial")
    ax = {a.id: a for a in contextualism.AXIOMS}
    assert ax["INVARIANTANSWER"].formula == "Bl ∧ ¬Cx ∧ ¬Rx → Kw" and "closed" not in ax["INVARIANTANSWER"].claim
    assert any("CXANSWER" in k for k in conflicts(contextualism.AXIOMS, list(contextualism.ATOMS)))
    cr = by(credence)
    assert cr[("LOCKEAN", "NOPROBBELIEF")]["name"].startswith("belief first")
    assert cr[("BELIEFFIRST", "LOCKEAN")]["name"].startswith("neither is more basic")
    assert cr[("BELIEFFIRST", "CONJCLOSE")]["name"].startswith("credence first")
    cax = {a.id: a for a in credence.AXIOMS}
    assert cax["BELIEFFIRST"].formula == "Bk" and cax["LOCKEAN"].formula == "Fc"
    liar = next(a for a in logic.AXIOMS if a.id == "LIARCONTRADICTION")
    assert "true and false" in liar.claim and "not true" not in liar.claim
    mf = by(rules)[("MEANINGFIXED",)]
    assert views(mf) == {"quietism": "McDowell 1984", "reference magnetism": "Lewis 1983"}, views(mf)
    white = by(skeptic_responses)[("BESTEXPLANATION", "THREESOURCES")]
    assert white["name"].startswith("a priori justification") and "Putnam 1981; White 2006" in views(white).values()
    ka_ax = {a.id: a for a in knowledge_analysis.AXIOMS}
    assert "factive" in ka_ax["NOCONJANALYSIS"].claim and ka_ax["NOCONJANALYSIS"].formula == "Ks → ¬An"

# Encoding batch B5: metaphysics (2026-11-29).
def test_encoding_b5_metaphysics():
    """Identity: one original, multiple occupancy with temporal parts (Lewis 1976), the brain
    view. Causation: wide difference-making vs simple dependence, transfer. Fine-tuning: a
    physical multiverse. Molinism: depravity needs counterfactuals. Foreknowledge: God in time
    splits the soft-fact view from the timeless view."""
    import export
    import identity
    from dictionary import ATOMS
    from lattice import conflicts
    from plain import PLAIN
    from reasons import REASONS
    new = ["ONEORIGINAL", "SHAREDSTAGES", "BRAIN", "BRAINPSY", "ANIMALBRAIN", "SOULBRAIN", "SIMPLEDEP",
           "SIMPLEISDIFF", "TRANSFER", "PROCESSNOTDIFF", "INTIME", "TWCCF"]
    for c in new:
        assert c in PLAIN and {"for", "against", "read"} <= set(REASONS[c]) and REASONS[c]["read"], c
    found = {frozenset(c) for c in conflicts(identity.AXIOMS, list(identity.ATOMS))}
    assert frozenset({"ONEORIGINAL", "ONEONE", "FISSIONGOOD", "IDMATTERS"}) in found
    assert frozenset({"PSYCH", "BRAIN", "BRAINPSY"}) in found
    idn = {tuple(p["drop"]): p for p in _named(identity)}
    lewis = idn[("ANIMAL", "BRAIN", "ENDURANCE", "ONEORIGINAL", "SOUL")]
    assert lewis["name"].startswith("multiple occupancy") and export.source_text(lewis) == "Lewis 1976"
    parfit = idn[("ANIMAL", "BRAIN", "BRANCH", "IDMATTERS", "SOUL")]
    assert "Lewis" not in export.source_text(parfit) and "Parfit 1984" in export.source_text(parfit)
    brain = idn[("ANIMAL", "FISSIONGOOD", "PSYCH", "SOUL")]
    assert brain["name"].startswith("physical continuity view") and "McMahan 2002" in export.source_text(brain)
    keeps_brain = [d for d in idn if "BRAIN" not in d]
    assert keeps_brain and all({"ANIMAL", "PSYCH", "SOUL"} <= set(d) for d in keeps_brain), keeps_brain
    assert "identical" in ATOMS["Ib"] and "survives" not in ATOMS["Ib"]


def test_encoding_b5_causation_time():
    """B5, part 2: causation, the physical multiverse, depravity and God in time."""
    import causation
    import export
    import finetuning
    import molinism
    import time_fatalism
    from dictionary import ATOMS
    cs = {tuple(p["drop"]): p for p in _named(causation)}
    assert cs[("PRODUCTION", "SIMPLEDEP", "TRANSFER")]["name"].startswith("interventionist")
    assert cs[("PREEMPTION", "PRODUCTION", "SIMPLEDEP", "TRANSFER")]["extra"] == ["SIMPLEDEP"]
    assert cs[("DIFFMAKING", "PRODUCTION", "SIMPLEDEP")]["name"].startswith("process theory")
    ax = {a.id: a for m in (causation, finetuning, molinism, time_fatalism) for a in m.AXIOMS}
    assert ax["SIMPLEISDIFF"].proof == "lean/Metaphysics.lean: Causation.SIMPLEISDIFF"
    assert ATOMS["Mv"].startswith("a physical multiverse") and "physical multiverse" in ax["EXPLAIN"].claim
    assert "brute fact" in finetuning.LABELS[frozenset({"EXPLAIN"})]
    assert ax["TWCCF"].formula == "Tw → Cc"
    assert not any(p["drop"] == ["GOODFEASIBLE", "MIDDLEKNOW"] for p in _named(molinism))
    tf = {tuple(p["drop"]): p for p in _named(time_fatalism)}
    boe, ock = tf[("INTIME", "PASTTRUTH")], tf[("PASTBELIEF", "PASTTRUTH")]
    assert "Boethius" in export.source_text(boe) and "Ockham" not in boe["name"]
    assert "Plantinga 1986" in export.source_text(ock) and "Boethius" not in export.source_text(ock)
    assert ax["PASTBELIEF"].formula == "Ot → Hb" and ax["INTIME"].formula == "Y → Ot"


# Encoding batch B3: ethics (2026-11-29).
def test_b3_ethics_encoding():
    """Moral realism has a direct claim and quasi-realism keeps it; doing and allowing is a claim
    that clashes with turning; Thomson 1971 holds 'most cases', Boonin 'all early abortions';
    secular views reject GODNEED in the logic; see-marks and holders sit where they belong."""
    import abortion, animals, double_effect, ethics, export, meaning_of_life, metaethics, population
    from lattice import conflicts
    from plain import PLAIN
    from reasons import REASONS
    found = lambda m: {frozenset(c) for c in conflicts(m.AXIOMS, list(m.ATOMS))}
    by = lambda m: {tuple(p["drop"]): p for p in _named(m)}
    me = by(metaethics)
    assert "MORALFACTS" in [a.id for a in metaethics.AXIOMS]
    assert me[("COGNIT", "KNOWREQ", "OPENQ")]["name"].startswith("quasi-realism")
    assert "Blackburn 1993" in export.source_text(me[("COGNIT", "KNOWREQ", "OPENQ")])
    assert frozenset({"MORALFACTS", "NATONLY", "OPENQ"}) in found(metaethics)
    assert "strict internalism" in next(a for a in metaethics.AXIOMS if a.id == "INTERNAL").claim
    assert frozenset({"DDASWITCH", "DOINGALLOWING", "SWITCH"}) in found(double_effect)
    assert not any("Foot 1967" in export.source_text(p) for p in _named(double_effect))
    ab = by(abortion)
    assert ab[("KILLWRONGCASES", "KILLWRONGMOST", "PERMISSIBLE", "PERSONVIEW")]["name"].startswith("the bodily rights argument")
    assert export.source_text(ab[("KILLWRONGCASES", "KILLWRONGMOST", "PERMISSIBLE", "PERSONVIEW")]) == "Thomson 1971"
    assert export.source_text(ab[("KILLWRONG", "KILLWRONGCASES", "KILLWRONGMOST", "PERSONVIEW")]) == "Boonin 2003"
    assert not getattr(meaning_of_life, "REJECTS", None)
    assert frozenset({"GODNEED", "GODVALUE", "NOGODVALUE"}) in found(meaning_of_life)
    for p in _named(meaning_of_life):
        assert ("GODNEED" in p["drop"]) == ("Cottingham 2003" not in export.source_text(p)), p
    act = by(ethics)[("CONSTRAINTS", "NODEMAND", "NOPUSH")]
    assert "see Sidgwick 1907" in export.source_text(act) and "see Smart 1973" in export.source_text(act)
    assert frozenset({"NONIDENTITY"}) not in population.LABELS
    for p in _named(population):
        assert ("Parfit 2017" in export.source_text(p)) <= ("ACTCONS" in p["drop"]), p
    for p in _named(animals):
        assert ("Regan 1983" in export.source_text(p)) <= ("LACTOOVO" in p["drop"]), p
    for c in ("DOINGALLOWING", "DDASWITCH", "KILLWRONGMOST", "GOODSAMARITAN", "MEANINGGOD", "GODVALUE",
              "NOGODVALUE"):
        assert c in PLAIN and {"for", "against", "read"} <= set(REASONS[c]), c


# Encoding batch B2: mind and science (2026-11-29).
def test_encoding_b2_mind_science():
    """Textbook profiles land on their named positions after the B2 splits: preparation
    independence (PBR), some vs all selection on genes, the two links of FUNCCOMP, two notions
    of overdetermination (Bennett), corroboration (Popper vs Hume), the epistemic PMI and
    structural realism (Worrall); no named main view without holders in mind; no "(contested"
    in claim texts; plain lines and reasons for the new claims."""
    import export
    import induction
    import lucas_penrose
    import mind
    import quantum
    import science
    import selection
    from plain import PLAIN
    from reasons import REASONS

    def at(mod, drop):
        return next(p for p in export.debate(mod)["positions"] if p["drop"] == sorted(drop))

    def named(mod, drop, prefix, holder):
        p = at(mod, drop)
        assert p.get("named") and p["name"].startswith(prefix) and p.get("plain"), (mod.__name__, p)
        assert holder in export.source_text(p), (mod.__name__, p)
        return p
    ax = {a.id: a for m in (quantum, selection, lucas_penrose, mind, induction, science) for a in m.AXIOMS}
    assert ax["PSIONTIC"].formula == "We ∧ Qd → ¬Os" and ax["PREPINDEP"].formula == "Qd"
    named(quantum, ["COMPLETE", "PREPINDEP"], "epistemic view with real states beneath it", "Leifer 2014")
    assert not export.source_text(at(quantum, ["COMPLETE", "PSIONTIC"]))
    assert ax["BOOKKEEPING"].formula == "Gh → Ok" and ax["NOGENESELECTION"].formula == "¬Gj"
    named(selection, ["BOOKKEEPING", "NOGENESELECTION"], "the gene's-eye view", "Dawkins 1982")
    org = named(selection, ["OUTLAWSELECTION", "REPLICATORS"], "the organism view", "Mayr 1997")
    multi = named(selection, ["NOGENESELECTION", "REPLICATORS"], "multilevel selection", "Sober & Wilson 1998")
    assert "see Hull 1980" in export.source_text(multi) and "Hull" not in export.source_text(org)
    assert not any("groups" in p["name"] for p in export.debate(selection)["positions"] if "SOMEUNIT" in p["drop"])
    assert ax["FUNCCOMP"].formula == "Fn → Oa" and ax["CONSISTENTREASON"].formula == "Oa → Mc"
    named(lucas_penrose, ["CONSISTENTREASON"], "we are an inconsistent formal system", "Turing 1950")
    assert not export.source_text(at(lucas_penrose, ["FUNCCOMP"]))
    assert ax["GENUINEOVER"].formula == "O → Od" and ax["NOOVER"].formula == "¬Od"
    named(mind, ["GAP", "GENUINEOVER"], "non-reductive physicalism, compatibilist reply", "Bennett 2003")
    named(mind, ["GAP", "NOIDENTITY"], "reductive physicalism", "Papineau 2002")  # Kim's profile
    named(mind, ["CLOSURE", "NATONLY", "NATURAL"], "substance dualism", "Swinburne 1986")
    named(mind, ["BRIDGE", "CLOSURE", "NATONLY"], "interactionist dualism without agent causation", "Descartes 1641")
    assert all(export.split_label(v if isinstance(v, str) else v[0])[1] for v in mind.CORES.values())
    assert not any("(contested" in a.claim for a in ax.values())
    named(induction, ["CORROBORATION", "IBE", "INDUCTIONJ"], "inductive skepticism", "Hume 1739")
    named(induction, ["IBE", "INDUCTIONJ", "PREFERNEEDSIND"], "deductivism or falsificationism", "Popper 1972")
    named(science, ["NMA", "PMI", "REALISM", "REASONTOBELIEVE", "STRUCTURECONTENT"], "structural realism", "Worrall 1989")
    ce = named(science, ["IBE", "PMI", "REALISM", "REASONTOBELIEVE"], "constructive empiricism", "van Fraassen 1980")
    assert ce["extra"] == ["PMI"] and "PMIREASON" not in ce["drop"]
    named(science, ["PMI", "PMIREASON"], "the induction fails", "Magnus & Callender 2004")
    assert "Worrall" not in export.source_text(at(science, ["PASTFALSE"]))
    for c in ("PREPINDEP", "NOGENESELECTION", "CONSISTENTREASON", "GENUINEOVER", "CORROBORATION", "PREFERNEEDSIND",
              "NMASTRUCT", "STRUCTURECONTENT", "REASONTOBELIEVE", "PMIREASON"):
        assert c in PLAIN and {"for", "against", "read"} <= set(REASONS[c]) and REASONS[c]["read"], c


def test_b4_political_encoding():
    """Encoding batch B4: INCOMEDESERT, the two senses of pattern, the desert-free HARSHER,
    Hart apart from Rawls 1955, Harsanyi 1977, idea names on capital/capitalism/race cores."""
    import export
    import justice
    import punishment
    from bibliography import TITLES
    from lattice import conflicts
    ax = {a.id: a for m in (justice, punishment) for a in m.AXIOMS}
    assert "BASICINCOME" not in ax and ax["INCOMEDESERT"].formula == "Dd → De"
    assert "VEILPATTERN" not in ax and ax["VEILSTRUCTURE"].formula == "Vi → Bj"
    assert ax["STRUCTUREPATTERN"].formula == "Bj → Pp"
    assert "deserve" not in ax["HARSHER"].claim and ax["SCAPEGOAT"].formula == "Cs ∧ ¬Lt → Pi"
    found = {frozenset(c) for c in conflicts(punishment.AXIOMS, list(punishment.ATOMS))}
    assert frozenset({"PUNISH", "GROUNDS", "SCAPEGOAT", "NORETLIMIT", "NOSCAPEGOAT", "HARSHER",
                      "CONTROLDESERT", "CONTROLP"}) in found
    deb = {d["id"]: d for d in export.build()["debates"]}
    named = lambda i: {tuple(p["drop"]): p for p in deb[i]["positions"] if p.get("named")}
    pun = named("punishment")
    assert pun[("NOMEANS", "NOSCAPEGOAT")]["name"].startswith("act-consequentialist deterrence")
    assert "extra" not in pun[("NOMEANS", "NOSCAPEGOAT")]
    assert pun[("NOMEANS", "NORETLIMIT")]["name"].startswith("mixed theory")
    assert pun[("HARSHER", "PUNISH")]["name"].startswith("no punishment is justified")
    js = named("justice")
    assert js[("MERIT", "PATTERNED", "STRUCTUREPATTERN")]["name"].startswith("justice as fairness")
    assert js[("MERIT", "PATTERNED", "VEIL")]["name"].startswith("entitlement theory")
    harsanyi = [p for p in deb["veil"]["positions"] if p.get("named") and "expected (average)" in p["name"]]
    assert len(harsanyi) == 1 and "Harsanyi 1977" in export.source_text(harsanyi[0])
    assert "Harsanyi 1977" in TITLES
    for i, idea in [("capital", "deterrent retentionism"), ("capital", "the empirical reply"),
                    ("capitalism", "the community argument for socialism"),
                    ("capitalism", "the unequal-ownership account"), ("race", "the clinal view"),
                    ("race", "the ordinary-concept objection")]:
        assert any(p["name"].startswith(idea) or "; " + idea in p["name"]
                   for p in named(i).values()), (i, idea)
    law = named("law")
    assert export.source_text(law[("DISAGREENOTSOCIAL", "LEXINIUSTA", "PRINCIPLES", "RADBRUCH")]) == "Shapiro 2011; see Raz 1979"


def test_b6_housekeeping():
    """Encoding batch B6: readings, atom notes, wording, names, seminar clashes."""
    import dictionary
    import export
    import freewill
    import joint
    import seminar
    import wager
    from reasons import REASONS
    ids = {a.id for c in joint.CLUSTERS for a in c.AXIOMS}
    empty = sorted(c for c in ids if not REASONS.get(c, {}).get("read"))
    assert empty == ["LITERATURE", "LITERATUREPERCEPTION"], empty
    assert REASONS["NATONLY"]["read"].startswith("Papineau 1993, Philosophical Naturalism")
    notes = dictionary.atom_notes()
    for a in ["M", "Fk", "Tw", "Gi", "Ag"]:
        assert notes[a][0].startswith("Stronger than the usual source: "), a
    assert dictionary.POSSIBLE_NOTE in notes["Mz"] and dictionary.WE_NOTE in notes["L"]
    assert dictionary.TRAVELLER_NOTE in notes["Gu"] and "In" in notes
    assert export.build()["atomNotes"] == notes
    assert "characteristically" not in dictionary.ATOMS["Vr"]
    assert "two or more places" in dictionary.ATOMS["Wh"] and "would" not in dictionary.ATOMS["Pu"]
    assert not any("hard incompatibilism or" in v for v in freewill.LABELS.values())
    assert not any("grounds" in v for v in wager.LABELS.values())
    assert set(seminar.CLASHES) == set(seminar.SEMINAR)


def test_no_tests_after_main():
    """A test defined after the __main__ block never runs (one was once appended there)."""
    src = Path(__file__).read_text()
    assert "def test_" not in src[src.index("if __name__ == " + '"__main__"'):]


# Spot-check fixes, group Y (2026-11-29).
def test_spot_check_group_y():
    """Expert spot-check: selection cites no genic pluralists on the gene's-eye view and notes the
    one sense of "acts on"; Foley lands on "rational beliefs can be inconsistent"; BonJour keeps
    the analytic-synthetic line (variant core); concept origin is a side line; one plain line
    for the three further analyses; Goldman 1976/1979; structural realism and constructive
    empiricism leave REALISM open (consistent with what they keep); unsourced labels unnamed;
    Parfit without Baker's name; joined views marked combines; the "we" note shows once."""
    import apriori
    import contextualism
    import credence
    import export
    import identity
    import justice
    import knowledge_analysis
    import quantum
    import science
    import selection
    from dictionary import WE_NOTE, atom_notes
    from lattice import worlds
    from reasons import REASONS
    by = lambda mod: {tuple(p["drop"]): p for p in _named(mod)}
    gene = by(selection)[("BOOKKEEPING", "NOGENESELECTION")]
    assert "Sterelny" not in export.source_text(gene) and "Dawkins 1982" in export.source_text(gene)
    assert all(any("Hull 1980" in n for n in atom_notes()[a]) for a in ("Gj", "Ok"))
    foley = by(credence)[("BELIEFFIRST", "CONJCLOSE", "CONSISTENT")]
    assert foley["name"] == "rational beliefs can be inconsistent" and foley["extra"] == ["CONJCLOSE"]
    assert export.source_text(foley) == "Foley 1992; Christensen 2004"
    assert "Foley" not in export.source_text(by(credence)[("BELIEFFIRST", "CONJCLOSE")])
    assert "Moon & Jackson" in REASONS["BELIEFROUTE"]["for"] and "Moon" not in REASONS["BELIEFROUTE"]["against"]
    bj = by(apriori)[("APUNREV", "CONCEPTEMP", "EMPIRICISM", "REVISABLE")]
    assert bj["name"].startswith("moderate rationalism") and bj["extra"] == ["APUNREV"]
    assert "APDISTINCTION" not in bj["drop"] and "BonJour 1998" in export.source_text(bj)
    assert not [p for p in _named(apriori) if "; " in p["name"].split(" (")[0] or "concept" in p["name"]]
    assert all(len(p.get("also", [])) == 1 for p in _named(apriori))
    rel = by(knowledge_analysis)[("JTB", "KMENTAL", "NOBIV", "NOFALSELEMMA")]
    assert rel["plain"].count(". ") == 0 and "reliable process" in rel["plain"]
    data = export.build()
    assert not [t for t in (export.source_text(p) for d in data["debates"] for p in d["positions"]) if "Goldman 1967" in t]
    assert "knows that p entails q, and deduces q" in REASONS["KCLOSURE"]["for"]
    for key in science.SUSPENDS:
        p = next(p for p in _named(science) if set(key) <= set(p["drop"]) and p.get("suspends"))
        kept = [a for a in science.AXIOMS if a.id not in p["drop"]]
        for c in p["suspends"]:
            ax = next(a for a in science.AXIOMS if a.id == c)
            sat = lambda want: any(all(k.holds(w) for k in kept) and ax.holds(w) == want
                                   for w in worlds(list(science.ATOMS)))
            assert sat(True) and sat(False), (p["name"], c)
        assert p["suspends"] == ["REALISM"]
    assert not [p for p in export.debate(quantum)["positions"] if p["drop"] == ["MEASUREMENTPROBLEM"] and p.get("named")]
    assert not [p for p in _named(contextualism) if not export.source_text(p)]
    parfit = by(identity)[("ANIMAL", "BRAIN", "BRANCH", "IDMATTERS", "SOUL")]
    assert "constitution" not in parfit["name"] and "Baker" not in export.source_text(parfit)
    hybrid = by(justice)[("BASES", "LIBERTY")]
    assert hybrid.get("combines") and not by(justice)[("MERIT", "NOINTERFERE")].get("combines")
    assert data["onceNotes"] == [WE_NOTE]


# Spot-check fixes, group X (2026-11-29).
def test_spot_check_group_x():
    """Omniscience is conditional on bivalence (no open future with God knowing future acts);
    Kim's exclusion view keeps PRODUCTION; metaethics without "robust" and without literal
    "unnamed"; Bp is "in every case"; Plantinga holds the base free will defense and Swinburne
    the free will theodicy; nihilism unnamed (no sure holder); retributivism and Feinberg named in punishment."""
    import export, causation, time_fatalism, metaethics, abortion, theology, meaning_of_life, punishment
    from dictionary import ATOMS, atom_notes
    by = lambda m: {tuple(p["drop"]): p for p in export.debate(m)["positions"]}
    ax = {a.id: a for m in (time_fatalism, causation, abortion, punishment) for a in m.AXIOMS}
    assert ax["OMNISCIENT"].formula == "Y ∧ Bi → Fk"
    tf = by(time_fatalism)
    assert all(len(d) == 2 for d in tf if "BIVALENCE" in d), [d for d in tf if "BIVALENCE" in d]
    assert "Taylor 1962" in export.source_text(tf[("LEEWAY",)])
    kim = by(causation)[("NOCOMPETE", "SIMPLEDEP", "TRANSFER")]
    assert kim["name"] == "exclusion with difference-making causes: causes compete"  # sweep C3
    assert export.source_text(kim) == "cf. Kim 1998"
    assert "every other cause of it is also a sufficient cause" in ax["PRODUCTION"].claim
    me = by(metaethics)
    assert "robust" not in ATOMS["T"] and any("Blackburn 1993" in n for n in atom_notes()["T"])
    assert all(p["name"] != "unnamed" for p in me.values())
    assert not me[("BELIEFNOMOTIVE", "OPENQ")].get("named")
    assert "for any reason" in ATOMS["Bp"] and "in every case" in ax["KILLWRONG"].claim
    th = export.debate(theology)["positions"]
    base = next(p for p in th if p.get("named") and p["name"] == "the free will defense; skeptical theism")
    assert "NOANGELS" in base["drop"] and "Plantinga 1974" in export.source_text(base)
    sw = by(theology)[("ALLFEASIBLE", "GRATUITOUS", "INSCRUTABLE", "LOVENOHIDING", "NATFREE", "NATONLY")]
    assert sw["name"] == "free will theodicy" and sw["sources"] == [{"view": "free will theodicy", "sources": "Swinburne 1998"}]
    for d, p in by(meaning_of_life).items():
        assert "meaning without God" not in p["name"]
        # nihilism stays unnamed: a named position needs a sure holder
        assert "MEANINGFUL" not in d or not p.get("named")
    pu = by(punishment)
    assert pu[("CONTROLP",)]["name"] == "retributivism: outcomes affect desert"
    assert export.source_text(pu[("CONTROLP",)]) == "Kant 1797; M. Moore 1997"
    assert "Feinberg 1965" in export.source_text(pu[("GROUNDS",)])
    assert ax["NOMEANS"].formula == "Cs → Rt" and "deserves it" in ax["NOMEANS"].claim


def test_audit_a_fixes():
    """Audit A (ten debates): sources on the named views, readable names and plain lines, the
    inert claims (CHANCE makes CHANCEBRUTE bite; DCTGOD and VIRTUEUNCODIFIABLE are links),
    TAXLABOUR without the forced-labour clause (left-libertarians drop it), a named place for
    social constructionism, a concrete necessary being, and the hole argument's rearrangement."""
    import export, finetuning, euthyphro, sleeping_beauty, particularism, wellbeing
    import communitarianism, selfownership, race_categories, sufficient_reason, spacetime
    from dictionary import ATOMS
    by = lambda m: {tuple(p["drop"]): p for p in export.debate(m)["positions"]}
    src = lambda m, d: export.source_text(by(m)[d])
    ax = {a.id: a for m in (euthyphro, sleeping_beauty, selfownership, race_categories,
                            sufficient_reason, spacetime, wellbeing) for a in m.AXIOMS}
    assert "Carter 1974" in src(finetuning, ("NOMULTIVERSE",)) and "Stenger 2011" in src(finetuning, ("FINETUNED",))
    eu = by(euthyphro)
    assert "Plato" in src(euthyphro, ("DCT",)) and "R. M. Adams 1973" in src(euthyphro, ("COMMANDARBITRARY", "DCTKNOW"))
    assert eu[("DCTKNOW", "NOTARBITRARY")]["name"].startswith("voluntarism, with moral knowledge")
    assert set(export.debate(euthyphro)["links"]) == {"DCTGOD"}
    assert set(export.debate(particularism)["links"]) == {"VIRTUEUNCODIFIABLE"}
    assert "lacked on Sunday" in ax["NOEVIDENCE"].claim and "Sunday" in ATOMS["Nv"]
    assert "Ross 1930" in src(particularism, ("HOLISM",))
    assert "Overvold 1980" in src(wellbeing, ("DESIRESTRANGER",)) and "Kraut 2007" in src(wellbeing, ("THREEVIEWS",))
    assert "for how well our lives go" in ax["MACHINEHD"].claim
    assert src(communitarianism, ("COMMONASSET", "CONSTITUTIVE")) == "see Nozick 1974"
    so = by(selfownership)
    assert "forced labour" not in ax["TAXLABOUR"].claim and ax["TAXLABOUR"].formula == "Ow → ¬Rd"
    assert "Steiner 1994" in export.source_text(so[("LOTTERYASSET", "TAXLABOUR")])
    rc = by(race_categories)
    assert ax["CONSERVE"].claim == "We ought to use racial categories and keep their present meaning."
    assert {v["view"] for v in rc[("CARRIESESSENCE",)]["sources"]} == {"conservation", "social constructionism"}
    assert rc[("NOESSENCE",)]["name"] == "racial essentialism: racial essences exist" and "sources" not in rc[("NOESSENCE",)]
    assert not rc[("DROPFALSE", "FALSEBELIEF")].get("named") and not rc[("FALSEBELIEF", "NOREVISION")].get("named")
    sr = by(sufficient_reason)
    assert all(p.get("plain") for p in sr.values()) and all(p.get("plain") for p in by(spacetime).values())
    assert sr[("CHANCE", "CONTINGENCY")]["name"] == "necessitarianism: no fact is contingent"
    assert "Leibniz 1714" in export.source_text(sr[("NECESSITATION", "NONECESSARYBEING")])
    assert any("CHANCEBRUTE" in d for d in sr) and "concrete" in ATOMS["Nb"]
    st = by(spacetime)
    assert "Earman 1989" in src(spacetime, ("BUCKET",)) and "Clarke 1717" in src(spacetime, ("HOLE", "SHIFTNOREASON"))
    assert "rearranged" in ax["SHIFTDISTINCT"].claim and "region" in ax["HOLE"].claim
    assert "globes" in ax["ABSOLUTEROTATION"].claim and len(st) == 7


# Entities whose existence some claim of the atlas denies or leaves open. A claim that says
# something of one of them, unconditionally and negatively, presupposes it ("God does not perceive
# X" when there may be no God). Such claims say "There is no God who ..." or put it in an if-clause.
CONTESTED = r"(God|God's|souls?|moral facts?|propositions?|universals?|abstract objects?|tropes?|the future|the past)"
NEGATED = re.compile(r"^" + CONTESTED + r"\b[^:,]*?\b(does not|do not|is not|are not|cannot|has no|have no|lacks?|never)\b",
                     re.IGNORECASE)


def test_no_presupposing_negations():
    import joint
    from dictionary import ATOMS
    from plain import PLAIN
    texts = {a.id: a.claim for c in joint.CLUSTERS for a in c.AXIOMS}
    texts |= {"plain " + c: t for c, t in PLAIN.items()} | {"atom " + a: t for a, t in ATOMS.items()}
    bad = {k: t for k, t in texts.items() if NEGATED.match(t)}
    assert not bad, bad
    assert texts["NOPERCEIVER"].startswith("No mind that is not a creature perceives")
    assert texts["GODNONNAT"].startswith("If God exists,") and texts["SOULNOTPSY"].startswith("If we are souls,")


def test_sweep_c1_fixes():
    """Sweep C1: Searle off strong AI; IIT and biological naturalism share the physical make-up
    drop; Machery et al. 2017 (not Machery 2017) on stable intuitions; Williamson rejects
    methodological naturalism; Roemer 1985 replaces Cohen on the unequal-ownership account;
    EXPLOITATION says "wrongly"; contextualism is an also line; Reichenbach, Goodman and
    von Neumann hold their rows."""
    import capitalism
    import epistemology
    import export
    import induction
    import metaphilosophy
    import other_minds
    import quantum

    def named(mod, drop):
        d = export.debate(mod)
        return next(p for p in d["positions"] if p.get("named") and set(drop) <= set(p["drop"])
                    and set(p["drop"]) - set(p.get("extra", [])) == set(drop))

    def views(p):
        return {v["view"]: v["sources"] for v in p.get("sources", [])}
    assert views(named(other_minds, ["BIOLOGICALVIEW", "IIT", "ANALOGY"]))["strong AI"] == "Chalmers 1996; Dennett 1991"
    iit = views(named(other_minds, ["CORTEX", "ORGANIZATIONALINVARIANCE"]))
    assert iit["biological naturalism"] == "Searle 1992" and "Tononi 2004" in iit["integrated information theory"]
    meta = named(metaphilosophy, ["INTUITIONAPRIORI", "VARIATION"])
    assert meta["extra"] == ["METHODNATURALISM"] and "Machery 2017" not in export.source_text(meta)
    assert "Machery 2017" in export.source_text(named(metaphilosophy, ["INTUITIONEVIDENCE"]))
    roemer = views(named(capitalism, ["CALCULATION", "EXPLOITOWN"]))
    assert roemer["the unequal-ownership account of exploitation"] == "Roemer 1982; Roemer 1985"
    assert "wrongly take" in next(a.claim for a in capitalism.AXIOMS if a.id == "EXPLOITATION")
    for other in ["EPISTREAL", "EPNONNAT", "NATONLY"]:
        also = named(epistemology, ["NOBIV", other])["also"]
        assert also == [{"text": "contextualism: in ordinary contexts we know we are not brains in vats",
                         "sources": "DeRose 1995; Lewis 1996"}]
    assert views(named(induction, ["NOINDJUST"]))["pragmatic vindication"] == "Reichenbach 1938"
    assert "Goodman 1955" in views(named(induction, ["NEEDSNONCIRC"]))["dissolution"]
    assert views(named(quantum, ["LINEAR"]))["collapse postulate"] == "von Neumann 1932"


def test_sweep_c2_fixes():
    """Sweep C2: drops that reject a proven claim without a holder stay unnamed (INVERTEDQUALIA,
    KNOWABILITY, EXCLUSION, FIXNOLEEWAY, TRAGEDYPLEASURE, LITERATUREPERCEPTION, KNOWNEEDSIDEA);
    Tennant/Dummett on EPISTEMICKNOWABLE; Parfit, Block and Chalmers off views they reject;
    PRODUCTION without "causes compete"; NEEDIDEAL independent; new named views (rule
    consequentialism, ideal theory read as transcendental, strict natural law, Putnam)."""
    import export, perception, truth_theories, survival, machine_minds, mind, time_fatalism
    import ethics, ideal, law, skeptic_responses, aesthetic_experience, necessity, causation
    from depth import AXIOM_KIND
    by = lambda m: {tuple(p["drop"]): p for p in export.debate(m)["positions"]}
    views = lambda p: {v["view"]: v["sources"] for v in p.get("sources", [])}
    for m, drop in [(truth_theories, ("KNOWABILITY",)), (time_fatalism, ("FIXNOLEEWAY",)),
                    (aesthetic_experience, ("TRAGEDYPLEASURE",)), (aesthetic_experience, ("LITERATUREPERCEPTION",)),
                    (necessity, ("KNOWNEEDSIDEA",)), (mind, ("EXCLUSION", "GAP"))]:
        assert not by(m)[drop].get("named"), (m.__name__, drop)
    assert not any(p.get("named") and "INVERTEDQUALIA" in p["drop"] for p in by(perception).values())
    assert views(by(truth_theories)[("EPISTEMICKNOWABLE",)]) == {"epistemic": "Tennant 1997; Dummett 2001"}
    narrow = [views(p)["narrow psychological criterion"] for d, p in by(survival).items() if "REPLICACONTINUOUS" in d and p.get("named")]
    assert narrow and all(s == "see Unger 1990" for s in narrow), narrow
    chalmers = by(machine_minds)[("CHINESEROOM", "FUNCTIONALISM", "PHYSICALISM")]
    assert chalmers["extra"] == ["CHINESEROOM"] and "Chalmers 1996" in export.source_text(chalmers)
    assert "see Block 1978" in export.source_text(by(machine_minds)[("FUNCAI", "ZOMBIEPOSS")])
    md = by(mind)
    assert not md[("CLOSURE", "MINDNAT", "NATURAL")].get("named") and not md[("MINDNAT", "NATURAL", "PRODUCTION")].get("named")
    # Final fixes B: Chalmers 1996 accepts closure; the closure-denying version has its own name, no source.
    nid = md[("BRIDGE", "CLOSURE", "MINDNAT")]
    assert nid["name"] == "naturalistic interactionist dualism" and "Chalmers" not in export.source_text(nid)
    assert "Chalmers 1996" in export.source_text(md[("BRIDGE", "MINDNAT", "PRODUCTION")])
    prod = next(a for a in causation.AXIOMS if a.id == "PRODUCTION").claim
    assert "compete" not in prod and "exclusion principle" not in prod
    assert views(by(ethics)[("ACTCONS",)]) == {"non-consequentialism": "Kant 1785; Ross 1930",
                                               "rule consequentialism": "Hooker 2000"}
    assert AXIOM_KIND["NEEDIDEAL"][0] == "independent"
    idl = by(ideal)
    assert idl[("COMPARATIVE", "COMPLIANCE", "IDEOLOGY")]["name"].startswith(
        "ideal theory comes first: comparisons of justice need the ideal")
    assert views(by(law)[("AUTHORITYSOURCES", "POSITIVISM", "UNJUSTLAWS")]) == {
        "strict natural law": "Augustine c. 395; cf. Aquinas c. 1270"}
    assert "Putnam 1981" in export.source_text(by(skeptic_responses)[("BESTEXPLANATION", "THREESOURCES")])
    assert "Hume 1757" in export.source_text(by(aesthetic_experience)[("TRAGEDY",)])


def test_audit_b_fixes():
    """Audit B: claim texts (TIMETRAVEL, VERIFICATION, SETPLURALISM, idealism's Yp, NERVOUSSYSTEM),
    per-view sources (Vihvelin, Hawking, Bennett, Kant 1770, Schopenhauer, MacFarlane, Horgan, Levi,
    Jeffrey, Chalmers 2015, Hasker, Reid), Kant's B pages as 1787, conscious_beings' side questions."""
    import export, idealism, newcomb, panpsychism, conscious_beings, transcendental, metaontology, continuum
    from depth import AXIOM_KIND
    from dictionary import ATOMS
    ax = {a.id: a for m in (idealism, conscious_beings, transcendental, continuum) for a in m.AXIOMS}
    by = lambda m: {tuple(p["drop"]): p for p in export.debate(m)["positions"]}
    views = lambda p: {v["view"]: v["sources"] for v in p.get("sources", [])}
    assert ATOMS["Yp"].startswith("some mind that is not a creature") and AXIOM_KIND["PERCEIVERISGOD"][0] == "independent"
    assert ax["NERVOUSSYSTEM"].formula == "¬Vp" and "Aa" not in ax["NERVOUSSYSTEM"].formula
    assert ax["HUMILITY"].sources.startswith("Kant 1787") and ax["GEOMETRY"].sources.startswith("Kant 1787")
    assert "Trendelenburg 1840" in ax["ONLYFORMS"].sources and "Hamkins 2012" == ax["SETPLURALISM"].sources
    assert views(by(metaontology)[("EASY", "VARIANCE", "VERIFICATION")])["epistemicism"] == "Bennett 2009"
    nc = by(newcomb)
    assert views(nc[("DOMINANCE",)]) == {"evidential theory": "Ahmed 2014", "backtracking counterfactuals": "Horgan 1981"}
    assert not nc[("DOMINANCETWOBOX",)].get("named") and "Levi 1975" in export.source_text(nc[("RELIABLEPREDICTOR",)])
    pp = by(panpsychism)
    assert views(pp[("NOEMERGENCE",)]) == {"panprotopsychism": "Chalmers 2015", "emergent dualism": "Hasker 1999"}
    assert "Goff" not in export.source_text(pp[("COMBINATIONPROBLEM",)])
    assert "Reid 1785" in export.source_text(by(idealism)[("VEILOFIDEAS",)])
    cb = [p for p in export.debate(conscious_beings)["positions"] if p.get("named")]
    assert cb and all(p["name"] in {"first-order theory of consciousness", "higher-order thought theory",
                                    "higher-order theory: newborns and cats are not conscious"} for p in cb)
    for m in (idealism, newcomb, panpsychism, conscious_beings, transcendental, metaontology, continuum):
        for p in export.debate(m)["positions"]:
            assert not (p.get("named") and "PERCEIVERISGOD" in p["drop"]), p["name"]


def test_named_positions_have_plain():
    """Every named position in site/data.js has a plain line."""
    import json
    import export
    data = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])
    missing = [(d["id"], p["name"]) for d in data["debates"]
               for p in d["positions"] if p.get("named") and not p.get("plain")]
    assert not missing, missing


def test_sweep_c3_fixes():
    """Sweep C3: resemblance nominalism (variant of trope theory, also rejects ACTUALISM);
    Russellian monism without phenomenal concepts; the ignorance hypothesis; Kim 2005 on production
    and exclusion, the process theory its variant; Lewis 1980 on local identity; relativism with
    constructivism; Gould 1980; RPINITIATES conditional; Hattiangadi off the use theory."""
    import export, properties, hard_problem, causation, interlevel, metaethics
    import selection, libet, rules
    by = lambda m: {tuple(p["drop"]): p for p in export.debate(m)["positions"]}
    views = lambda p: {v["view"]: v["sources"] for v in p.get("sources", [])}
    rn = by(properties)[("ACTUALISM", "RESEMBLANCEREGRESS")]
    assert rn["named"] and rn["extra"] == ["ACTUALISM"] and views(rn) == {"resemblance nominalism": "Rodriguez-Pereyra 2002"}
    assert ("RESEMBLANCEREGRESS",) in by(properties)
    hp = by(hard_problem)
    assert views(hp[("DEBUNKING", "NOINTRINSICNATURES", "PHENOMENALCONCEPTS")]) == {"monism about intrinsic natures": "Russell 1927; Goff 2017"}
    assert "Goff" not in export.source_text(hp[("DEBUNKING", "MASTERARGUMENT", "NOINTRINSICNATURES")])
    assert views(hp[("DEBUNKING", "STRUCTURE")]) == {"the ignorance hypothesis": "Stoljar 2006"}
    ca = by(causation)
    assert views(ca[("DIFFMAKING", "SIMPLEDEP")]) == {"production and exclusion": "Kim 2005"}
    assert ca[("DIFFMAKING", "PRODUCTION", "SIMPLEDEP")]["extra"] == ["PRODUCTION"]
    assert not any("Kim 2005" in export.source_text(p) for d, p in ca.items() if "NOCOMPETE" in d)
    il = by(interlevel)
    assert "Lewis" not in export.source_text(il[("MULTIPLEREALIZATION",)])
    assert "Lewis 1980" in export.source_text(il[("IDENTITYREDUCES",)])
    me = by(metaethics)[("INTERNAL", "KNOWREQ", "MORALFACTS")]
    assert me["name"].startswith("constructivism or relativism") and "Harman 1975" in export.source_text(me)
    assert "agreements" in me["plain"]
    assert all("Gould 1984" not in export.source_text(p) for p in export.debate(selection)["positions"])
    rp = next(a for a in libet.AXIOMS if a.id == "RPINITIATES")
    assert rp.claim.startswith("If the readiness potential starts") and rp.formula == "Lb → ¬Cw"
    assert "Hattiangadi" not in export.source_text(by(rules)[("NORMATIVITY",)])


def test_sweep_c4_fixes():
    """Sweep C4: forms plain lines; Frege named on logicism (foundations) and on analytic a priori
    mathematics (apriori); Temkin/Parfit 2016; desert-based justice; INDISPEXIST and FORMALISM
    texts; Armstrong 1973 and the defeasibility analysis; law eliminativism (variant core)."""
    import export, forms, foundations, population, justice, mathematics, knowledge_analysis
    import apriori, laws
    by = lambda m: {tuple(p["drop"]): p for p in export.debate(m)["positions"]}
    views = lambda p: {v["view"]: v["sources"] for v in p.get("sources", [])}
    assert all(p.get("plain") for p in export.debate(forms)["positions"] if p.get("named"))
    fd = by(foundations)[("FORMALISM", "INTUITIONISM", "LOGICNOEXISTENCE", "SETFOUNDATION", "STRUCTURALISM")]
    assert fd["name"].startswith("logicism: arithmetic is logic") and "infinitely many" in fd["plain"]
    assert views(fd) == {"logicism": "Frege 1884", "neo-logicism": "C. Wright 1983; Hale & Wright 2001"}
    claim = lambda m, i: next(a for a in m.AXIOMS if a.id == i)
    fm = claim(foundations, "FORMALISM")
    assert "not every mathematical object" not in fm.claim and fm.formula == "Fg ∧ ¬Nt ∧ ¬Us"
    ix = claim(mathematics, "INDISPEXIST")
    assert ix.claim.endswith("abstract mathematical objects exist.") and ix.formula == "Ix ∧ Sr → Ao"
    pt = by(population)[("AXIOLOGYTRADEOFF", "PERSONAFFECT")]
    assert pt["named"] and views(pt) == {"the theorem's assumptions fail": "Temkin 2012; Parfit 2016"}
    ds = by(justice)[("BASES", "NOINTERFERE")]
    assert views(ds) == {"desert-based justice": "Sher 1987; Miller 1999"} and ds["plain"]
    ka = by(knowledge_analysis)[("JTB", "KMENTAL", "NOBIV", "NOFALSELEMMA")]
    assert "Goldman 1979" not in export.source_text(ka) and "defeater" in ka["plain"]
    ap = by(apriori)[("CONCEPTEMP", "MATHSYNTHETIC", "REVISABLE")]
    assert views(ap) == {"logicism": "Frege 1884", "logical empiricism": "Ayer 1936"}
    lw = by(laws)
    assert lw[("GOVERNING", "SUMMARYLAWS")]["extra"] == ["GOVERNING"]
    assert views(lw[("GOVERNING", "SUMMARYLAWS")]) == {"no laws of nature": "van Fraassen 1989; Mumford 2004"}
    assert lw[("SUMMARYLAWS",)]["name"] == "governing laws"


# Sharing: one Send, thread links, landing, payoff, previews (2026-11-29).
def test_debate_stub_pages():
    """Every debate has its preview page site/d/<id>.html, in step with data.js: og:title is the
    question, og:description the summary (round 45: at most 200 characters), twitter:card summary, a canonical link, and an
    immediate redirect to ../index.html that keeps the link's hash (else #/debate/<id>)."""
    import json
    from html import escape
    import export
    import stubs
    data = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])
    for d in data["debates"]:
        page = stubs.DIR / f"{d['id']}.html"
        assert page.exists(), f"missing {page}: run uv run export.py"
        html = page.read_text()
        assert html == stubs.stub(d), f"{page} is stale: run uv run export.py"
        assert f'<meta property="og:title" content="{escape(d["question"])}">' in html
        short = stubs.preview_text(d["summary"])  # round 45: at most 200 characters, cut at a word with «…»
        assert f'<meta property="og:description" content="{escape(short)}">' in html
        assert len(short) <= 200 and (short == d["summary"] or short.endswith("…") and d["summary"].startswith(short[:-1])
                                      and d["summary"][len(short) - 1] in " ,;:.—-"), (d["id"], short)
        assert '<meta name="twitter:card" content="summary">' in html
        assert f'<link rel="canonical" href="{d["id"]}.html">' in html
        assert (f'q.set("loading", {json.dumps(d["title"])}); q.set("d", "{d["id"]}");\nlocation.replace("../index.html?" + q + (location.hash.length > 1 ? '
                f'location.hash : "#/debate/{d["id"]}"));') in html  # round 33: the title for the loading line
        assert stubs.target(d["id"]) == f"../index.html#/debate/{d['id']}"



def test_round45_preview_text_home_tags_and_404():
    """Round 45 (live crawl): previews cut at a word; home has plain description, og and twitter tags and no
    inline search handlers (input.js starts them and searches what was typed while loading); site/404.html
    says the page does not exist and links back to the search, with the site's style sheet and no script."""
    import stubs
    long = "Free will " * 40
    cut = stubs.preview_text(long.strip())
    assert len(cut) <= 200 and cut.endswith("will…") and stubs.preview_text("Short.") == "Short."
    assert stubs.preview_text("a" * 195 + " bc, efgh ijkl") == "a" * 195 + " bc…"
    site = Path(__file__).parent / "site"
    page = (site / "index.html").read_text()
    head = page[:page.index("</head>")]
    # LinkedIn's Post Inspector (2026-12-07): a description of 100 characters or more, and an og:image (site/og.png,
    # 2400x1254, a designed card: the name, one line and the search box).
    text = ("Answer short claims on a debate, find any contradictions in your own views, and send one link to see "
            "exactly where you and others differ.")
    assert len(text) >= 100
    for tag in (f'<meta name="description" content="{text}">', '<meta property="og:type" content="website">',
                '<meta property="og:site_name" content="A White Whale">', '<meta property="og:title" content="A White Whale">',
                f'<meta property="og:description" content="{text}">', '<meta property="og:url" content="https://awhitewhale.com/">',
                '<meta property="og:image" content="https://awhitewhale.com/og.png?v=card">', '<meta property="og:image:width" content="2400">',
                '<meta property="og:image:height" content="1254">', '<meta name="twitter:card" content="summary_large_image">',
                '<meta name="twitter:image" content="https://awhitewhale.com/og.png?v=card">'):
        assert tag in head, tag
    png = (site / "og.png").read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n" and int.from_bytes(png[16:20], "big") == 2400 and int.from_bytes(png[20:24], "big") == 1254
    assert "oninput" not in page and "onkeydown" not in page
    js = (site / "input.js").read_text()
    assert "searchBox.addEventListener('input'" in js and "searchBox.addEventListener('keydown'" in js
    assert js.index("nav.ready = true;") < js.index("if (searchBox.value.trim()")
    assert "route.load();\nloadSavedConcepts();" in js and (site / "CNAME").read_text().strip() == "awhitewhale.com"
    nf = (site / "404.html").read_text()
    assert '<link rel="stylesheet" href="/style.css">' in nf and "<script" not in nf
    assert '<h1 class="name">This page does not exist.</h1>' in nf and '<a class="quiet back" href="/">← Search</a>' in nf


def test_round46_projector_for_the_visit_and_no_conflict_markers():
    """Round 46 (security L5): projector mode lasts for the visit (sessionStorage), so a prank #/projector link
    cannot leave a visitor in it; the first paint reads the same store; the old remembered setting is dropped.
    No merge conflict markers are left in the notes or the site."""
    site = Path(__file__).parent / "site"
    page, js = (site / "index.html").read_text(), (site / "input.js").read_text()
    assert "projector = sessionStorage.atlasProjector" in page and "localStorage.atlasProjector" not in page
    assert "delete localStorage.atlasProjector;" in js and "sessionStorage.atlasProjector = on ? '1' : '';" in js
    assert js.count("localStorage.atlasProjector") == 1 and "!!sessionStorage.atlasProjector || matchMedia" in js
    assert 'http-equiv="Content-Security-Policy"' in page
    files = [Path(__file__).parent / "NOTES.md"] + sorted(site.glob("*.js")) + sorted(site.glob("*.html")) + [site / "style.css"]
    for f in files:
        assert not re.search(r"^(<{7}|={7}|>{7})( |$)", f.read_text(), re.M), f


def test_party_stub_page():
    """Old invite links lead with site/d/party.html (round 38: chats showed no preview; the party is
    gone since 2026-12-02, the page stays for links already sent): og:title and og:description,
    twitter:card summary, a canonical link, and an immediate redirect to ../index.html that keeps the
    link's hash (#party=...)."""
    import stubs
    page = stubs.DIR / "party.html"
    assert page.exists(), "missing site/d/party.html: run uv run export.py"
    html = page.read_text()
    assert html == stubs.party_stub(), "site/d/party.html is stale: run uv run export.py"
    assert '<meta property="og:title" content="A friend&#x27;s answers on A White Whale">' in html
    assert f'<meta property="og:description" content="{stubs.PARTY_TEXT}">' in html
    assert '<meta name="twitter:card" content="summary">' in html
    assert '<link rel="canonical" href="party.html">' in html
    assert 'location.replace("../index.html" + location.search + location.hash);' in html


# Rename to A White Whale (2026-11-30).
def test_public_name_no_github():
    """The site's public name is A White Whale: no file of site/ (test pages aside) holds "github"
    or the old name, and every preview page (d/*.html) names the site in og:site_name and its title."""
    site = Path(__file__).parent / "site"
    for f in site.rglob("*"):
        if f.is_file() and not f.name.startswith("test"):
            text = f.read_text(errors="ignore")
            assert "github" not in text.lower(), f"{f} names github"
            assert "Atlas of arguments" not in text, f"{f} uses the old name"
    pages = sorted((site / "d").glob("*.html"))
    assert len(pages) > 100
    for page in pages:
        html = page.read_text()
        assert '<meta property="og:site_name" content="A White Whale">' in html, f"{page}: og:site_name"
        assert "A White Whale" in html.split("<title>")[1].split("</title>")[0], f"{page}: title"


# Argument search and Send now (2026-12-01).
def test_everyday_phrasings():
    """Every debate has 8 to 15 everyday phrasings (phrasings.py): short, plain, lower case, unique
    within the debate (case-insensitive) and never in two debates; export.py writes them per debate."""
    import joint
    from phrasings import PHRASINGS
    ids = [m.__name__ for m in joint.CLUSTERS]
    assert sorted(PHRASINGS) == sorted(ids), set(PHRASINGS) ^ set(ids)
    seen = {}
    for d, lines in PHRASINGS.items():
        assert 8 <= len(lines) <= 15, (d, len(lines))
        keys = [" ".join(x.lower().split()) for x in lines]
        assert len(set(keys)) == len(keys), (d, [k for k in keys if keys.count(k) > 1])
        for x, k in zip(lines, keys):
            assert x == x.strip() and x == x.lower() and len(x) <= 60 and re.fullmatch(r"[a-z0-9' ]+", x), (d, x)
            assert seen.setdefault(k, d) == d, f"{x!r} in {seen[k]} and {d}"
    import json
    import export
    debates = json.loads(export.OUT.read_text()[len("const ATLAS = "):-2])["debates"]
    assert all(x["phrasings"] == list(PHRASINGS[x["id"]]) for x in debates)


# Where definitions end (2026-12-01).
OLD_CONCEPTS = [
    "moral responsibility", "harm", "justice of a society", "desert of income", "consent to an act",
    "well-being (what benefits a person)", "person (bearer of a right to life)", "woman", "man", "virtuous agent",
    "free will", "person", "physical", "God", "cause", "conscious being", "property", "knowledge",
    "justification", "truth", "meaningful", "a priori"]


def test_word_readings():
    """The word popover's readings: the concepts exist, keep their order (share links carry a concept's index,
    so new ones come last), name their debates (one per reading, or None) and say only what their formulas
    say; every contested word says what is debated, without banned words."""
    import joint
    import vocabulary as v
    from engine import atoms as fo
    from engine.logic import check, parse
    from engine.primitives import PREDICATES
    names = list(fo.CONCEPTS)
    assert names[:len(OLD_CONCEPTS)] == OLD_CONCEPTS, names
    assert names[len(OLD_CONCEPTS):] == ["morally right", "morally wrong", "what one ought to do", "law of nature"]
    labels = {n: [label for label, _, _ in fo.CONCEPTS[n]] for n in names[len(OLD_CONCEPTS):]}
    assert labels["morally right"] == [
        "outcomes: no option open to the agent has a better outcome", "moral rules: it violates no moral rule",
        "virtue: every virtuous agent who has the option chooses it", "divine command: God commands it"]
    assert [x.split(":")[0] for x in labels["what one ought to do"]] == ["reasons first", "value first", "ought first"]
    sig = {n: row[0] for n, row in PREDICATES.items()}
    for n in labels:
        for _, var, f in fo.CONCEPTS[n]:
            assert check(parse(f), sig) == [f"free variable {var}"], (n, f, check(parse(f), sig))
    clusters = {m.__name__ for m in joint.CLUSTERS}
    for word, concepts in v.WORD_READINGS.items():
        assert word in v.PRIMITIVES and all(c in fo.CONCEPTS for c in concepts), word
    for c, ids in v.READING_DEBATES.items():
        assert len(ids) == len(fo.CONCEPTS[c]) and all(i is None or i in clusters for i in ids), c
    assert {c for cs in v.WORD_READINGS.values() for c in cs} == set(v.READING_DEBATES)
    assert set(v.DEBATED) <= (v.LOADED | set(v.WORD_READINGS)) & set(v.PRIMITIVES)
    texts = [x for ls in labels.values() for x in ls] + list(v.DEBATED.values()) + [v.DEBATED_DEFAULT]
    texts += [label for cs in v.WORD_READINGS.values() for c in cs for label, _, _ in fo.CONCEPTS[c]]
    assert not banned_hits(texts), banned_hits(texts)


# Doctrine names that exclude each other: every two members of a group are
# incompatible under the atlas's own definitions (dictionary.TERMS). The namer
# joins single-drop labels, so a doctrine name in one label and a rival name in
# another give a self-contradicting position name ("atheism, theism"). Leave
# out words with several senses (realism, naturalism, internalism, pluralism,
# libertarianism): their pairs need not clash.
EXCLUSIVE = [
    ("theism", "atheism"),  # God exists / God does not exist
    ("physicalism", "dualism", "idealism"),  # all supervenes on the physical / mind a distinct kind / all mental
    ("illusionism", "dualism"),  # no phenomenal consciousness / consciousness is non-physical (atlas dualism labels)
    ("epiphenomenalism", "interactionism"),  # mental states cause no physical events / they cause some
    ("compatibilism", "incompatibilism"),
    ("presentism", "growing block", "eternalism"),  # only present / past and present / all times real
    ("A-theory", "B-theory"),  # objective present / no objective present
    ("endurantism", "perdurantism"),
    ("cognitivism", "non-cognitivism"),
    ("foundationalism", "coherentism"),
    ("platonism", "nominalism"),  # abstract objects exist / none exist
    ("contextualism", "invariantism"),  # about 'knows'
]


def doctrines(part):
    """The EXCLUSIVE terms named in one name part (whole words; a hyphen joins words, so
    "non-cognitivism" does not name cognitivism and "atheism" does not name theism)."""
    terms = {t for group in EXCLUSIVE for t in group}
    return {t for t in terms if re.search(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", part, re.I)}


def rivals(a, b):
    """True if some EXCLUSIVE group holds both terms."""
    return any({a, b} <= set(group) for group in EXCLUSIVE)


def clashes(parts):
    """Pairs of rival doctrines that two different parts name, unless one part names both
    (as a disjunction like "presentism or growing block")."""
    named = [doctrines(p) for p in parts]
    pairs = {(a, b) for i, x in enumerate(named) for j, y in enumerate(named) if i != j
             for a in x for b in y if a < b and rivals(a, b)}
    return sorted(p for p in pairs if not any(set(p) <= n for n in named))


def joined_parts(mod):
    """(drop set, name parts) of every position whose name joins two or more parts, with the
    drop sets export.debate names (maximal drops and their variant-core extras)."""
    import export
    ids = frozenset(a.id for a in mod.AXIOMS)
    for kept in positions(mod.AXIOMS, list(mod.ATOMS)):
        for added in [frozenset()] + export.variant_drops(mod, ids - kept):
            parts = mod.NAME.parts(ids - kept | added)
            if len(parts) > 1:
                yield ids - kept | added, parts


def test_joined_names_do_not_contradict():
    """No position name joins parts that name rival doctrines (EXCLUSIVE), e.g. a single-drop
    label "theism" joined with "atheism". Fix the label (ADDING_A_CLUSTER.md, Label rule)."""
    import joint
    hits = [(m.__name__, sorted(d), ", ".join(parts), clashes(parts))
            for m in joint.CLUSTERS for d, parts in joined_parts(m) if clashes(parts)]
    assert not hits, "\n".join(map(str, hits))


def test_label_pairs_do_not_contradict():
    """The same check from the data side: the name the namer gives to any two dropped claims
    of a debate names no rival doctrines. Site positions are minimal drop sets, but a reader
    can reject more (an atheist moral non-naturalist drops THEISM and NATONLY), and a single-drop
    label must stay true of everyone who drops that claim."""
    from itertools import combinations
    import joint
    hits = []
    for m in joint.CLUSTERS:
        for pair in combinations([a.id for a in m.AXIOMS], 2):
            parts = m.NAME.parts(frozenset(pair))
            if clashes(parts):
                hits.append((m.__name__, pair, ", ".join(parts), clashes(parts)))
    assert not hits, "\n".join(map(str, hits))


def test_word_senses_fit():
    """Each base word's gloss fits its uses in site/data.js, by a crude part-of-speech check
    (senses.py): a noun use («a right to …») needs a noun gloss, a verb use a verb gloss.
    A flag is either noise (senses.WORD_SENSES_OK, with the reason) or a real misfit that waits
    for a gloss fix (senses.WORD_SENSES_PENDING: reported on stderr, not failed). Both lists
    must stay current: a word that no longer trips the check leaves them."""
    import sys
    import senses
    import vocabulary
    hits = senses.misfits(senses.load_atlas(), vocabulary.PRIMITIVES)
    reviewed = senses.WORD_SENSES_OK.keys() | senses.WORD_SENSES_PENDING.keys()
    new = {w: hits[w][:3] for w in sorted(hits.keys() - reviewed)}
    assert not new, "gloss misfits (fix the gloss, or add to senses.WORD_SENSES_OK):\n" + \
        "\n".join(f"{w}: {vocabulary.PRIMITIVES[w]!r} {uses}" for w, uses in new.items())
    stale = sorted(reviewed - hits.keys())
    assert not stale, f"no longer flagged; remove from senses.py lists: {stale}"
    print(f"word senses: {len(senses.WORD_SENSES_PENDING)} pending gloss fixes "
          f"(senses.WORD_SENSES_PENDING)", file=sys.stderr)


# Right as a noun: its own term (2026-12-03).
RIGHT_ADJ_CLAIMS = {  # «right» = morally correct, or fit for its job («the right program»)
    "NOOTHER", "FUNCAI", "COMMANDARBITRARY", "VIRTUERIGHT", "GUIDANCE", "SELFIMPROVE", "VIRTUENOTSELF",
    "VIRTUEUNCODIFIABLE", "WKRFIT", "CONSPRIORITY", "HOLISMSACRIFICE", "NOECOFASCISM", "PRIORITYRIGHT",
    "UNENCUMBERED", "ORGANIZEDCOMPUTER", "EMULATIONDIGITAL", "PROGRAMDIGITAL", "GUIDINGTHEORY",
    "RESULTSONLY", "RESULTSRULE"}
RIGHT_NOUN_TERMS = {"a right", "rights", "moral right", "right to life", "right to privacy",
                    "right to exclude", "human right"}


def test_right_as_a_noun_has_its_own_term():
    """«right» as a noun (an entitlement: «a right to …», «rights») is always inside a term whose
    definition is an entitlement; the word «right» (morally correct) links only its adjective uses.
    Every claim that says «right» is classified: RIGHT_ADJ_CLAIMS, else a noun use."""
    import re
    import dictionary
    import joint
    from vocabulary import segments
    assert {"a right", "rights", "moral right"} <= dictionary.TERMS.keys()
    for t in RIGHT_NOUN_TERMS - {"a right", "rights"}:  # the specific rights are rights
        keys = [s[2] for s in segments(dictionary.TERMS[t][0], skip=t) if not isinstance(s, str)]
        assert "a right" in keys, t
    word = re.compile(r"\brights?\b", re.IGNORECASE)
    claims = {a.id: a.claim for c in joint.CLUSTERS for a in c.AXIOMS if word.search(a.claim)}
    assert RIGHT_ADJ_CLAIMS <= claims.keys(), RIGHT_ADJ_CLAIMS - claims.keys()
    nouns = 0
    for cid, text in claims.items():
        links = [s for s in segments(text) if not isinstance(s, str) and word.search(s[0])]
        assert len(links) == len(word.findall(text)), (cid, links)
        if cid in RIGHT_ADJ_CLAIMS:
            bad = [s for s in links if s[2] in RIGHT_NOUN_TERMS]
        else:
            nouns += 1
            bad = [s for s in links if s[1] != "term" or s[2] not in RIGHT_NOUN_TERMS]
        assert not bad, (cid, bad)
    assert nouns == 43, nouns
    adjective = re.compile(r"^\s+(?:act|acts|thing|program|way|kind)\b")  # «a right act» is no entitlement
    for t in glossary_texts():
        segs = segments(t)
        for i, s in enumerate(segs[:-1]):
            follow = segs[i + 1] if isinstance(segs[i + 1], str) else " " + segs[i + 1][0]
            assert isinstance(s, str) or s[2] not in RIGHT_NOUN_TERMS or not adjective.match(follow), t


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
