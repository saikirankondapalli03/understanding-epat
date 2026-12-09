"""
050. singledispatch serializer
Track: functions | Difficulty: medium

Java trap: Visitor / overload; singledispatch is the stdlib multimethod.

to_jsonish(obj):
  None -> None
  (bool,int,float,str) -> as-is
  list/tuple -> list of to_jsonish
  dict -> {str(k): to_jsonish(v)}
Use functools.singledispatch.
"""
from __future__ import annotations

def to_jsonish(obj):
    raise NotImplementedError
