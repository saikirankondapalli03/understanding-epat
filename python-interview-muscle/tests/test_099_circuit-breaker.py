from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_circuit_breaker():
    cb = CircuitBreaker(2, 10)
    def boom():
        raise RuntimeError('x')
    for _ in range(2):
        try:
            cb.call(boom)
        except RuntimeError:
            pass
    try:
        cb.call(lambda: 1)
        assert False
    except CircuitOpenError:
        pass
