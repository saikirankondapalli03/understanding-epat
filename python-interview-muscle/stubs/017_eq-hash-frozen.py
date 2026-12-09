"""
017. Equality + hash for value object
Track: data-model | Difficulty: medium

Java trap: Java equals/hashCode contract; same in Python — mutable hashed objects are a footgun.

Implement immutable UserId(value: str) usable as dict keys.
Equal when value equal. Raise TypeError if value is not str.
"""
from __future__ import annotations

class UserId:
    def __init__(self, value):
        raise NotImplementedError
