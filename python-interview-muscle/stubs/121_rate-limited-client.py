"""
121. Rate-limited LLM client stub
Track: ai-python | Difficulty: medium

Java trap: Combine token bucket with call wrapper.

RateLimitedClient(limiter, call_fn): .ask(prompt) waits until limiter.allow()
then returns call_fn(prompt). limiter has allow()->bool; busy-wait with
time.sleep(0.001) until allowed (ok for exercise).
"""
from __future__ import annotations

class RateLimitedClient:
    def __init__(self, limiter, call_fn):
        raise NotImplementedError
