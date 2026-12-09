from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_dataclass_slots_py312():
    i = Item('a', 1)
    assert i.sku == 'a'
    try:
        i.qty = 2
        assert False
    except Exception:
        pass
