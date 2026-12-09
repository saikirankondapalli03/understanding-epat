"""
128. dataclass slots=True
Track: typing-tests | Difficulty: easy

Java trap: Frozen + slots record.

Item dataclass with sku:str, qty:int, slots=True, frozen=True.
"""
from __future__ import annotations

from dataclasses import dataclass

@dataclass
class Item:
    pass
