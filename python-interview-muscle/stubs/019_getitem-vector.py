"""
019. Sequence protocol Vector
Track: data-model | Difficulty: medium

Java trap: Java List interface; Python __len__ + __getitem__ enables iteration/slicing.

Vector wrapping a list of numbers. Support len(), indexing, and slicing
(slicing returns a new Vector). Iteration should work automatically.
"""
from __future__ import annotations

class Vector:
    def __init__(self, data):
        raise NotImplementedError
