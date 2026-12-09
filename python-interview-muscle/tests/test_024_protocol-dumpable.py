from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_protocol_dumpable():
    assert to_jsonable(User('Ada')) == {'name': 'Ada'}
