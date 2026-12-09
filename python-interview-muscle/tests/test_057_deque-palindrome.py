from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_deque_palindrome():
    assert is_palindrome('A man, a plan, a canal: Panama') and not is_palindrome('abc')
