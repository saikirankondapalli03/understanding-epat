from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_env_config():
    import os
    os.environ['T_INT'] = '7'
    os.environ['T_BOOL'] = 'True'
    assert get_env('T_INT', type_=int) == 7
    assert get_env('T_BOOL', type_=bool) is True
    assert get_env('MISSING', default=5, type_=int) == 5
