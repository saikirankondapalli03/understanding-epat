from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_middleware_chain():
    def handler(req):
        return req + ['H']
    def mw_a(req, nxt):
        return nxt(req + ['A'])
    def mw_b(req, nxt):
        return nxt(req + ['B'])
    f = apply_middleware(handler, [mw_a, mw_b])
    assert f([]) == ['A', 'B', 'H']
