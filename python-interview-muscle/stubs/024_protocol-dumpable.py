"""
024. Typing Protocol for dump()
Track: data-model | Difficulty: medium

Java trap: Java interfaces; Python Protocol is structural typing (duck typing + types).

Define Protocol Dumpable with method dump(self) -> dict.
Implement to_jsonable(obj: Dumpable) -> dict that calls dump().
Also implement User(name) with dump.
(Runtime check optional; focus on Protocol + function.)
"""
from __future__ import annotations

from typing import Protocol

class Dumpable(Protocol):
    pass

class User:
    def __init__(self, name):
        self.name = name

def to_jsonable(obj):
    raise NotImplementedError
