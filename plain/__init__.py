"""Plain-English versions of claims and positions, merged from plain/p_*.py.

Each module defines:
- PLAIN = {claim id: one plain sentence that makes sense alone and says
  exactly what the claim's formula says (checked by blind
  back-translation)};
- POSITIONS = {debate module name: {position label: one plain line}}.
"""
import importlib
import pkgutil
from pathlib import Path

PLAIN, POSITIONS = {}, {}
for _m in sorted(m.name for m in pkgutil.iter_modules([str(Path(__file__).parent)]) if m.name.startswith("p_")):
    _mod = importlib.import_module(f"plain.{_m}")
    assert not set(PLAIN) & set(_mod.PLAIN), _m
    PLAIN.update(_mod.PLAIN)
    POSITIONS.update(_mod.POSITIONS)
