from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_partial_sort_key():
    rows = [{'n': 'b', 'v': 2}, {'n': 'a', 'v': 1}]
    assert sort_by_field(rows, 'n')[0]['n'] == 'a'
