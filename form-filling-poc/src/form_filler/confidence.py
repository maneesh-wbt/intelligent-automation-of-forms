from __future__ import annotations
from typing import Optional


def score(value: Optional[str], required: bool = False) -> float:
    if value is None or (isinstance(value, str) and value.strip() == ''):
        return 0.0 if required else 0.2
    # naive heuristics
    v = value.strip()
    s = 0.9
    if any(ch.isdigit() for ch in v) and any(ch.isalpha() for ch in v):
        s -= 0.05
    if len(v) <= 2:
        s -= 0.2
    return max(0.0, min(0.99, s))