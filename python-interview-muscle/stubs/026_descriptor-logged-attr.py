"""
026. Simple data descriptor
Track: data-model | Difficulty: hard

Java trap: Rare in Java; descriptors power @property and ORMs — senior signal if you know them.

LoggedAttr descriptor: stores per-instance value under a private name.
On set, append (name, value) to instance._log list (create if missing).
On get, return stored value or default if unset.
class Demo: x = LoggedAttr('x', default=0)
"""
from __future__ import annotations

class LoggedAttr:
    def __init__(self, name, default=None):
        raise NotImplementedError
