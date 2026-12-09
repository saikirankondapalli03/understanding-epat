from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_abc_repository():
    class Ent:
        def __init__(self, id, name):
            self.id = id
            self.name = name
    repo = InMemoryRepo()
    e = Ent(1, 'a')
    repo.save(e)
    assert repo.get(1) is e
    try:
        Repository()
        assert False
    except TypeError:
        pass
