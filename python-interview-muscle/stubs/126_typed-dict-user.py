"""
126. TypedDict payload
Track: typing-tests | Difficulty: easy

Java trap: DTOs without classes — TypedDict.

define UserDict TypedDict with id:int, name:str, active:bool optional total=False for active only — use inheritance or Required.
"""
from __future__ import annotations

def make_user(id, name, active=True):
    raise NotImplementedError
