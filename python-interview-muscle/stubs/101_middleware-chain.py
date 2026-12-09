"""
101. Onion middleware chain
Track: backend | Difficulty: medium

Java trap: Servlet filters / Express middleware — compose onion.

apply_middleware(handler, middlewares):
each middleware is (request, call_next) -> response.
First middleware is outermost. Return final response function(request).
"""
from __future__ import annotations

def apply_middleware(handler, middlewares):
    raise NotImplementedError
