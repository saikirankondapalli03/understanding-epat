from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_streaming_jsonl():
    text = '{"a":1}\n\n{"b":2}\n'
    assert list(read_jsonl(text)) == [{'a': 1}, {'b': 2}]
