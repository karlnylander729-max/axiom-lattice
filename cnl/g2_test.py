"""Gate G2: the Atlas Inference Suite v0 and FraCaS section 1.

For every item: each sentence must have exactly one parse and an exact
round trip; then the prover's answer must equal the gold answer.
Run: uv run python -m cnl.g2_test
"""
from collections import Counter, defaultdict

from engine.solver import prove
from cnl.ais import items
from cnl.atlas_english import compile_problem, display, linearize_all, parse_all, _tokens
from cnl.fracas_s1 import PROBLEMS, SKIPPED

ANSWER = {"proved": "yes", "refuted": "no", "open": "unknown"}


def suite():
    out = items()
    for fid, ps, h, gold, note in PROBLEMS:
        out.append(dict(id=f"FraCaS-{fid:03d}", family="FraCaS 1", premises=ps,
                        hypothesis=h, gold=gold, packs=(), note=note))
    return out


def parse_suite(rows):
    """sentence -> its one tree. Fails loudly on 0 or 2+ parses or a bad round trip."""
    sentences = sorted({s for r in rows for s in r["premises"] + [r["hypothesis"]]})
    parses = parse_all(sentences)
    bad = {s: len(t) for s, t in zip(sentences, parses) if len(t) != 1}
    assert not bad, f"not exactly one parse: {bad}"
    trees = [t[0] for t in parses]
    for s, back in zip(sentences, linearize_all(trees)):
        assert back == display(_tokens(s)), (s, back)
    print(f"round trip: {len(sentences)} distinct sentences, one tree each, exact")
    return dict(zip(sentences, trees))


def run_item(r, tree):
    premises, hyp = compile_problem([tree[p] for p in r["premises"]], tree[r["hypothesis"]],
                                    r["packs"])
    res = prove(premises, hyp, timeout_ms=5000)
    witnessed = res.status != "open" or res.countermodel is not None
    return ANSWER[res.status], witnessed


def main():
    rows = suite()
    tree = parse_suite(rows)
    score, wrong, weak = defaultdict(Counter), [], []
    for r in rows:
        got, witnessed = run_item(r, tree)
        group = "FraCaS 1" if r["id"].startswith("FraCaS") else (
            "fallacy" if r["family"].startswith("FALLACY") else "valid or refuted")
        score[group][got == r["gold"]] += 1
        if got != r["gold"]:
            wrong.append((r["id"], r["family"], r["gold"], got))
        elif not witnessed:
            weak.append(r["id"])
    for g, c in score.items():
        print(f"{g}: {c[True]}/{c[True] + c[False]} match gold")
    print(f"FraCaS 1 coverage: {len(PROBLEMS)}/80 rewritten, {len(SKIPPED)} skipped with reasons")
    print(f"'unknown' answers without a checked countermodel (timeout): {len(weak)} {weak[:10]}")
    for w in wrong:
        print("MISMATCH", *w)
    assert not wrong


if __name__ == "__main__":
    main()
