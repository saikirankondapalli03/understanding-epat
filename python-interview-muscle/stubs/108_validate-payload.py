"""
108. Hand-rolled schema validation
Track: backend | Difficulty: medium

Java trap: Bean Validation / Pydantic mental model without the library.

validate(payload, schema) where schema maps field -> type (or (type, required bool)).
Default required True. Return cleaned dict or raise ValueError with message.
"""
from __future__ import annotations

def validate(payload, schema):
    raise NotImplementedError
