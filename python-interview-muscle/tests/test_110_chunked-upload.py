from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_chunked_upload():
    assert list(read_chunks(b'abcdef', 2)) == [b'ab', b'cd', b'ef']
