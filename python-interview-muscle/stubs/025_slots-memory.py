"""
025. __slots__ tiny record
Track: data-model | Difficulty: easy

Java trap: Java objects have fixed fields; Python __dict__ is flexible but heavier — slots when it matters.

class Node with __slots__ = ('value', 'next'). Init value, next=None.
Assigning an unknown attribute must raise AttributeError.
"""
from __future__ import annotations

class Node:
    def __init__(self, value, next=None):
        raise NotImplementedError
