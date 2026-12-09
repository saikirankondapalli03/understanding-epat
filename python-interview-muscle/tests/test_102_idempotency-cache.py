from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_idempotency_cache():
    s = IdempotencyStore()
    assert s.begin('k') == 'new'
    assert s.begin('k') == 'inflight'
    s.complete('k', {'ok': True})
    assert s.begin('k') == 'done'
    assert s.get('k') == {'ok': True}
