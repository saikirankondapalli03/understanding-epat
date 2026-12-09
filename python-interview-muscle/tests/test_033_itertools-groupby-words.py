from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_itertools_groupby_words():
    pairs = [('a', 1), ('a', 2), ('b', 3), ('c', 4), ('c', 5)]
    assert group_sorted(pairs) == {'a': [1, 2], 'b': [3], 'c': [4, 5]}
