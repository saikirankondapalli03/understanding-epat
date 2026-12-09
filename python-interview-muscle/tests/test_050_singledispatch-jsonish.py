from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_singledispatch_jsonish():
    assert to_jsonish({'a': [1, True, None]}) == {'a': [1, True, None]}
