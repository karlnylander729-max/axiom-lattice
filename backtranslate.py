"""Back-translation check: does each claim's English, read on its own,
give the stored formula? Two independent readers (different models;
the second fully blind: it saw only claim and atom texts) each wrote a
formula per claim: backtranslation.json and backtranslation2.json.
Readings are compared with the stored formula, and with each other, by
truth table. Verdict per claim:
- confirmed: both readings equal the stored formula;
- one reader differs: likely a reading slip (listed, not a failure);
- encoding suspect: the readers agree with each other, not with the
  atlas, so the text or the formula is likely wrong (fails the test
  unless reviewed in KNOWN);
- ambiguous: both differ from the atlas and from each other.
Claims whose text was rewritten after a mismatch were read again by a
fresh blind reader (backtranslation_reread.json); that reading decides
them: "confirmed after rewrite", or "rewrite misread" (a failure).
Run: uv run backtranslate.py
"""
import json
from collections import Counter

import joint
from lattice import worlds
from render import atoms_in, evaluate, parse

CATEGORIES = ["equivalent", "stronger", "weaker", "incomparable", "unparsable"]


def compare(stored, read):
    """Category of the read formula relative to the stored one."""
    try:
        a, b = parse(stored), parse(read)
    except (ValueError, IndexError):
        return "unparsable"
    names = sorted(atoms_in(a) | atoms_in(b))
    pairs = [(evaluate(a, w), evaluate(b, w)) for w in worlds(names)]
    read_entails = all(s for s, r in pairs if r)
    stored_entails = all(r for s, r in pairs if s)
    if read_entails and stored_entails:
        return "equivalent"
    if read_entails:
        return "stronger"
    if stored_entails:
        return "weaker"
    return "incomparable"


READERS = ["backtranslation.json", "backtranslation2.json"]
REREAD = "backtranslation_reread.json"


def readings():
    return [json.load(open(f, encoding="utf-8")) for f in READERS]


def verdict(stored, r1, r2):
    same1, same2 = compare(stored, r1) == "equivalent", compare(stored, r2) == "equivalent"
    if same1 and same2:
        return "confirmed"
    if same1 or same2:
        return "one reader differs"
    return "encoding suspect" if compare(r1, r2) == "equivalent" else "ambiguous"


def verdicts():
    """(axiom, reading 1, reading 2, verdict) for every axiom."""
    one, two = readings()
    again = json.load(open(REREAD, encoding="utf-8"))
    axioms = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    out = []
    for x, a in axioms.items():
        if x in again:
            ok = compare(a.formula, again[x]) == "equivalent"
            out.append((a, again[x], again[x], "confirmed after rewrite" if ok else "rewrite misread"))
        else:
            out.append((a, one[x], two[x], verdict(a.formula, one[x], two[x])))
    return out


def rows():
    """(axiom, reading, category) for the first reader (kept for the KNOWN review)."""
    one = readings()[0]
    axioms = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    return [(a, one[x], compare(a.formula, one[x])) for x, a in axioms.items() if x in one]


def unexplained():
    """Encoding suspects not reviewed in KNOWN, and misread rewrites."""
    return [a.id for a, _, _, v in verdicts()
            if v == "rewrite misread" or (v == "encoding suspect" and a.id not in KNOWN)]


def report_verdicts():
    rows_ = verdicts()
    counts = Counter(v for *_, v in rows_)
    print("Two readers:", ", ".join(f"{v} {counts[v]}" for v in
          ["confirmed", "confirmed after rewrite", "one reader differs", "encoding suspect", "ambiguous",
           "rewrite misread"]))
    for v in ["rewrite misread", "encoding suspect", "ambiguous", "one reader differs"]:
        for a, r1, r2, w in rows_:
            if w == v:
                mark = " (reviewed)" if a.id in KNOWN else ""
                print(f"{v}{mark} | {a.id} | {a.claim} | stored {a.formula} | read {r1} / {r2}")


def main():
    axioms = {a.id for c in joint.CLUSTERS for a in c.AXIOMS}
    rows_ = rows()
    counts = Counter(cat for _, _, cat in rows_)
    print(f"{len(rows_)} of {len(axioms)} axioms read")
    for cat in CATEGORIES:
        print(f"  {cat}: {counts[cat]}")
    for cat in CATEGORIES[1:]:
        for a, read, c in rows_:
            if c == cat:
                print(f"{a.id} | {a.claim} | {a.formula} | {read} | {c}")


# Reviewed cases that remain (2026-11-27). Encoding suspects not listed here fail the test.
KNOWN = {
    "HARDCCF": "Hc is a universal statement (every true counterfactual of freedom is a hard fact); "
               "both readers added the existence condition Cc. Correct as stored.",
    "MODALINDISCERNIBLE": "the English allows Wb or ¬Hu as the conclusion; for expert review",
    "JTB": "reader 1 dropped 'has an analysis' (An); reader 2 read it as stored",
    "NOFALSELEMMA": "reader 1 dropped 'has an analysis' (An); reader 2 read it as stored",
    "ISLANDPARODY": "reader 1 dropped Gg from 'that reasoning'; reader 2 read it as stored",
}


if __name__ == "__main__":
    main()
    report_verdicts()
