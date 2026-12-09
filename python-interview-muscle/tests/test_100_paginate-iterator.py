from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_paginate_iterator():
    pages = {None: ([1, 2], 'a'), 'a': ([3], None)}
    def fetch(c):
        return pages[c]
    assert list(iterate_pages(fetch)) == [1, 2, 3]
