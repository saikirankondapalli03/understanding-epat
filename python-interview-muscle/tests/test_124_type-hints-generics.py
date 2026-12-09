from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_type_hints_generics():
    s = Stack()
    s.push(1); s.push(2)
    assert s.peek() == 2 and s.pop() == 2
