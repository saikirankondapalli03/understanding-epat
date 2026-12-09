from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_context_temp_file():
    import tempfile, os
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 't.txt')
        assert write_and_read(p, 'hello') == 'hello'
