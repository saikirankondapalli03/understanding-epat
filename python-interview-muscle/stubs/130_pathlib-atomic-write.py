"""
130. Atomic file write
Track: typing-tests | Difficulty: medium

Java trap: Write temp then replace — crash-safe config writes.

atomic_write(path, text) write via temp file in same dir then os.replace.
"""
from __future__ import annotations

def atomic_write(path, text):
    raise NotImplementedError
