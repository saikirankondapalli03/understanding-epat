from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_validate_payload():
    sch = {'id': int, 'name': (str, True), 'nick': (str, False)}
    assert validate({'id': 1, 'name': 'a'}, sch) == {'id': 1, 'name': 'a'}
    try:
        validate({'id': 'x', 'name': 'a'}, sch)
        assert False
    except ValueError:
        pass
