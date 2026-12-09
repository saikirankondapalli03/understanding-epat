from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_tokenize_whitespace():
    vocab = build_vocab(['hi there', 'hi bob'])
    assert encode('hi zzz', vocab)[0] == vocab['hi']
    assert encode('hi zzz', vocab)[1] == 0
