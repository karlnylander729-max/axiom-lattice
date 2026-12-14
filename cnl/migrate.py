"""Gate G4 tool: check a cluster's Atlas English against its atom layer.

uv run python -m cnl.migrate status           coverage of every cluster
uv run python -m cnl.migrate check NAME ...   full check of clusters
uv run python -m cnl.migrate parse            parse every sentence with the joint lexicon
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

from engine.solver import consistent, minimal_conflicts, prove
from joint import CLUSTERS
from lattice import conflicts, home_axioms
from cnl import clusters
from cnl import atlas_english
from cnl.atlas_english import (Unresolved, compile_problem, compile_set, display,
                               linearize_all, parse_all, _tokens)
from vocabulary import BANNED
from cnl.gen_lexicon import main as gen_lexicon

BY_NAME = {c.__name__: c for c in CLUSTERS}
HOMES = dict(zip(BY_NAME, home_axioms([(c.ATOMS, c.AXIOMS) for c in CLUSTERS])))


def status():
    mods, claims = clusters.modules(), clusters.all_claims()
    done = total = 0
    for name, homes in HOMES.items():
        ids = [a.id for a in homes]
        unsup = clusters.field(mods.get(name), "UNSUPPORTED") if name in mods else {}
        have = sum(i in claims for i in ids)
        done, total = done + have, total + len(ids)
        if have or unsup:
            print(f"{name:24} {have:3}/{len(ids):<3} written, {len(unsup)} unsupported")
    print(f"TOTAL {done}/{total} claims written in Atlas English")


def parse_checked(sentences):
    """sentence -> tree, and a list of problems (no parse, ambiguous, bad round trip)."""
    sentences = sorted(set(sentences))
    parses, problems, trees = parse_all(sentences), [], {}
    for s, ts in zip(sentences, parses):
        if len(ts) != 1:
            problems.append(f"{len(ts)} parses: {s}")
        else:
            trees[s] = ts[0]
    for s, back in zip(trees, linearize_all(list(trees.values()))):
        if back != display(_tokens(s)):
            problems.append(f"round trip changed: {s} -> {back}")
    return trees, problems


def sentences_of(mod, text):
    out = list(text.values()) + list(clusters.field(mod, "HIDDEN").values())
    return out + [s for arg in clusters.field(mod, "ARGUMENTS").values() for s in arg]


def compiled(ids, text, hidden, trees, packs):
    """(axiom id -> formula, hidden formulas, pack premises); ids that fail are left out."""
    keys = [i for i in ids if text.get(i) in trees] + [h for h in hidden if hidden[h] in trees]
    srcs = [trees[text[k]] if k in text else trees[hidden[k]] for k in keys]
    formulas, extra = compile_set(srcs, packs)
    out = dict(zip(keys, formulas))
    return {k: out[k] for k in keys if k in text}, [out[k] for k in keys if k in hidden], extra


def check_conflicts(c, f, hidden, extra):
    """Atom-level conflicts reproduced in FOL, and FOL conflicts the atoms miss."""
    every = conflicts(c.AXIOMS, c.ATOMS)
    atom = [m for m in every if m <= set(f)]
    lines, base = [], hidden + extra
    for m in every:
        if not m <= set(f):
            lines.append(f"  atom conflict {sorted(m)}: SKIPPED (no sentence yet for "
                         f"{sorted(m - set(f))})")
    for m in sorted(atom, key=len):
        ok = consistent([f[i] for i in sorted(m)] + base, timeout_ms=10000)[0]
        mark = {False: "reproduced", True: "NOT reproduced (consistent in FOL)",
                None: "unknown (timeout)"}[ok]
        lines.append(f"  atom conflict {sorted(m)}: {mark}")
    names = {v: k for k, v in f.items()}
    fol = minimal_conflicts(list(f.values()) + base, limit=40, budget_ms=60000)
    known = {frozenset(m) for m in atom}
    for m in fol:
        ids = frozenset(names[x] for x in m if x in names)
        if ids and ids not in known:
            lines.append(f"  NEW conflict in FOL only: {sorted(ids)}"
                         + (" (+ hidden/packs)" if len(ids) < len(m) else ""))
    return lines


def check_claims(f):
    lines = []
    for k, x in f.items():
        r = prove([], x, timeout_ms=5000).status
        if r != "open":
            lines.append(f"  {k} " + ("is true by form alone" if r == "proved"
                                      else "contradicts itself"))
    return lines


def check_arguments(mod, text, trees, packs, f):
    lines = []
    for k, arg in clusters.field(mod, "ARGUMENTS").items():
        if not all(s in trees for s in arg):
            continue
        try:
            ps, concl = compile_problem([trees[s] for s in arg[:-1]], trees[arg[-1]], packs,
                                        discourse=True)
        except Unresolved as e:
            lines.append(f"  argument {k}: {e}")
            continue
        lines.append(f"  argument {k}: {prove(ps, concl, timeout_ms=20000).status}")
    return lines


def needed(name):
    """This cluster's file and the home files of the axioms it imports."""
    home = {a.id: n for n, hs in HOMES.items() for a in hs}
    have = set(clusters.names())
    return {home[a.id] for a in BY_NAME[name].AXIOMS if home[a.id] in have} | ({name} & have)


def private_grammar(only):
    """Compile core syntax plus only these clusters' lexicon in a temp dir, so
    parallel checks never share generated files."""
    tmp = Path(tempfile.mkdtemp(prefix="atlas-gf-"))
    for f in ("AtlasRes.gf", "AtlasCore.gf", "AtlasCoreEng.gf"):
        shutil.copy(atlas_english.GRAMMAR.parent / f, tmp / f)
    gen_lexicon(tmp, only)
    atlas_english.use_grammar(tmp / "AtlasEng.gf")


def imported(mods, name):
    """Hidden premises and packs of this cluster and of every cluster it imports
    claims from: a claim keeps the bridges and logic of its home cluster."""
    hidden, packs = {}, []
    for n, m in sorted(mods.items(), key=lambda kv: kv[0] != name):
        for k, v in clusters.field(m, "HIDDEN").items():
            hidden[k if n == name or k not in hidden else f"{n}.{k}"] = v
        packs += [p for p in clusters.field(m, "PACKS") if p not in packs]
    return hidden, tuple(packs)


def banned(sentences):
    words = {w for s in sentences for w in re.findall(r"[a-z]+", s.lower())}
    return sorted(f"{w} (use '{BANNED[w]}')" for w in words & set(BANNED))


def check(name):
    only = needed(name)
    private_grammar(only)
    c, mods, claims = BY_NAME[name], clusters.modules(only), clusters.all_claims(only)
    mod = mods.get(name)
    text = {a.id: claims[a.id][1] for a in c.AXIOMS if a.id in claims}
    hidden, packs = imported(mods, name)
    trees, problems = parse_checked(sentences_of(mod, text))
    foreign = [v for k, v in hidden.items() if v not in trees]
    more, _ = parse_checked(foreign)  # another cluster's bridge needs its words loaded
    trees.update(more)
    print(f"== {name}: {len(text)}/{len(c.AXIOMS)} claims written "
          f"({len(clusters.field(mod, 'UNSUPPORTED'))} unsupported)")
    for p in problems:
        print("  PARSE", p)
    for b in banned(sentences_of(mod, text)):
        print("  BANNED word", b)
    try:
        f, hid, extra = compiled([a.id for a in c.AXIOMS], text, hidden, trees, packs)
    except Unresolved as e:
        print("  COMPILE", e)
        return
    for line in check_claims(f) + check_conflicts(c, f, hid, extra) + \
            check_arguments(mod, text, trees, packs, f):
        print(line)


def parse_joint():
    """Every cluster's sentences must parse once with all clusters' words loaded."""
    private_grammar(None)
    mods = clusters.modules()
    claims = clusters.all_claims()
    sentences = [s for _, s in claims.values()]
    for mod in mods.values():
        sentences += sentences_of(mod, {})
    _, problems = parse_checked(sentences)
    for p in problems:
        print("  PARSE", p)
    print(f"{len(set(sentences))} sentences, {len(problems)} problems")


def main(argv):
    if argv[0] == "status":
        return status()
    if argv[0] == "parse":
        return parse_joint()
    for name in argv[1:]:
        check(name)


if __name__ == "__main__":
    main(sys.argv[1:])
