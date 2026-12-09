"""
023. Validated property
Track: data-model | Difficulty: medium

Java trap: Java getters/setters; Python @property keeps attribute syntax.

class Temperature with .celsius property. Setter rejects values below -273.15
with ValueError. Init via Temperature(celsius=...).
"""
from __future__ import annotations

class Temperature:
    def __init__(self, celsius):
        raise NotImplementedError
