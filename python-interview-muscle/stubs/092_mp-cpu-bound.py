"""
092. Process pool for CPU work
Track: concurrency | Difficulty: medium

Java trap: GIL: threads won't help CPU-bound pure Python — use processes.

cpu_map(xs) squares via ProcessPoolExecutor. Explain GIL in comment.
"""
from __future__ import annotations

def cpu_map(xs):
    raise NotImplementedError
