"""Official solutions for track: typing-tests."""
from __future__ import annotations

# --- 124 type-hints-generics ---
from typing import Generic, TypeVar, List

T = TypeVar('T')

class Stack(Generic[T]):
    def __init__(self) -> None:
        self._data: List[T] = []

    def push(self, item: T) -> None:
        self._data.append(item)

    def pop(self) -> T:
        return self._data.pop()

    def peek(self) -> T:
        return self._data[-1]

# --- 125 overload-parse ---
from typing import overload, List, Union

@overload
def parse(x: str) -> int: ...
@overload
def parse(x: list) -> list: ...

def parse(x: Union[str, list]):
    if isinstance(x, str):
        return int(x)
    return [int(i) for i in x]

# --- 126 typed-dict-user ---
from typing import TypedDict, Required

class UserDict(TypedDict, total=False):
    id: Required[int]
    name: Required[str]
    active: bool

def make_user(id, name, active=True) -> UserDict:
    return {'id': id, 'name': name, 'active': active}

# --- 127 pytest-parametrize-fn ---
def cases_for_square():
    return [(0, 0), (2, 4), (-3, 9)]

# --- 128 dataclass-slots-py312 ---
from dataclasses import dataclass

@dataclass(slots=True, frozen=True)
class Item:
    sku: str
    qty: int

# --- 129 main-entrypoint ---
def parse_args(argv):
    out = {}
    args = argv[1:]
    i = 0
    while i < len(args):
        if args[i] == '--name' and i + 1 < len(args):
            out['name'] = args[i + 1]
            i += 2
        else:
            raise ValueError(f'unknown {args[i]}')
    return out

# --- 130 pathlib-atomic-write ---
import os
from pathlib import Path

def atomic_write(path, text):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    os.replace(tmp, path)

# --- 131 context-null ---
from contextlib import nullcontext

def maybe_open(path_or_none):
    if path_or_none is None:
        return nullcontext(None)
    return open(path_or_none, 'r', encoding='utf-8')

# --- 132 exception-group-notes ---
def wrap_failure(fn):
    try:
        return fn()
    except Exception as e:
        err = RuntimeError('wrap')
        if hasattr(err, 'add_note'):
            err.add_note('failed in wrap_failure')
        raise err from e

# --- 133 protocol-supports-close ---
from typing import Protocol, runtime_checkable

@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None: ...

def closer(obj):
    if isinstance(obj, SupportsClose):
        obj.close()

