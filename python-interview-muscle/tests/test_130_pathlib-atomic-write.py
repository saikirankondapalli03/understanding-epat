from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_pathlib_atomic_write():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'f.txt'
        atomic_write(p, 'hello')
        assert p.read_text() == 'hello'
