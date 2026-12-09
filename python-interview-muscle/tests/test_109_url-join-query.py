from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_url_join_query():
    assert build_url('http://x', 'v1/items', {'q': 'a b'}) == 'http://x/v1/items?q=a+b'
    assert build_url('http://x/', '/y', None) == 'http://x/y'
