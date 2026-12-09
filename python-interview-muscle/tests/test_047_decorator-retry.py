from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_decorator_retry():
    state = {'n': 0}
    @retry(3, exceptions=(ValueError,))
    def flaky():
        state['n'] += 1
        if state['n'] < 3:
            raise ValueError('nope')
        return 'ok'
    assert flaky() == 'ok' and state['n'] == 3
