"""
045. Safe default for accumulating list
Track: functions | Difficulty: easy

Java trap: Mutable default args are shared — deadly interview filter.

append_item(item, bucket=None) appends to bucket (new list if None) and returns it.
"""
from __future__ import annotations

def append_item(item, bucket=None):
    raise NotImplementedError
