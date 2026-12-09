"""
018. Ordered dataclass
Track: data-model | Difficulty: easy

Java trap: Java record + Comparable; Python dataclass(order=True).

Create a dataclass Version(major, minor, patch) that sorts naturally
and is frozen. Field order defines comparison.
"""
from __future__ import annotations

from dataclasses import dataclass

@dataclass
class Version:
    pass
