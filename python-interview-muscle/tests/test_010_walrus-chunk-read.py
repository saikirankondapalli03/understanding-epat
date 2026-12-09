from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_walrus_chunk_read():
    data = iter([[1, 2], [3], []])
    assert drain_chunks(lambda: next(data)) == [1, 2, 3]
