"""
093. threading.Event handoff
Track: concurrency | Difficulty: easy

Java trap: CountDownLatch-ish; Event.set/wait.

handoff(prepare, consume): start a thread that waits on Event until
prepare() returns a value, sets it into a box, then Event.set();
main thread... actually: prepare runs in worker after wait? Simpler:
run_after_signal(fn): returns (start_fn, thread_getter) —
Too messy. Instead:
wait_for_flag(work) starts a daemon thread that blocks on Event until
you call the returned release() function; work() then runs; return result via shared box.
API: starter = Gate(); thread runs starter.wait_then(work); later starter.go(); join get result.
"""
from __future__ import annotations

class Gate:
    def __init__(self):
        raise NotImplementedError
