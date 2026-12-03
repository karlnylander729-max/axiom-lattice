"""Write site/data.js: the whole atlas as one JavaScript constant.

Contents: claims (axioms), debates (clusters with their positions),
every conflict in the joint map (within and across debates), atom texts, atom notes
(dictionary.atom_notes: strength notes, possible cases, "we"),
term definitions, the word lists for the site's vocabulary check,
subfields, each debate's everyday phrasings (phrasings.py, for the site's search),
the reasons for and against each claim (reasons/; a claim
without reasons is absent), the plain sentence of each claim and the plain
line of each position (plain/; absent when not written yet), the seminar
questions per debate (seminar.py, if present), and the
first-order layer (fol(): predicates, functions,
atom definitions, contested concepts, meaning postulates), and the atlas
version (git short hash and commit date, for citations). It also writes
the preview page of each debate (stubs.py: site/d/<id>.html). Run: uv run export.py

A position: drop (the claims it gives up), name, joined, and optional
named, rejects, sources, also, suffix, family, plain and plainParts. plainParts (several
main views, each with a plain line): [view name, its plain line] per view, so the site can show
the part that tied positions share. family: the side of a
named position in the module's optional FAMILIES ({drop set of a CORES or LABELS key:
family name}, e.g. "compatibilist"), matched by a main core or the exact drop set; the
site groups the named positions of that debate by it. suffix: on a named
position whose name an earlier position already has, the also lines that
the first one lacks (add_suffixes), so the site's headings differ. named: true when the position has
a familiar name. Two ways give one:
- CORES (a module's {dropped claims: name of the view it holds}, in
  textbook order) and SIDE (optional, same form: secondary choices whose
  drop does not block a name, e.g. a hiddenness answer in theology). At
  least one main core matches, and the main cores plus the side cores
  inside the other drops cover every drop. Then name is the main core
  names joined with "; ", sources one {view, sources} per main core with a
  source bracket ("held by / see", kept per view: never one merged list;
  view is the core name before its first ": "; a bracket that groups its
  sources as "idea: Names" gives one view per group, label_views), also the side cores as
  [{text, sources}] (an "also: ..." line; ALSO, optional {a CORES key: labels}, adds
  lines for a rival view with the same drops, e.g. contextualism beside Moore), and
  rejects keeps the negation label of every drop («no souls, ...»).
- An exact key of the module's LABELS, unless the module's optional UNNAMED
  holds it (a label with no sure holder stays a label). Then name is that
  label and sources [{view: the name's short form, sources: its bracket}].
A CORES value is one label or a tuple of labels (several views held with
one drop set, each with its own sources). REJECTS (optional, {a CORES or
LABELS key: claim ids}): claims the named view's holders reject although
keeping them is consistent. Such a position exports drop = its maximal
drops plus these, and extra = the added claims (a subset of a consistent
set stays consistent); it replaces the maximal position, and a repeated
drop set keeps only its first position. A REJECTS key that holds some of
its own extras is a variant core (variant_drops): its holders share the
maximal drops of another core and also reject the extras, so the variant
is added for each maximal drop set holding the key less its extras, and
the maximal position stays (e.g. apriori: classical rationalism beside
logical empiricism).
combines: true when several main cores join (the site says "Combines views",
not "Held by": no one source holds the whole combination). SUSPENDS (optional,
{a CORES key: claim ids}): dropped claims the view's holders leave open, neither
accepting them nor their negation; exported as suspends, shown apart from what
the view gives up (the kept claims must not decide them: tested).
links (optional, a debate's LINKS {claim id: (debate id, text)}): claims no position of the
debate drops, with the debate where they can bite; the site notes this under the claim.
Source strings separate works with "; ". refs (top level) maps each
"Author Year" in position, side and claim sources and in readings to
"Author Year, Title" (see refs()).
Order: core-named positions first in CORES order, one per name; then
the variants that share a name (they differ in side cores); then the
other named positions; then the rest by size.
plain: the plain lines of the main cores joined, else the plain line
for the joined core name (one sentence for several views), the label or the name. plain/ keys a line by the full label or
CORES text; the lookup uses the idea part (report.split_label).
"""
import importlib.util
import json
import re
import subprocess
from pathlib import Path

import joint
import stubs
import vocabulary
from depth import AXIOM_KIND
from reasons import REASONS
from plain import PLAIN, POSITIONS
from phrasings import PHRASINGS
from dictionary import ATOMS, TERMS, WE_NOTE, atom_notes
from engine import atoms as fo
from engine.english import english as fo_english
from engine.logic import constants as fo_constants, parse as fo_parse
from engine.primitives import CONSTANT_LABELS, FUNCTIONS, KINDS, LOADED_PREDICATES, PREDICATES, WORD_TO_PREDICATES
from explanations import EXPLANATIONS
from bibliography import TITLES as BIB_TITLES
from lattice import joint_conflicts, positions
from twins import bases
from render import english, parse
from report import _people, split_label
from subfields import FIELD, SUBFIELDS, TITLES
from vocabulary import READING_DEBATES, segments

OUT = Path(__file__).parent / "site" / "data.js"
# A shared claim's home is the first debate that uses it (joint.CLUSTERS order), except here:
# REALISM is scientific realism, which mathematics only imports.
HOMES = {"REALISM": "science", "ENDURANCE": "persistence"}


def conclusion_label(text):
    """The CA claim is the conclusion of the Consequence Argument, not the argument itself."""
    return text.replace("(the Consequence Argument)", "(the conclusion of the Consequence Argument)") \
        .replace("(Consequence Argument)", "(the conclusion of the Consequence Argument)")


def claim(axiom, home):
    """kind: how far the Lean check goes (depth.AXIOM_KIND: proven, independent,
    consistent, definitional or premise)."""
    text, reads = conclusion_label(axiom.claim), english(parse(axiom.formula), lambda a: ATOMS[a])
    return {"claim": text, "segs": segments(text), "formula": axiom.formula, "home": home,
            "reads": reads, "readsSegs": segments(reads),
            "proof": axiom.proof, "kind": AXIOM_KIND[axiom.id][0], "sources": axiom.sources}


def inside(cores, dropped):
    """The cores inside the dropped set, without those inside a larger one, in the given order."""
    hits = [c for c in cores if c <= dropped]
    return [c for c in hits if not any(c < h for h in hits)]


def matched_cores(mod, dropped):
    """(main, side): the module's CORES inside the dropped set, then its SIDE cores inside the
    rest; ([], []) unless some main core matches and together they cover every drop."""
    main = inside(getattr(mod, "CORES", {}), dropped)
    if not main:
        return [], []
    side = inside(getattr(mod, "SIDE", {}), dropped - frozenset().union(*main))
    if frozenset().union(*main, *side) != dropped:
        return [], []
    return main, side


def label_views(label):
    """[(view, sources)] of one label. When its bracket gives the sources in groups, one view
    per group: names before the first "idea: Names" segment belong to the label's view, and
    each "idea: Names" segment starts a view named by its idea ("induction needs no
    non-circular justification (rule-circular: A 1953; dissolution: B 1952)"). Else one view:
    the idea's short name (the text before its first ": ") with all the names."""
    idea, names = split_label(label)
    m = re.search(r"\s*\(([^()]*)\)\s*$", label)
    groups = [[label[:m.start() if m else len(label)].split(": ")[0], []]]
    for seg in (s.strip() for s in m.group(1).split(";")) if m else []:
        head, _, tail = seg.partition(": ")
        if not _people(seg) and tail and _people(tail):
            groups.append([head, [tail]])
        elif _people(seg) or (tail and _people(head)):
            groups[-1][1].append(seg if _people(seg) else head)
    groups = [(v, "; ".join(ns)) for v, ns in groups if ns]
    return groups if len(groups) > 1 else [(idea.split(": ")[0], names)]


def view_sources(labels):
    """[{view, sources}] for the labels' views that have sources (label_views), so each source
    stays with its own view."""
    return [{"view": v, "sources": src} for t in labels for v, src in label_views(t) if src]


def source_text(p):
    """All source strings of a position (its views and its also lines), for checks."""
    return "; ".join([v["sources"] for v in p.get("sources", [])] +
                     [a["sources"] for a in p.get("also", []) if "sources" in a])


def core_texts(value):
    """The labels of a CORES value: one label, or a tuple of labels."""
    return (value,) if isinstance(value, str) else value


def extra_drops(mod, main, dropped):
    """The claims the holders of the named views also reject (REJECTS of the main cores, or of
    the exact LABELS key when no core matches), less those already dropped."""
    rejects, keys = getattr(mod, "REJECTS", {}), main or [dropped]
    return frozenset().union(*(rejects.get(k, frozenset()) for k in keys)) - dropped


def core_fields(mod, main, side):
    """name and sources of the main cores (one {view, sources} per core label), and also: the
    side cores as {text, sources}."""
    labels = [t for c in main for t in core_texts(mod.CORES[c])]
    out = {"name": "; ".join(split_label(t)[0] for t in labels), "named": True}
    if len(main) > 1:
        out["combines"] = True
    if view_sources(labels):
        out["sources"] = view_sources(labels)
    also = [mod.SIDE[c] for c in side] + [t for c in main for t in getattr(mod, "ALSO", {}).get(c, ())]
    if also:
        out["also"] = [with_sources(*split_label(t)) for t in also]
    return out


def with_sources(text, sources):
    """{text, sources}, without sources when there are none."""
    return {"text": text, "sources": sources} if sources else {"text": text}


def variant_drops(mod, dropped):
    """The added claims of each variant core (a REJECTS key holding some of its own extras)
    whose key less its extras lies inside the maximal drop set."""
    return [key - dropped for key, extra in getattr(mod, "REJECTS", {}).items()
            if key & extra and key - extra <= dropped and not key <= dropped]


def family(mod, main, dropped):
    """The family of a named position (FAMILIES, by a main core or the exact drop set), or None."""
    families = getattr(mod, "FAMILIES", {})
    return next((families[k] for k in [*main, dropped] if k in families), None)


def position(mod, dropped, lines, added=frozenset()):
    """One position. A core match gives the name (the main core names joined), the sources,
    the side cores as also, and keeps the negation label as rejects; else an exact LABELS
    key marks it named. added: the extras of a variant core, already in dropped."""
    parts, label = mod.NAME.parts(dropped), mod.NAME(dropped)
    name, (main, side) = split_label(label)[0], matched_cores(mod, dropped)
    p = {"drop": sorted(dropped), "name": name, "joined": len(parts) > 1 and len(parts) == len(dropped)}
    if main:
        p.update(rejects=name, **core_fields(mod, main, side))
    elif dropped in mod.LABELS and dropped not in getattr(mod, "UNNAMED", ()):
        sources = view_sources([mod.LABELS[dropped]])
        p.update(named=True, **({"sources": sources} if sources else {}))
    core_lines = [lines.get(split_label(t)[0]) for c in main for t in core_texts(mod.CORES[c])]
    line = ((main and all(core_lines) and " ".join(core_lines)) or lines.get(p["name"]) or lines.get(label)
            or lines.get(name))
    if line:
        p["plain"] = line
    if len(core_lines) > 1 and all(core_lines):
        p["plainParts"] = [[split_label(t)[0], ln] for t, ln in
                           zip([t for c in main for t in core_texts(mod.CORES[c])], core_lines)]
    if p.get("named") and family(mod, main, dropped - added):
        p["family"] = family(mod, main, dropped - added)
    suspends = frozenset().union(*(getattr(mod, "SUSPENDS", {}).get(k, frozenset()) for k in main)) & dropped
    if suspends:
        p["suspends"] = sorted(suspends)
    extra = p.get("named") and added | extra_drops(mod, main, dropped)
    if extra:
        p.update(drop=sorted(dropped | extra), extra=sorted(extra))
    rank = [list(mod.CORES).index(c) for c in main] + [list(mod.SIDE).index(c) for c in side]
    return p, (not main, rank, len(dropped), p["drop"])


def debate(mod):
    """Positions: core-named ones first in CORES order (one per name, then the variants that
    differ only in side cores), then the other named ones, then the rest by size."""
    ids = [a.id for a in mod.AXIOMS]
    lines = {split_label(k)[0]: v for k, v in POSITIONS.get(mod.__name__, {}).items()}
    maximal = [frozenset(ids) - kept for kept in positions(mod.AXIOMS, list(mod.ATOMS))]
    pos = [p for p, _ in sorted((position(mod, d | a, lines, a) for d in maximal
                                 for a in [frozenset()] + variant_drops(mod, d)), key=lambda x: x[1])]
    seen, keys = set(), []
    for p in pos:
        keys.append((not p.get("named"), p["name"] in seen))
        seen.add(p["name"])
    order = sorted(range(len(pos)), key=keys.__getitem__)
    first = {}
    for i in order:
        first.setdefault(tuple(pos[i]["drop"]), i)
    links = {c: {"debate": d, "text": t} for c, (d, t) in getattr(mod, "LINKS", {}).items()}
    return {"id": mod.__name__, "title": TITLES[mod.__name__],
            "field": FIELD[mod.__name__], "atoms": list(mod.ATOMS), "claims": ids,
            "question": EXPLANATIONS[mod.__name__][0], "summary": EXPLANATIONS[mod.__name__][1],
            "phrasings": list(PHRASINGS[mod.__name__]),
            "positions": add_suffixes([pos[i] for i in order if first[tuple(pos[i]["drop"])] == i]),
            **({"links": links} if links else {})}


def add_suffixes(pos):
    """Named positions that share a name differ only in their also lines. The first keeps the
    bare name; each later one gets suffix: its also lines that the first lacks, joined with
    "; " (the heading reads "name – suffix"). Drop sets of maximal positions are never nested,
    so with one name the suffix is never empty."""
    base = {}
    for p in pos:
        if not p.get("named"):
            continue
        if p["name"] not in base:
            base[p["name"]] = {a["text"] for a in p.get("also", [])}
            continue
        p["suffix"] = "; ".join(a["text"] for a in p.get("also", []) if a["text"] not in base[p["name"]])
    return pos


def build():
    claims = {}
    for mod in joint.CLUSTERS:
        for a in mod.AXIOMS:
            claims.setdefault(a.id, claim(a, HOMES.get(a.id, mod.__name__)))
    found = sorted(sorted(c) for c in joint_conflicts([(list(c.ATOMS), c.AXIOMS) for c in joint.CLUSTERS]))
    by_id = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    debates = [debate(m) for m in joint.CLUSTERS]
    return {"claims": claims, "debates": debates,
            "conflicts": found,
            "conflictBases": bases([frozenset(k) for k in found], by_id),
            "atoms": ATOMS, "atomNotes": atom_notes(), "onceNotes": [WE_NOTE], "atomSegs": {a: segments(t) for a, t in ATOMS.items()},
            "terms": {t: {"def": e[0], "segs": segments(e[0], skip=t), "src": e[1]} for t, e in TERMS.items()},
            "words": {w: word_entry(w, g) for w, g in vocabulary.PRIMITIVES.items()},
            "names": vocabulary.NAMES,
            "vocab": vocab(),
            "fields": list(SUBFIELDS),
            "reasons": {c: REASONS[c] for c in claims if c in REASONS},
            "plain": {c: conclusion_label(PLAIN[c]) for c in claims if c in PLAIN},
            "seminar": seminar({d["id"] for d in debates}),
            "refs": refs(debates, claims)[0],
            "fol": fol(),
            "version": version()}


YEAR = r"\d{4}[a-z]?(?:-\d+)?"
WORK = re.compile(r"((?:(?:[A-Z]\.\s?)+|National Research |Della |Du |du |van den |Van |van |von |de |d')?"
                  r"[A-Z][\w'\-]+(?:(?:,| &| and) (?:[A-Z]\.\s?)*[A-Z][\w'\-]+)*(?: et al\.)?) (" + YEAR + r")\b")


def reading_titles(reasons):
    """{"Author Year": [title, ...]} from the readings ("Author Year, Title; ..."), without a
    trailing bracketed note. Two titles: two works share an author and a year."""
    seen = {}
    for r in reasons.values():
        for seg in r.get("read", "").split("; "):
            m = re.match(r"(.+? " + YEAR + r"), (.+)$", seg)
            if m:
                seen.setdefault(m.group(1), set()).add(re.sub(r" \([^()]*\)$", "", m.group(2)))
    return {k: sorted(v) for k, v in seen.items()}


def work_keys(text):
    """The "Author Year" keys in a source string."""
    return [f"{m.group(1)} {m.group(2)}" for m in WORK.finditer(text)]


def cited(debates, claims):
    """{"Author Year": set of places} for position, side and claim sources and readings."""
    texts = [("position", source_text(p)) for d in debates for p in d["positions"]]
    texts += [("claim", c["sources"]) for c in claims.values() if c.get("sources")]
    texts += [("reading", r["read"]) for c, r in REASONS.items() if c in claims and r.get("read")]
    out = {}
    for kind, t in texts:
        for k in work_keys(t):
            out.setdefault(k, set()).add(kind)
    return out


def refs(debates, claims):
    """(refs, untitled): refs maps each cited "Author Year" to "Author Year, Title" (titles from the
    readings, else bibliography.TITLES). When the readings name two works with one key, the value
    lists both ("Lewis 1976, Survival and Identity; Lewis 1976, The Paradoxes of Time Travel").
    untitled lists cited keys with no sure title."""
    titles = {k: [t] for k, t in BIB_TITLES.items()} | reading_titles(REASONS)
    keys = cited(debates, claims)
    return ({k: "; ".join(f"{k}, {t}" for t in titles[k]) for k in sorted(keys) if k in titles},
            sorted(k for k in keys if k not in titles))


def version():
    """The atlas version: the short hash and the date of the git commit the export is built on."""
    out = subprocess.run(["git", "log", "-1", "--format=%h %cs"], capture_output=True, text=True,
                         cwd=Path(__file__).parent, check=True).stdout.split()
    return {"hash": out[0], "date": out[1]}


def seminar(ids):
    """Questions for discussion per debate, from seminar.py (SEMINAR {module: [question, ...]});
    {} while seminar.py does not exist."""
    if importlib.util.find_spec("seminar") is None:
        return {}
    questions = importlib.import_module("seminar").SEMINAR
    return {d: list(qs) for d, qs in questions.items() if d in ids and qs}


def fol():
    """The first-order layer. preds: name -> [arity, template, gloss, words, loaded];
    funcs: name -> [arity, template, gloss]; defs: atom -> [formula, English];
    skipped: atom -> why it has no definition; concepts: name -> [[label, var,
    formula, English, debate]] (debate: the cluster that argues the reading, or None;
    vocabulary.READING_DEBATES); postulates: [[name, formula, English, reason]];
    consts: the constants of the definitions, most used first; constLabels:
    constant -> short label, for every constant of definitions, concepts and
    postulates; kinds: the unary predicates that sort things (person, event,
    world, ...)."""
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
            "concepts": {n: [[label, v, f, say(f), READING_DEBATES.get(n, [None] * len(ds))[i]]
                             for i, (label, v, f) in enumerate(ds)] for n, ds in fo.CONCEPTS.items()},
            "postulates": [[n, f, say(f), why] for n, f, why in fo.POSTULATES],
            "consts": sorted(uses, key=lambda c: (-uses[c], c)), "constLabels": CONSTANT_LABELS,
            "kinds": KINDS}


def word_entry(word, gloss):
    """A base word for the site: its gloss, whether it is loaded (disputed), and for a contested word
    (loaded, or with readings) what is debated about it and its readings (contested concepts)."""
    entry = {"gloss": gloss, "loaded": word in vocabulary.LOADED}
    readings = vocabulary.WORD_READINGS.get(word)
    if entry["loaded"] or readings:
        entry["debated"] = vocabulary.DEBATED.get(word, vocabulary.DEBATED_DEFAULT)
    if readings:
        entry["readings"] = readings
    return entry


def vocab():
    """What the site's vocabulary check needs beyond terms, words and names."""
    return {"logical": sorted(vocabulary.LOGICAL), "function": sorted(vocabulary.FUNCTION),
            "banned": vocabulary.BANNED, "suffixes": [list(s) for s in vocabulary.SUFFIXES]}


if __name__ == "__main__":
    data = build()
    OUT.write_text("const ATLAS = " + json.dumps(data, ensure_ascii=False) + ";\n")
    stubs.write_stubs(data["debates"])
    print(f"{len(data['claims'])} claims, {len(data['debates'])} debates, "
          f"{len(data['conflicts'])} conflicts → {OUT} ({OUT.stat().st_size // 1024} KB)")
