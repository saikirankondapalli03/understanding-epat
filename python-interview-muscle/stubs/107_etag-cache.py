"""
107. ETag conditional GET helper
Track: backend | Difficulty: easy

Java trap: HTTP caching semantics — 304 vs body.

respond(body, request_etag=None) -> (status, etag, body_or_none)
etag is sha256 hex of body utf-8. If request_etag matches → 304 and body None.
Else 200 with body.
"""
from __future__ import annotations

def respond(body, request_etag=None):
    raise NotImplementedError
