"""
106. Tiny DI container
Track: backend | Difficulty: medium

Java trap: Spring-lite: register factory by name, resolve once (singleton).

Container with register(name, factory) and resolve(name) caching instance.
"""
from __future__ import annotations

class Container:
    def __init__(self):
        raise NotImplementedError
