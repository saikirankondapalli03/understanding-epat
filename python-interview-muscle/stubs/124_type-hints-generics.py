"""
124. Generic Stack with TypeVar
Track: typing-tests | Difficulty: medium

Java trap: Java Stack<E>; typing.TypeVar + Generic.

Generic Stack[T] with push/pop/peek. pop on empty raises IndexError.
"""
from __future__ import annotations

from typing import Generic, TypeVar
T = TypeVar('T')

class Stack(Generic[T]):
    def __init__(self):
        raise NotImplementedError
