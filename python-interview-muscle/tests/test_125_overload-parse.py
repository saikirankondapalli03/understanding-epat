from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_overload_parse():
    assert parse('5') == 5 and parse(['1', '2']) == [1, 2]
