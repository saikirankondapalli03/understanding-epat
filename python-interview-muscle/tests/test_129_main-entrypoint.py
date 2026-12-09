from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_main_entrypoint():
    assert parse_args(['prog', '--name', 'Ada']) == {'name': 'Ada'}
