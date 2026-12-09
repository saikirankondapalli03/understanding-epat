from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_chunk_documents():
    assert chunk_text('abcdefghij', 4, 1) == ['abcd', 'defg', 'ghij']
