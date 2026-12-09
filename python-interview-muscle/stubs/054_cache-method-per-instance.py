"""
054. cached_property style
Track: functions | Difficulty: medium

Java trap: Lazy init fields; functools.cached_property is the modern answer.

class Loader with expensive() method that should compute once per instance.
Use functools.cached_property. expensive returns len(self.data) * 2 and
increments self.hits each real computation.
"""
from __future__ import annotations

class Loader:
    def __init__(self, data):
        raise NotImplementedError
