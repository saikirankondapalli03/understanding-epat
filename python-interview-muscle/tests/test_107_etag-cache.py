from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_etag_cache():
    status, etag, body = respond('hello')
    assert status == 200 and body == 'hello'
    assert respond('hello', etag)[0] == 304
