from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_bisect_grade():
    assert grade(85) == 'B' and grade(59) == 'F' and grade(90) == 'A'
