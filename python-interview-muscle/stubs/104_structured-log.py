"""
104. Structured log line
Track: backend | Difficulty: easy

Java trap: JSON logs for backends — stable key order optional.

log_json(level, msg, **fields) returns a dict suitable for json.dumps with keys level,msg + fields.
"""
from __future__ import annotations

def log_json(level, msg, **fields):
    raise NotImplementedError
