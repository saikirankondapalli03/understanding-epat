from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_pathlib_suffix_walk():
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as d:
        p = Path(d)
        (p / 'a.py').write_text('x')
        (p / 'sub').mkdir()
        (p / 'sub' / 'b.py').write_text('y')
        (p / 'c.txt').write_text('z')
        got = find_by_suffix(d, '.py')
        assert len(got) == 2
        assert all(x.endswith('.py') for x in got)
