from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_typed_dict_user():
    assert make_user(1, 'a')['active'] is True
