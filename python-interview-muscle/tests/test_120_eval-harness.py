from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_eval_harness():
    cases = [(1, 2), (2, 4), (3, 9)]
    r = evaluate(cases, lambda x: x * 2)
    assert r['correct'] == 2 and abs(r['accuracy'] - 2 / 3) < 1e-9
