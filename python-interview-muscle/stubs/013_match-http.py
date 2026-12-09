"""
013. Structural pattern match on status
Track: java-rewire | Difficulty: medium

Java trap: Java switch expressions; Python 3.10 match/case with guards.

Classify HTTP status code:
  1xx -> 'informational'
  2xx -> 'success'
  3xx -> 'redirect'
  4xx -> 'client_error'
  5xx -> 'server_error'
  else -> 'invalid'
Use match/case (not a chain of ifs).
"""
from __future__ import annotations

def http_class(code):
    raise NotImplementedError
