"""Write site/data.js: the whole atlas as one JavaScript constant.

Contents: claims (axioms), debates (clusters with their positions),
every conflict in the joint map (within and across debates), atom texts,
term definitions, the word lists for the site's vocabulary check, and
subfields, and the first-order layer (fol(): predicates, functions,
atom definitions, contested concepts, meaning postulates). Run: uv run export.py
"""
import json
from pathlib import Path

import joint
import vocabulary
from dictionary import ATOMS, TERMS
from engine import atoms as fo
from engine.english import english as fo_english
from engine.logic import constants as fo_constants, parse as fo_parse
from engine.primitives import FUNCTIONS, KINDS, LOADED_PREDICATES, PREDICATES, WORD_TO_PREDICATES
from explanations import EXPLANATIONS
from layout import layout
from lattice import joint_conflicts, positions
from twins import bases
from render import english, parse
from report import split_label
from subfields import FIELD, SUBFIELDS, TITLES
from vocabulary import segments

OUT = Path(__file__).parent / "site" / "data.js"


def claim(axiom, home):
    reads = english(parse(axiom.formula), lambda a: ATOMS[a])
    return {"claim": axiom.claim, "segs": segments(axiom.claim), "formula": axiom.formula, "home": home,
            "reads": reads, "readsSegs": segments(reads),
            "proof": axiom.proof, "sources": axiom.sources}


def debate(mod):
    ids = [a.id for a in mod.AXIOMS]
    pos = []
    for kept in positions(mod.AXIOMS, list(mod.ATOMS)):
        dropped = frozenset(ids) - kept
        pos.append({"drop": sorted(dropped), "name": split_label(mod.NAME(dropped))[0]})
    return {"id": mod.__name__, "title": TITLES[mod.__name__],
            "field": FIELD[mod.__name__], "atoms": list(mod.ATOMS), "claims": ids,
            "question": EXPLANATIONS[mod.__name__][0], "summary": EXPLANATIONS[mod.__name__][1],
            "positions": sorted(pos, key=lambda p: (len(p["drop"]), p["drop"]))}


def build():
    claims = {}
    for mod in joint.CLUSTERS:
        for a in mod.AXIOMS:
            claims.setdefault(a.id, claim(a, mod.__name__))
    found = sorted(sorted(c) for c in joint_conflicts([(list(c.ATOMS), c.AXIOMS) for c in joint.CLUSTERS]))
    by_id = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    debates = [debate(m) for m in joint.CLUSTERS]
    where, centres = layout(debates, list(SUBFIELDS))
    for d in debates:
        d["x"], d["y"] = where[d["id"]]
    return {"claims": claims, "debates": debates, "fieldCentres": centres,
            "conflicts": found,
            "conflictBases": bases([frozenset(k) for k in found], by_id),
            "atoms": ATOMS, "atomSegs": {a: segments(t) for a, t in ATOMS.items()},
            "terms": {t: {"def": e[0], "segs": segments(e[0], skip=t)} for t, e in TERMS.items()},
            "words": {w: {"gloss": g, "loaded": w in vocabulary.LOADED}
                      for w, g in vocabulary.PRIMITIVES.items()},
            "names": vocabulary.NAMES,
            "vocab": vocab(),
            "fields": list(SUBFIELDS),
            "fol": fol()}


def fol():
    """The first-order layer. preds: name -> [arity, template, gloss, words, loaded];
    funcs: name -> [arity, template, gloss]; defs: atom -> [formula, English];
    skipped: atom -> why it has no definition; concepts: name -> [[label, var,
    formula, English]]; postulates: [[name, formula, English, reason]];
    consts: the constants of the definitions, most used first; kinds: the
    unary predicates that sort things (person, event, world, ...)."""
    words = {}
    for w, names in WORD_TO_PREDICATES.items():
        for n in names:
            words.setdefault(n, []).append(w)
    gl = {n: row[1] for n, row in {**PREDICATES, **FUNCTIONS}.items()}
    say = lambda f: fo_english(fo_parse(f), gl)
    uses = {}
    for f in fo.DEFS.values():
        for c in fo_constants(fo_parse(f)):
            uses[c] = uses.get(c, 0) + 1
    return {"preds": {n: [a, t, g, words[n], int(n in LOADED_PREDICATES)]
                      for n, (a, t, g, _) in PREDICATES.items()},
            "funcs": {n: list(row) for n, row in FUNCTIONS.items()},
            "defs": {a: [f, say(f)] for a, f in fo.DEFS.items()},
            "skipped": fo.SKIPPED,
            "concepts": {n: [[label, v, f, say(f)] for label, v, f in ds] for n, ds in fo.CONCEPTS.items()},
            "postulates": [[n, f, say(f), why] for n, f, why in fo.POSTULATES],
            "consts": sorted(uses, key=lambda c: (-uses[c], c)), "kinds": KINDS}


def vocab():
    """What the site's vocabulary check needs beyond terms, words and names."""
    return {"logical": sorted(vocabulary.LOGICAL), "function": sorted(vocabulary.FUNCTION),
            "banned": vocabulary.BANNED, "suffixes": [list(s) for s in vocabulary.SUFFIXES]}


if __name__ == "__main__":
    data = build()
    OUT.write_text("const ATLAS = " + json.dumps(data, ensure_ascii=False) + ";\n")
    print(f"{len(data['claims'])} claims, {len(data['debates'])} debates, "
          f"{len(data['conflicts'])} conflicts → {OUT} ({OUT.stat().st_size // 1024} KB)")
