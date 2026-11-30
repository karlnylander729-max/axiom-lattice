"""Shared text report for one cluster or a joint map of clusters."""
import re

from lattice import commitments, maximal


def ordered(id_set, order):
    return ", ".join(i for i in order if i in id_set)


def fmt(atom, value):
    return {True: atom, False: "¬" + atom, None: atom + "?"}[value]


def show_axioms(axioms):
    print("AXIOMS (✓ = machine-checked: an inference, or a premise's consistency)")
    for a in axioms:
        mark = "✓" if a.proof else " "
        print(f" {mark}{a.id:10} {a.formula:16} {a.claim}")


def show_conflicts(title, found, order):
    print(f"\n{title} ({len(found)})")
    for c in sorted(found, key=lambda c: (len(c), ordered(c, order))):
        print("  { " + ordered(c, order) + " }")


def show_positions(kept_sets, axioms, atoms, label):
    """label: function from the set of dropped ids to a name."""
    by_id = {a.id: a for a in axioms}
    order = [a.id for a in axioms]
    print(f"\nPOSITIONS ({len(kept_sets)}): drop these axioms, keep the rest")
    for kept in sorted(kept_sets, key=lambda k: (-len(k), ordered(k, order))):
        dropped = frozenset(order) - kept
        forced = commitments([by_id[i] for i in kept], atoms)
        world = " ".join(fmt(a, v) for a, v in forced.items())
        print(f"  drop {ordered(dropped, order):32} [{world}]")
        print(f"       → {label(dropped)}")


PARTICLES = {"see", "de", "van", "den", "von", "of", "and", "&", "cf.", "c.", "late", "early", "le", "du", "et", "al."}


def _people(text):
    """True if text is only a list of names (with optional years)."""
    words = text.replace(",", " ").replace(";", " ").split()
    def name_word(w):
        return (w[0].isupper() or w in PARTICLES or w.startswith("d'")
                or re.fullmatch(r"\d{1,4}(-\d+)?", w) is not None)
    return bool(words) and all(name_word(w) for w in words) and any(c.isupper() for w in words for c in w)


def split_label(label):
    """Split 'idea (Names)' into (idea, names). Inside the brackets, 'idea: Names'
    or 'Names: idea' segments keep the idea and move the names."""
    m = re.search(r"\s*\(([^()]*)\)\s*$", label)
    if not m:
        return label, ""
    base, ideas, names = label[:m.start()], [], []
    for seg in (s.strip() for s in m.group(1).split(";")):
        head, _, tail = seg.partition(": ")
        if _people(seg):
            names.append(seg)
        elif tail and _people(tail):
            ideas.append(head); names.append(tail)
        elif tail and _people(head):
            ideas.append(tail); names.append(head)
        else:
            ideas.append(seg)
    idea = f"{base} ({'; '.join(ideas)})" if ideas else base
    return idea, "; ".join(names)


def namer(cores, modifiers=None):
    """Name a position from its dropped axioms: matched core views, then
    a modifier for each other dropped axiom."""
    modifiers = modifiers or {}

    def parts(dropped):
        """The labels the name joins: matched core views, then modifiers, each once; [] if
        none matches."""
        best = set(maximal(c for c in cores if c <= dropped))
        hits = [c for c in cores if c in best]
        if not hits:
            return []
        out = [cores[c] for c in hits]
        for i in sorted(dropped - frozenset().union(*hits)):
            out.append(modifiers.get(i, f"also drops {i}"))
        return list(dict.fromkeys(split_label(p)[0] for p in out))

    def name(dropped):
        return ", ".join(parts(dropped)) or "unnamed"
    name.parts = parts
    return name


def report_cluster(atoms, axioms, name):
    """Print one cluster: its axioms, conflicts and named positions."""
    from lattice import conflicts, positions
    atoms = list(atoms)
    order = [a.id for a in axioms]
    show_axioms(axioms)
    show_conflicts("CONFLICTS: sets that cannot all be true", conflicts(axioms, atoms), order)
    show_positions(positions(axioms, atoms), axioms, atoms, name)
