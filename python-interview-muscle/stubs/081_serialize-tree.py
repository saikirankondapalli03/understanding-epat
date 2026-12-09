"""
081. Serialize / deserialize binary tree
Track: algorithms | Difficulty: hard

Java trap: LeetCode-style; use None markers and BFS or preorder.

Node(val, left=None, right=None).
serialize(root)->str and deserialize(s)->root. Round-trip must work.
Use '#' for null and commas.
"""
from __future__ import annotations

class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def serialize(root):
    raise NotImplementedError

def deserialize(data):
    raise NotImplementedError
