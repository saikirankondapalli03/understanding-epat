from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_exception_group_notes():
    try:
        wrap_failure(lambda: 1 / 0)
        assert False
    except RuntimeError as e:
        assert e.__cause__ is not None
