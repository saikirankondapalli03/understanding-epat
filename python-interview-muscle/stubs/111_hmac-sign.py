"""
111. HMAC request signature
Track: backend | Difficulty: medium

Java trap: API signing; hmac.compare_digest for safety.

sign(secret, message) -> hex digest sha256.
verify(secret, message, signature) -> bool using compare_digest.
"""
from __future__ import annotations

def sign(secret, message):
    raise NotImplementedError

def verify(secret, message, signature):
    raise NotImplementedError
