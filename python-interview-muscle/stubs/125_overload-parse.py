"""
125. typing.overload documentation
Track: typing-tests | Difficulty: medium

Java trap: Method overloads — Python uses @overload stubs + one impl.

parse(x: str)->int and parse(x: list[str])->list[int] via overload.
Implementation accepts both.
"""
from __future__ import annotations

def parse(x):
    raise NotImplementedError
