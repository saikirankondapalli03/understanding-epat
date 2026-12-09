from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_namedtuple_row():
    t = make_trade('AAPL', 10, 2.5)
    assert t.symbol == 'AAPL' and t.notional == 25.0
