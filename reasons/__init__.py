"""Reasons for and against each atlas claim, merged from reasons/r_*.py.

Each module defines REASONS = {claim id: {"for": str, "against": str,
"read": str}}: the strongest short reason to accept the claim, the
strongest short reason to reject it (both naming the idea, case or
argument, never a person), and readings ("Author Year, Title"), or "".
"""
import importlib
import pkgutil
from pathlib import Path

REASONS = {}
for _m in sorted(m.name for m in pkgutil.iter_modules([str(Path(__file__).parent)]) if m.name.startswith("r_")):
    _mod = importlib.import_module(f"reasons.{_m}")
    assert not set(REASONS) & set(_mod.REASONS), _m
    REASONS.update(_mod.REASONS)
