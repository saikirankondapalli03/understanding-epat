"""
132. Exception notes / chaining
Track: typing-tests | Difficulty: medium

Java trap: Suppressed/causes; Python raise X from Y and add_note (3.11).

wrap_failure(fn) calls fn(); on exception raise RuntimeError('wrap') from e
and if add_note exists, add note 'failed in wrap_failure'.
"""
from __future__ import annotations

def wrap_failure(fn):
    raise NotImplementedError
