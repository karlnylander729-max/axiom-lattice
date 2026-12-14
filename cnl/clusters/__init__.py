"""Atlas English for every cluster (gate G4).

One module per home cluster (the cluster that first lists an axiom; see
lattice.home_axioms). A module may define:
  lexicon calls   N("..."), V2("..."), ... from cnl.lexicon (merged, deduplicated)
  CLAIMS          {axiom id: Atlas English sentence}: the claim itself
  ARGUMENTS       {axiom id: [premise, ..., "so, conclusion"]}: reasons the
                  original text bundles with the claim ("so", "since", ":")
  HIDDEN          {name: sentence}: premises the atom layer silently assumes
  PACKS           tuple of logic packs the cluster's claims are read under
  NOTES           {axiom id: what the rewrite changed, and why}
  UNSUPPORTED     {axiom id: the phenomenon Atlas English cannot yet express}
"""
import importlib
import sys
import pkgutil
from pathlib import Path

FIELDS = ("CLAIMS", "ARGUMENTS", "HIDDEN", "PACKS", "NOTES", "UNSUPPORTED")


def names():
    return [m.name for m in pkgutil.iter_modules([str(Path(__file__).parent)])]


def modules(only=None):
    """name -> module, for every cluster file or only the named ones
    (importing a module adds its lexicon entries). A file that fails to
    import (another agent mid-edit) is skipped with a warning."""
    out = {}
    for n in names():
        if only is not None and n not in only:
            continue
        try:
            out[n] = importlib.import_module(f"cnl.clusters.{n}")
        except Exception as e:  # noqa: BLE001 - report and go on
            print(f"warning: cluster file {n} skipped: {type(e).__name__}: {e}", file=sys.stderr)
    return out


def field(mod, name):
    return getattr(mod, name, () if name == "PACKS" else {})


def all_claims(only=None):
    """axiom id -> (cluster, sentence), over every cluster file (or the named ones)."""
    out = {}
    for name, mod in modules(only).items():
        for k, s in field(mod, "CLAIMS").items():
            assert k not in out or out[k][1] == s, f"{k} written twice differently"
            out[k] = (name, s)
    return out
