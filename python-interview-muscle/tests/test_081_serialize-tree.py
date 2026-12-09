from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_serialize_tree():
    root = Node(1, Node(2), Node(3, Node(4), None))
    assert deserialize(serialize(root)).left.val == 2
    assert deserialize(serialize(root)).right.left.val == 4
