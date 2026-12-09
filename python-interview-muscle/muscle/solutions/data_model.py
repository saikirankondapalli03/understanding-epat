"""Official solutions for track: data-model."""
from __future__ import annotations

# --- 016 repr-vs-str ---
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x}, {self.y})'

    def __repr__(self):
        return f'Point({self.x}, {self.y})'

# --- 017 eq-hash-frozen ---
class UserId:
    __slots__ = ('_value',)

    def __init__(self, value):
        if not isinstance(value, str):
            raise TypeError('value must be str')
        object.__setattr__(self, '_value', value)

    @property
    def value(self):
        return self._value

    def __setattr__(self, name, val):
        raise AttributeError('immutable')

    def __eq__(self, other):
        return isinstance(other, UserId) and self._value == other._value

    def __hash__(self):
        return hash((UserId, self._value))

# --- 018 dataclass-order ---
from dataclasses import dataclass

@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int

# --- 019 getitem-vector ---
class Vector:
    def __init__(self, data):
        self._data = list(data)

    def __len__(self):
        return len(self._data)

    def __getitem__(self, idx):
        result = self._data[idx]
        if isinstance(idx, slice):
            return Vector(result)
        return result

    def __repr__(self):
        return f'Vector({self._data!r})'

# --- 020 context-timer ---
import time

class Timer:
    def __enter__(self):
        self._start = time.perf_counter()
        self.elapsed = None
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self._start
        return False

# --- 021 contextlib-closing ---
from contextlib import contextmanager

@contextmanager
def acquired(lock):
    lock.acquire()
    try:
        yield lock
    finally:
        lock.release()

# --- 022 callable-counter ---
class CounterCall:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.count

# --- 023 property-validated ---
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError('below absolute zero')
        self._celsius = value

# --- 024 protocol-dumpable ---
from typing import Protocol

class Dumpable(Protocol):
    def dump(self) -> dict: ...

class User:
    def __init__(self, name):
        self.name = name

    def dump(self) -> dict:
        return {'name': self.name}

def to_jsonable(obj: Dumpable) -> dict:
    return obj.dump()

# --- 025 slots-memory ---
class Node:
    __slots__ = ('value', 'next')

    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# --- 026 descriptor-logged-attr ---
class LoggedAttr:
    def __init__(self, name, default=None):
        self.name = name
        self.default = default
        self.private = f'_logged_{name}'

    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return getattr(obj, self.private, self.default)

    def __set__(self, obj, value):
        if not hasattr(obj, '_log'):
            obj._log = []
        obj._log.append((self.name, value))
        setattr(obj, self.private, value)


class Demo:
    x = LoggedAttr('x', default=0)

# --- 027 abc-repository ---
from abc import ABC, abstractmethod

class Repository(ABC):
    @abstractmethod
    def get(self, id):
        ...

    @abstractmethod
    def save(self, entity):
        ...

class InMemoryRepo(Repository):
    def __init__(self):
        self._data = {}

    def get(self, id):
        return self._data[id]

    def save(self, entity):
        self._data[entity.id] = entity
        return entity

