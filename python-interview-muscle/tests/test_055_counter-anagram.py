from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_counter_anagram():
    assert are_anagrams('Listen', 'Silent') and not are_anagrams('foo', 'bar')
