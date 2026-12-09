from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_structured_log():
    assert log_json('info', 'hi', user=1) == {'level': 'info', 'msg': 'hi', 'user': 1}
