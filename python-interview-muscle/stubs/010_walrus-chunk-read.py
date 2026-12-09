"""
010. Walrus operator chunk loop
Track: java-rewire | Difficulty: medium

Java trap: Java while((n=read())!=-1); Python 3.8+ walrus does the same cleanly.

Given a callable read_chunk() that returns a list of items or [] when done,
collect all items into one list. Use the walrus operator in a while loop.
Do not call read_chunk more than necessary.
"""
from __future__ import annotations

def drain_chunks(read_chunk):
    raise NotImplementedError
