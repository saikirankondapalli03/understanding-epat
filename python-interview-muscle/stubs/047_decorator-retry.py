"""
047. Parameterized retry decorator
Track: functions | Difficulty: medium

Java trap: Resilience4j annotations; show decorator factories (decorator with args).

retry(times, exceptions=(Exception,)) retries the function up to times
on matching exceptions. After final failure, re-raise.
"""
from __future__ import annotations

def retry(times, exceptions=(Exception,)):
    raise NotImplementedError
