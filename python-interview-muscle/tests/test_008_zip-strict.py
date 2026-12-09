from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_zip_strict():
    assert dict_from_parallel(['a', 'b'], [1, 2]) == {'a': 1, 'b': 2}
    try:
        dict_from_parallel(['a'], [1, 2])
        assert False
    except (ValueError, TypeError):
        pass
