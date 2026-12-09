from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_pytest_parametrize_fn():
    for x, y in cases_for_square():
        assert x * x == y
