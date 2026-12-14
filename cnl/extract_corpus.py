"""Write cnl/corpus.json: every axiom claim and every atom text.

Each claim: id, cluster, claim text, formula string.
Each atom: name, text, defined (has a FOL definition in engine), skip reason.
Run from the repo root: uv run python -m cnl.extract_corpus
"""
import json
from pathlib import Path

import dictionary
from engine.atoms import DEFS, SKIPPED
from joint import CLUSTERS


def claims():
    return [{"id": a.id, "cluster": c.__name__, "claim": a.claim, "formula": a.formula}
            for c in CLUSTERS for a in c.AXIOMS]


def atoms():
    return [{"atom": name, "text": text, "defined": name in DEFS,
             "skipped": SKIPPED.get(name)}
            for name, text in dictionary.ATOMS.items()]


def main():
    out = {"claims": claims(), "atoms": atoms()}
    path = Path(__file__).parent / "corpus.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    defined = sum(a["defined"] for a in out["atoms"])
    print(f"{len(out['claims'])} claims, {len(out['atoms'])} atoms "
          f"({defined} defined, {len(SKIPPED)} skipped) -> {path}")


if __name__ == "__main__":
    main()
