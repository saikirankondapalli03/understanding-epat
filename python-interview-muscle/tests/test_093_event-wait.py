from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_event_wait():
    import threading
    g = Gate()
    t = threading.Thread(target=g.wait_then, args=(lambda: 42,))
    t.start()
    g.go()
    t.join()
    assert g.get() == 42
