from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_thread_safe_counter():
    import threading
    c = SafeCounter()
    threads = [threading.Thread(target=lambda: [c.inc() for _ in range(1000)]) for _ in range(5)]
    for t in threads: t.start()
    for t in threads: t.join()
    assert c.value == 5000
