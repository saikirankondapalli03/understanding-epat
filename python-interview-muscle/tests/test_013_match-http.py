from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_match_http():
    assert http_class(201) == 'success'
    assert http_class(404) == 'client_error'
    assert http_class(99) == 'invalid'
    assert http_class(503) == 'server_error'
