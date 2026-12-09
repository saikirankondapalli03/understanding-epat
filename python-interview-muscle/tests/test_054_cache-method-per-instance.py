from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_cache_method_per_instance():
    L = Loader([1, 2, 3])
    assert L.expensive == 6 and L.expensive == 6 and L.hits == 1
