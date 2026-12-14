"""Write site/en.js: the Atlas English layer for the site.

For each claim: its Atlas English sentence and its first-order formula.
For each debate: its bridge premises (hidden), its logic packs, and the
claims the grammar cannot yet state (with the reason). For each atom
conflict: the packs (by name) and bridges (by sentence) it needs (each removed in turn; the
conflict survives the removal of the others).
Run: uv run python -m cnl.site_export        (about 10 minutes)
"""
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from engine.logic import show
from engine.solver import consistent
from lattice import conflicts
from cnl import clusters, migrate
from cnl.atlas_english import Unresolved, compile_set

OUT = Path(__file__).parent.parent / "site" / "en.js"

PACK_TEXT = {
    "FACTIVITY": "What is known is true.",
    "TRUTH": "A statement that is true holds.",
    "FALSITY": "A statement that is false does not hold.",
    "GAPS": "A statement can be neither true nor false.",
    "COMPREHENSION": "Every that-clause names a statement.",
    "DISTRIBUTION": "To know a conjunction is to know each part.",
    "CONJUNCTION": "Rational belief is closed under conjunction.",
    "TRANSPARENCY": "To know that a statement is true is to know the statement.",
    "CONSISTENCY": "No one rationally believes what cannot be true.",
    "AGGREGATION": "To believe of each thing that it is so is to believe that all are so.",
    "T": "What is necessary is true.",
    "S4": "What is necessary is true, and necessarily necessary.",
    "S5": "What is possible is necessarily possible.",
    "D": "Duties are consistent: what ought to be the case can be the case.",
    "SUCCESS": "Were A the case, A would be the case.",
    "CENTERING": "If A is the case, what would be the case were A is what is the case.",
    "STALNAKER": "For each possible A, there is one closest A-world.",
    "ARITHMETIC": "The numbers start at one and are closed under successor (induction).",
    "RUSSELLIAN": "A name adds only its bearer to what a sentence says.",
    "DEGREES": "'More A than' is a strict order.",
    "TIME": "'Earlier than' is a strict order.",
    "ACTS": "An act type that is wrong is forbidden to everyone.",
    "EXPLANATION": "Nothing explains itself, and explanation does not run both ways.",
    "NOMIC": "What the laws of nature allow is possible.",
    "DILEMMAS": "'Ought' is relative to one of several norms, so two duties can clash.",
    "AGGLOMERATION": "What is required separately is required together.",
}


def compile_cluster(name):
    """(claims {id: [en, fol]}, debate record, {conflict key: needs})."""
    only = migrate.needed(name)
    migrate.private_grammar(only)
    c, mods = migrate.BY_NAME[name], clusters.modules(only)
    claims, mod = clusters.all_claims(only), mods.get(name)
    text = {a.id: claims[a.id][1] for a in c.AXIOMS if a.id in claims}
    hidden, packs = migrate.imported(mods, name)
    trees, _ = migrate.parse_checked(list(text.values()) + list(hidden.values()))
    try:
        f, hid, extra = migrate.compiled(list(text), text, hidden, trees, packs)
    except Unresolved:
        return {}, debate_record(mod, {}, packs), {}
    own = {i: [text[i], readable(f[i])] for i in f if claims[i][0] == name}
    bridges = {k: v for k, v in clusters.field(mod, "HIDDEN").items() if v in trees}
    needs = conflict_needs(c, f, text, (hidden, trees, packs))
    return own, debate_record(mod, bridges, packs), needs


def readable(formula):
    """The formula as text, without the empty condition of the noun "thing"."""
    return re.sub(r"\b(\w+) = \1 and ", "", show(formula))


def debate_record(mod, bridges, packs):
    return {"bridges": bridges, "packs": list(packs),
            "unsupported": dict(clusters.field(mod, "UNSUPPORTED"))}


def conflict_needs(c, f, text, ctx):
    """For each reproduced atom conflict: the packs and bridges it needs."""
    hidden, trees, packs = ctx
    out = {}
    for m in conflicts(c.AXIOMS, c.ATOMS):
        if not m <= set(f):
            continue
        ids = sorted(m)
        need = [p for p in packs if survives(ids, text, (hidden, trees, tuple(q for q in packs if q != p)))]
        need += [hidden[h] for h in hidden if survives(ids, text, ({k: v for k, v in hidden.items() if k != h},
                                                           trees, packs))]
        out["|".join(ids)] = need
    return out


def survives(ids, text, ctx):
    """True if the conflict is lost once the context is cut down: the cut item is needed."""
    hidden, trees, packs = ctx
    srcs = [trees[text[i]] for i in ids] + [trees[h] for h in hidden.values() if h in trees]
    formulas, extra = compile_set(srcs, packs)
    return consistent(formulas + extra, timeout_ms=10000)[0] is True


def build(workers=4):
    names = [n for n in migrate.HOMES if n in set(clusters.names())]
    with ProcessPoolExecutor(workers) as ex:
        results = dict(zip(names, ex.map(compile_cluster, names)))
    claims, debates, needs = {}, {}, {}
    for n, (own, rec, nd) in results.items():
        claims.update(own)
        debates[n] = rec
        for k, v in nd.items():
            needs[k] = sorted(set(needs.get(k, [])) | set(v))
    return {"claims": claims, "debates": debates, "needs": needs, "packs": PACK_TEXT}


if __name__ == "__main__":
    data = build(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
    OUT.write_text("const ATLAS_EN = " + json.dumps(data, ensure_ascii=False) + ";\n")
    print(f"{len(data['claims'])} claims, {len(data['needs'])} conflicts → {OUT} "
          f"({OUT.stat().st_size // 1024} KB)")
