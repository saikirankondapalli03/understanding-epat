"""
046. Timing decorator with wraps
Track: functions | Difficulty: medium

Java trap: Annotations/AOP; Python decorators + functools.wraps preserve metadata.

timed(fn) decorator: set fn_wrapper.last_elapsed after each call (perf_counter).
Preserve __name__ via wraps.
"""
from __future__ import annotations

def timed(fn):
    raise NotImplementedError
