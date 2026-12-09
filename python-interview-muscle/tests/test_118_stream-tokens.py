from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_stream_tokens():
    assert assemble(['Hel', 'lo', '', '!']) == 'Hello!'
