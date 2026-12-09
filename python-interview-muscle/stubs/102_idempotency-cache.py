"""
102. Idempotency key store
Track: backend | Difficulty: medium

Java trap: Payment APIs — store response by Idempotency-Key.

IdempotencyStore: begin(key) -> 'new'|'inflight'|'done'
complete(key, result); get(key)->result; fail(key) clears inflight.
"""
from __future__ import annotations

class IdempotencyStore:
    def __init__(self):
        raise NotImplementedError
