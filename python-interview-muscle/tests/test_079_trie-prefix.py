from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_trie_prefix():
    t = Trie()
    t.insert('app'); t.insert('apple')
    assert t.search('app') and not t.search('ap')
    assert t.starts_with('ap') and not t.starts_with('b')
