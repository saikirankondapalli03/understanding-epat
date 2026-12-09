"""
133. runtime_checkable Protocol
Track: typing-tests | Difficulty: medium

Java trap: instanceof interface; @runtime_checkable Protocol.

SupportsClose Protocol with close(). closer(obj) calls close if isinstance
via Protocol, else no-op. Mark runtime_checkable.
"""
from __future__ import annotations

def closer(obj):
    raise NotImplementedError
