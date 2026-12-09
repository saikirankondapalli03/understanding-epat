from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_context_null():
    import tempfile, os
    with maybe_open(None) as f:
        assert f is None
    with tempfile.NamedTemporaryFile('w', delete=False, encoding='utf-8') as t:
        t.write('z')
        name = t.name
    with maybe_open(name) as f:
        assert f.read() == 'z'
    os.unlink(name)
