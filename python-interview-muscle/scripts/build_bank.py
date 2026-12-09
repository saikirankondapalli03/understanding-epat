#!/usr/bin/env python3
"""Build the interview muscle bank: stubs, solutions, tests, catalog."""
from __future__ import annotations

import json
import textwrap
from dataclasses import asdict, dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MUSCLE = ROOT / "muscle"
STUBS = ROOT / "stubs"
TESTS = ROOT / "tests"


@dataclass
class Ex:
    id: int
    slug: str
    track: str
    title: str
    difficulty: str  # easy | medium | hard
    java_trap: str
    prompt: str
    fn_name: str
    stub: str
    solution: str
    test: str


def E(
    id: int,
    slug: str,
    track: str,
    title: str,
    difficulty: str,
    java_trap: str,
    prompt: str,
    fn_name: str,
    stub: str,
    solution: str,
    test: str,
) -> Ex:
    return Ex(
        id=id,
        slug=slug,
        track=track,
        title=title,
        difficulty=difficulty,
        java_trap=java_trap,
        prompt=textwrap.dedent(prompt).strip(),
        fn_name=fn_name,
        stub=textwrap.dedent(stub).strip() + "\n",
        solution=textwrap.dedent(solution).strip() + "\n",
        test=textwrap.dedent(test).strip() + "\n",
    )


TRACKS = [
    ("java-rewire", "Java → Python rewiring"),
    ("data-model", "Data model & dunders"),
    ("iterators", "Iterators, generators, itertools"),
    ("functions", "Functions, closures, decorators"),
    ("collections", "Collections mastery"),
    ("algorithms", "Algorithms in Pythonic style"),
    ("concurrency", "Concurrency & asyncio"),
    ("backend", "Backend muscle"),
    ("ai-python", "AI engineer Python"),
    ("typing-tests", "Typing, packaging, tests"),
]


def build() -> list[Ex]:
    xs: list[Ex] = []
    n = 1

    def add(**kw):
        nonlocal n
        xs.append(E(id=n, **kw))
        n += 1

    # ─── 01 java-rewire (15) ───────────────────────────────────────────
    add(
        slug="tuple-swap",
        track="java-rewire",
        title="Tuple swap without temp",
        difficulty="easy",
        java_trap="Java needs a temp variable or array swap helper.",
        prompt="""
        Return (b, a) using tuple unpacking. No temp variable, no list.
        """,
        fn_name="swap",
        stub="def swap(a, b):\n    raise NotImplementedError\n",
        solution="def swap(a, b):\n    return b, a\n",
        test="assert swap(1, 2) == (2, 1)\nassert swap('x', 'y') == ('y', 'x')\n",
    )
    add(
        slug="unpack-rest",
        track="java-rewire",
        title="Star-unpack head / rest / tail",
        difficulty="easy",
        java_trap="Java arrays force manual index math; Python unpacks.",
        prompt="""
        Given a non-empty sequence, return (first, middle_list, last).
        middle_list is everything between first and last (possibly empty).
        For a single-element sequence, treat first==last and middle=[].
        Actually: require len >= 2. For len==1, raise ValueError.
        """,
        fn_name="head_rest_tail",
        stub="def head_rest_tail(xs):\n    raise NotImplementedError\n",
        solution="""
        def head_rest_tail(xs):
            if len(xs) < 2:
                raise ValueError('need at least 2 elements')
            first, *middle, last = xs
            return first, middle, last
        """,
        test="""
        assert head_rest_tail([1, 2, 3, 4]) == (1, [2, 3], 4)
        assert head_rest_tail((7, 8)) == (7, [], 8)
        try:
            head_rest_tail([1])
            assert False
        except ValueError:
            pass
        """,
    )
    add(
        slug="truthiness-filter",
        track="java-rewire",
        title="Filter by Python truthiness",
        difficulty="easy",
        java_trap="Java has no single truthiness; empty list/0/'' are falsey in Python.",
        prompt="""
        Return a new list keeping only truthy values (use bool protocol, not `is True`).
        """,
        fn_name="keep_truthy",
        stub="def keep_truthy(xs):\n    raise NotImplementedError\n",
        solution="def keep_truthy(xs):\n    return [x for x in xs if x]\n",
        test="""
        assert keep_truthy([0, 1, '', 'a', [], [1], None, False, True]) == [1, 'a', [1], True]
        """,
    )
    add(
        slug="eafp-parse-int",
        track="java-rewire",
        title="EAFP parse ints from mixed list",
        difficulty="easy",
        java_trap="Java LBYL with instanceof; Python prefers try/except (EAFP).",
        prompt="""
        Given a list of mixed objects, return a list of ints successfully parsed
        via int(x). Skip values that raise ValueError or TypeError. Do not
        pre-check types — use EAFP.
        """,
        fn_name="parse_ints",
        stub="def parse_ints(xs):\n    raise NotImplementedError\n",
        solution="""
        def parse_ints(xs):
            out = []
            for x in xs:
                try:
                    out.append(int(x))
                except (TypeError, ValueError):
                    continue
            return out
        """,
        test="""
        assert parse_ints(['1', 2, 'x', None, 3.9, {}, '4']) == [1, 2, 3, 4]
        """,
    )
    add(
        slug="slice-rotate",
        track="java-rewire",
        title="Rotate list with slicing",
        difficulty="easy",
        java_trap="Java Collections.rotate or manual loops; Python slicing is O(n) and clear.",
        prompt="""
        Rotate list xs left by k positions (k may be > len or negative).
        Return a new list. Empty list → empty list.
        """,
        fn_name="rotate_left",
        stub="def rotate_left(xs, k):\n    raise NotImplementedError\n",
        solution="""
        def rotate_left(xs, k):
            n = len(xs)
            if n == 0:
                return []
            k %= n
            return xs[k:] + xs[:k]
        """,
        test="""
        assert rotate_left([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
        assert rotate_left([1, 2, 3], -1) == [3, 1, 2]
        assert rotate_left([], 3) == []
        assert rotate_left([1, 2], 5) == [2, 1]
        """,
    )
    add(
        slug="dict-get-default",
        track="java-rewire",
        title="Nested dict get without KeyError",
        difficulty="easy",
        java_trap="Java Map.get returns null; chaining NPEs. Use .get with defaults.",
        prompt="""
        Return data['user']['profile']['name'] if the path exists, else default.
        Do not use try/except. Do not use pandas.
        """,
        fn_name="nested_name",
        stub="def nested_name(data, default='anonymous'):\n    raise NotImplementedError\n",
        solution="""
        def nested_name(data, default='anonymous'):
            return data.get('user', {}).get('profile', {}).get('name', default)
        """,
        test="""
        assert nested_name({'user': {'profile': {'name': 'Ada'}}}) == 'Ada'
        assert nested_name({'user': {}}) == 'anonymous'
        assert nested_name({}) == 'anonymous'
        assert nested_name({'user': {'profile': {}}}, default='x') == 'x'
        """,
    )
    add(
        slug="enumerate-pairs",
        track="java-rewire",
        title="Index-aware transform with enumerate",
        difficulty="easy",
        java_trap="Java indexed for-loop; Python uses enumerate.",
        prompt="""
        Return list of strings f'{i}:{value}' for each item, i starting at start.
        """,
        fn_name="label_items",
        stub="def label_items(xs, start=0):\n    raise NotImplementedError\n",
        solution="""
        def label_items(xs, start=0):
            return [f'{i}:{v}' for i, v in enumerate(xs, start=start)]
        """,
        test="""
        assert label_items(['a', 'b'], start=1) == ['1:a', '2:b']
        assert label_items([]) == []
        """,
    )
    add(
        slug="zip-strict",
        track="java-rewire",
        title="Zip dict from parallel lists (strict)",
        difficulty="easy",
        java_trap="Java needs a loop and length check; zip(strict=True) is the Python 3.10+ idiom.",
        prompt="""
        Build a dict from keys and values. If lengths differ, raise ValueError.
        Use zip(strict=True) if available; otherwise emulate.
        """,
        fn_name="dict_from_parallel",
        stub="def dict_from_parallel(keys, values):\n    raise NotImplementedError\n",
        solution="""
        def dict_from_parallel(keys, values):
            try:
                return dict(zip(keys, values, strict=True))
            except TypeError:
                if len(keys) != len(values):
                    raise ValueError('length mismatch')
                return dict(zip(keys, values))
        """,
        test="""
        assert dict_from_parallel(['a', 'b'], [1, 2]) == {'a': 1, 'b': 2}
        try:
            dict_from_parallel(['a'], [1, 2])
            assert False
        except (ValueError, TypeError):
            pass
        """,
    )
    add(
        slug="is-vs-eq",
        track="java-rewire",
        title="Identity vs equality helper",
        difficulty="easy",
        java_trap="Java == is reference for objects; equals() for value. Python == is value, is is identity.",
        prompt="""
        Return a tuple (equal, identical) for a and b comparing with == and is.
        """,
        fn_name="compare_pair",
        stub="def compare_pair(a, b):\n    raise NotImplementedError\n",
        solution="def compare_pair(a, b):\n    return (a == b, a is b)\n",
        test="""
        x = [1]
        y = [1]
        assert compare_pair(x, y) == (True, False)
        assert compare_pair(x, x) == (True, True)
        assert compare_pair(None, None) == (True, True)
        """,
    )
    add(
        slug="walrus-chunk-read",
        track="java-rewire",
        title="Walrus operator chunk loop",
        difficulty="medium",
        java_trap="Java while((n=read())!=-1); Python 3.8+ walrus does the same cleanly.",
        prompt="""
        Given a callable read_chunk() that returns a list of items or [] when done,
        collect all items into one list. Use the walrus operator in a while loop.
        Do not call read_chunk more than necessary.
        """,
        fn_name="drain_chunks",
        stub="def drain_chunks(read_chunk):\n    raise NotImplementedError\n",
        solution="""
        def drain_chunks(read_chunk):
            out = []
            while chunk := read_chunk():
                out.extend(chunk)
            return out
        """,
        test="""
        data = iter([[1, 2], [3], []])
        assert drain_chunks(lambda: next(data)) == [1, 2, 3]
        """,
    )
    add(
        slug="context-temp-file",
        track="java-rewire",
        title="with-statement temp file pattern",
        difficulty="medium",
        java_trap="Java try-with-resources; Python `with` is the same idea — always show it.",
        prompt="""
        Write text to path using a with-open context manager (utf-8), then read it
        back and return the content. Truncate/overwrite if exists.
        """,
        fn_name="write_and_read",
        stub="def write_and_read(path, text):\n    raise NotImplementedError\n",
        solution="""
        def write_and_read(path, text):
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        """,
        test="""
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 't.txt')
            assert write_and_read(p, 'hello') == 'hello'
        """,
    )
    add(
        slug="fstring-debug",
        track="java-rewire",
        title="Debug f-string self-documenting",
        difficulty="easy",
        java_trap="Java string concat / SLF4J; Python 3.8 f'{x=}' is interview candy when used tastefully.",
        prompt="""
        Given name and score, return a debug string exactly like:
        name='Ada' score=99
        using self-documenting f-string syntax (no manual labels beyond the vars).
        """,
        fn_name="debug_score",
        stub="def debug_score(name, score):\n    raise NotImplementedError\n",
        solution="def debug_score(name, score):\n    return f'{name=} {score=}'\n",
        test="assert debug_score('Ada', 99) == \"name='Ada' score=99\"\n",
    )
    add(
        slug="match-http",
        track="java-rewire",
        title="Structural pattern match on status",
        difficulty="medium",
        java_trap="Java switch expressions; Python 3.10 match/case with guards.",
        prompt="""
        Classify HTTP status code:
          1xx -> 'informational'
          2xx -> 'success'
          3xx -> 'redirect'
          4xx -> 'client_error'
          5xx -> 'server_error'
          else -> 'invalid'
        Use match/case (not a chain of ifs).
        """,
        fn_name="http_class",
        stub="def http_class(code):\n    raise NotImplementedError\n",
        solution="""
        def http_class(code):
            match code:
                case c if 100 <= c <= 199:
                    return 'informational'
                case c if 200 <= c <= 299:
                    return 'success'
                case c if 300 <= c <= 399:
                    return 'redirect'
                case c if 400 <= c <= 499:
                    return 'client_error'
                case c if 500 <= c <= 599:
                    return 'server_error'
                case _:
                    return 'invalid'
        """,
        test="""
        assert http_class(201) == 'success'
        assert http_class(404) == 'client_error'
        assert http_class(99) == 'invalid'
        assert http_class(503) == 'server_error'
        """,
    )
    add(
        slug="kwargs-merge-config",
        track="java-rewire",
        title="Kwargs overlay on defaults",
        difficulty="easy",
        java_trap="Java Builder pattern; Python dict merge | or {**a, **b}.",
        prompt="""
        Merge defaults and overrides (overrides win). Return a new dict.
        Neither input should be mutated.
        """,
        fn_name="merge_config",
        stub="def merge_config(defaults, overrides):\n    raise NotImplementedError\n",
        solution="""
        def merge_config(defaults, overrides):
            return {**defaults, **overrides}
        """,
        test="""
        d = {'a': 1, 'b': 2}
        o = {'b': 9, 'c': 3}
        assert merge_config(d, o) == {'a': 1, 'b': 9, 'c': 3}
        assert d == {'a': 1, 'b': 2}
        """,
    )
    add(
        slug="pathlib-suffix-walk",
        track="java-rewire",
        title="Pathlib collect suffixes",
        difficulty="medium",
        java_trap="Java NIO Files.walk; Python pathlib is the modern answer.",
        prompt="""
        Recursively find all files under root with the given suffix (e.g. '.py').
        Return sorted paths as strings. Use pathlib.
        """,
        fn_name="find_by_suffix",
        stub="def find_by_suffix(root, suffix):\n    raise NotImplementedError\n",
        solution="""
        from pathlib import Path

        def find_by_suffix(root, suffix):
            root = Path(root)
            return sorted(str(p) for p in root.rglob(f'*{suffix}') if p.is_file())
        """,
        test="""
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / 'a.py').write_text('x')
            (p / 'sub').mkdir()
            (p / 'sub' / 'b.py').write_text('y')
            (p / 'c.txt').write_text('z')
            got = find_by_suffix(d, '.py')
            assert len(got) == 2
            assert all(x.endswith('.py') for x in got)
        """,
    )

    # ─── 02 data-model (12) ────────────────────────────────────────────
    add(
        slug="repr-vs-str",
        track="data-model",
        title="Point with __repr__ and __str__",
        difficulty="easy",
        java_trap="Java toString serves both; Python splits debug (__repr__) vs human (__str__).",
        prompt="""
        Implement class Point(x, y) with:
          str(p) -> '(x, y)'
          repr(p) -> 'Point(x, y)' with values.
        """,
        fn_name="Point",
        stub="""
        class Point:
            def __init__(self, x, y):
                raise NotImplementedError
        """,
        solution="""
        class Point:
            def __init__(self, x, y):
                self.x = x
                self.y = y

            def __str__(self):
                return f'({self.x}, {self.y})'

            def __repr__(self):
                return f'Point({self.x}, {self.y})'
        """,
        test="""
        p = Point(1, 2)
        assert str(p) == '(1, 2)'
        assert repr(p) == 'Point(1, 2)'
        """,
    )
    add(
        slug="eq-hash-frozen",
        track="data-model",
        title="Equality + hash for value object",
        difficulty="medium",
        java_trap="Java equals/hashCode contract; same in Python — mutable hashed objects are a footgun.",
        prompt="""
        Implement immutable UserId(value: str) usable as dict keys.
        Equal when value equal. Raise TypeError if value is not str.
        """,
        fn_name="UserId",
        stub="""
        class UserId:
            def __init__(self, value):
                raise NotImplementedError
        """,
        solution="""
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
        """,
        test="""
        a = UserId('u1')
        b = UserId('u1')
        assert a == b
        assert hash(a) == hash(b)
        d = {a: 10}
        assert d[b] == 10
        try:
            UserId(1)
            assert False
        except TypeError:
            pass
        """,
    )
    add(
        slug="dataclass-order",
        track="data-model",
        title="Ordered dataclass",
        difficulty="easy",
        java_trap="Java record + Comparable; Python dataclass(order=True).",
        prompt="""
        Create a dataclass Version(major, minor, patch) that sorts naturally
        and is frozen. Field order defines comparison.
        """,
        fn_name="Version",
        stub="""
        from dataclasses import dataclass

        @dataclass
        class Version:
            pass
        """,
        solution="""
        from dataclasses import dataclass

        @dataclass(order=True, frozen=True)
        class Version:
            major: int
            minor: int
            patch: int
        """,
        test="""
        assert Version(1, 2, 0) < Version(1, 10, 0)
        assert Version(1, 0, 0) == Version(1, 0, 0)
        xs = [Version(2, 0, 0), Version(1, 9, 9), Version(1, 10, 0)]
        assert sorted(xs)[0] == Version(1, 9, 9)
        """,
    )
    add(
        slug="getitem-vector",
        track="data-model",
        title="Sequence protocol Vector",
        difficulty="medium",
        java_trap="Java List interface; Python __len__ + __getitem__ enables iteration/slicing.",
        prompt="""
        Vector wrapping a list of numbers. Support len(), indexing, and slicing
        (slicing returns a new Vector). Iteration should work automatically.
        """,
        fn_name="Vector",
        stub="""
        class Vector:
            def __init__(self, data):
                raise NotImplementedError
        """,
        solution="""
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
        """,
        test="""
        v = Vector([10, 20, 30, 40])
        assert len(v) == 4
        assert v[1] == 20
        assert list(v) == [10, 20, 30, 40]
        assert list(v[1:3]) == [20, 30]
        assert isinstance(v[1:3], Vector)
        """,
    )
    add(
        slug="context-timer",
        track="data-model",
        title="Context manager timer",
        difficulty="medium",
        java_trap="Java AutoCloseable; Python __enter__/__exit__ or contextlib.",
        prompt="""
        Timer context manager. On exit, set .elapsed to seconds (float) spent inside.
        Use time.perf_counter. Suppress nothing.
        """,
        fn_name="Timer",
        stub="""
        class Timer:
            def __enter__(self):
                raise NotImplementedError
        """,
        solution="""
        import time

        class Timer:
            def __enter__(self):
                self._start = time.perf_counter()
                self.elapsed = None
                return self

            def __exit__(self, exc_type, exc, tb):
                self.elapsed = time.perf_counter() - self._start
                return False
        """,
        test="""
        import time
        with Timer() as t:
            time.sleep(0.01)
        assert t.elapsed is not None and t.elapsed >= 0.005
        """,
    )
    add(
        slug="contextlib-closing",
        track="data-model",
        title="contextlib.contextmanager generator",
        difficulty="medium",
        java_trap="Generator-based resource lifecycle is a Python-specific idiom interviewers love.",
        prompt="""
        Write @contextmanager function acquired(lock) that acquires lock (call .acquire()),
        yields the lock, and always releases in finally.
        """,
        fn_name="acquired",
        stub="""
        from contextlib import contextmanager

        @contextmanager
        def acquired(lock):
            raise NotImplementedError
            yield lock
        """,
        solution="""
        from contextlib import contextmanager

        @contextmanager
        def acquired(lock):
            lock.acquire()
            try:
                yield lock
            finally:
                lock.release()
        """,
        test="""
        class L:
            def __init__(self):
                self.n = 0
            def acquire(self):
                self.n += 1
            def release(self):
                self.n -= 1
        lock = L()
        with acquired(lock) as x:
            assert x is lock and lock.n == 1
        assert lock.n == 0
        try:
            with acquired(lock):
                raise RuntimeError('boom')
        except RuntimeError:
            pass
        assert lock.n == 0
        """,
    )
    add(
        slug="callable-counter",
        track="data-model",
        title="Callable object with __call__",
        difficulty="easy",
        java_trap="Java Function/Supplier interfaces; Python any object can be callable.",
        prompt="""
        Counter() instance: each call increments and returns the new count.
        Start at 0; first call returns 1.
        """,
        fn_name="CounterCall",
        stub="""
        class CounterCall:
            def __call__(self):
                raise NotImplementedError
        """,
        solution="""
        class CounterCall:
            def __init__(self):
                self.count = 0

            def __call__(self):
                self.count += 1
                return self.count
        """,
        test="""
        c = CounterCall()
        assert c() == 1 and c() == 2 and c.count == 2
        """,
    )
    add(
        slug="property-validated",
        track="data-model",
        title="Validated property",
        difficulty="medium",
        java_trap="Java getters/setters; Python @property keeps attribute syntax.",
        prompt="""
        class Temperature with .celsius property. Setter rejects values below -273.15
        with ValueError. Init via Temperature(celsius=...).
        """,
        fn_name="Temperature",
        stub="""
        class Temperature:
            def __init__(self, celsius):
                raise NotImplementedError
        """,
        solution="""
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
        """,
        test="""
        t = Temperature(25)
        assert t.celsius == 25
        t.celsius = 0
        try:
            t.celsius = -300
            assert False
        except ValueError:
            pass
        """,
    )
    add(
        slug="protocol-dumpable",
        track="data-model",
        title="Typing Protocol for dump()",
        difficulty="medium",
        java_trap="Java interfaces; Python Protocol is structural typing (duck typing + types).",
        prompt="""
        Define Protocol Dumpable with method dump(self) -> dict.
        Implement to_jsonable(obj: Dumpable) -> dict that calls dump().
        Also implement User(name) with dump.
        (Runtime check optional; focus on Protocol + function.)
        """,
        fn_name="to_jsonable",
        stub="""
        from typing import Protocol

        class Dumpable(Protocol):
            pass

        class User:
            def __init__(self, name):
                self.name = name

        def to_jsonable(obj):
            raise NotImplementedError
        """,
        solution="""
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
        """,
        test="""
        assert to_jsonable(User('Ada')) == {'name': 'Ada'}
        """,
    )
    add(
        slug="slots-memory",
        track="data-model",
        title="__slots__ tiny record",
        difficulty="easy",
        java_trap="Java objects have fixed fields; Python __dict__ is flexible but heavier — slots when it matters.",
        prompt="""
        class Node with __slots__ = ('value', 'next'). Init value, next=None.
        Assigning an unknown attribute must raise AttributeError.
        """,
        fn_name="Node",
        stub="""
        class Node:
            def __init__(self, value, next=None):
                raise NotImplementedError
        """,
        solution="""
        class Node:
            __slots__ = ('value', 'next')

            def __init__(self, value, next=None):
                self.value = value
                self.next = next
        """,
        test="""
        n = Node(1)
        assert n.value == 1 and n.next is None
        try:
            n.foo = 1
            assert False
        except AttributeError:
            pass
        """,
    )
    add(
        slug="descriptor-logged-attr",
        track="data-model",
        title="Simple data descriptor",
        difficulty="hard",
        java_trap="Rare in Java; descriptors power @property and ORMs — senior signal if you know them.",
        prompt="""
        LoggedAttr descriptor: stores per-instance value under a private name.
        On set, append (name, value) to instance._log list (create if missing).
        On get, return stored value or default if unset.
        class Demo: x = LoggedAttr('x', default=0)
        """,
        fn_name="LoggedAttr",
        stub="""
        class LoggedAttr:
            def __init__(self, name, default=None):
                raise NotImplementedError
        """,
        solution="""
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
        """,
        test="""
        d = Demo()
        assert d.x == 0
        d.x = 5
        assert d.x == 5 and d._log == [('x', 5)]
        """,
    )
    add(
        slug="abc-repository",
        track="data-model",
        title="ABC repository interface",
        difficulty="medium",
        java_trap="Java abstract class/interface; Python abc.ABC + @abstractmethod.",
        prompt="""
        Abstract Repository with abstract get(id) and save(entity).
        InMemoryRepo implements with a dict. save uses entity.id as key.
        """,
        fn_name="InMemoryRepo",
        stub="""
        from abc import ABC, abstractmethod

        class Repository(ABC):
            pass

        class InMemoryRepo(Repository):
            pass
        """,
        solution="""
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
        """,
        test="""
        class Ent:
            def __init__(self, id, name):
                self.id = id
                self.name = name
        repo = InMemoryRepo()
        e = Ent(1, 'a')
        repo.save(e)
        assert repo.get(1) is e
        try:
            Repository()
            assert False
        except TypeError:
            pass
        """,
    )

    # ─── 03 iterators (15) ─────────────────────────────────────────────
    add(
        slug="gen-countdown",
        track="iterators",
        title="Countdown generator",
        difficulty="easy",
        java_trap="Java Iterator/Stream; Python yield is lighter and stateful.",
        prompt="Yield n, n-1, ... 1. If n<=0, yield nothing.",
        fn_name="countdown",
        stub="def countdown(n):\n    raise NotImplementedError\n",
        solution="""
        def countdown(n):
            while n > 0:
                yield n
                n -= 1
        """,
        test="assert list(countdown(3)) == [3, 2, 1] and list(countdown(0)) == []\n",
    )
    add(
        slug="gen-exhaust-once",
        track="iterators",
        title="Generators are single-pass",
        difficulty="easy",
        java_trap="Java Streams also single-pass; candidates forget and 'reuse' a generator.",
        prompt="""
        Implement sum_twice(iterable) that tries to sum an iterable twice and returns
        (first_sum, second_sum). This demonstrates generators exhaust.
        """,
        fn_name="sum_twice",
        stub="def sum_twice(iterable):\n    raise NotImplementedError\n",
        solution="""
        def sum_twice(iterable):
            # sum() calls iter() each time — lists re-iterate; generators stay exhausted.
            first = sum(iterable)
            second = sum(iterable)
            return first, second
        """,
        test="""
        assert sum_twice([1, 2, 3]) == (6, 6)
        assert sum_twice(x for x in [1, 2, 3]) == (6, 0)
        """,
    )
    add(
        slug="yield-from-flatten",
        track="iterators",
        title="yield from flatten one level",
        difficulty="easy",
        java_trap="Java flatMap; Python yield from delegates iteration.",
        prompt="Flatten one level: flatten([[1,2],[3],[],[4,5]]) -> 1..5 as generator.",
        fn_name="flatten",
        stub="def flatten(list_of_lists):\n    raise NotImplementedError\n",
        solution="""
        def flatten(list_of_lists):
            for xs in list_of_lists:
                yield from xs
        """,
        test="assert list(flatten([[1, 2], [3], [], [4, 5]])) == [1, 2, 3, 4, 5]\n",
    )
    add(
        slug="sliding-window",
        track="iterators",
        title="Sliding window iterator",
        difficulty="medium",
        java_trap="Common ML/backend batching cousin; use collections.deque.",
        prompt="""
        Yield tuples of size size over xs. If len(xs) < size, yield nothing.
        """,
        fn_name="window",
        stub="def window(xs, size):\n    raise NotImplementedError\n",
        solution="""
        from collections import deque

        def window(xs, size):
            if size <= 0:
                raise ValueError('size must be positive')
            it = iter(xs)
            buf = deque(maxlen=size)
            for _ in range(size):
                try:
                    buf.append(next(it))
                except StopIteration:
                    return
            yield tuple(buf)
            for item in it:
                buf.append(item)
                yield tuple(buf)
        """,
        test="""
        assert list(window([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
        assert list(window([1, 2], 3)) == []
        """,
    )
    add(
        slug="batched-iter",
        track="iterators",
        title="Batch iterable into lists of n",
        difficulty="medium",
        java_trap="Guava Lists.partition; Python 3.12 itertools.batched — implement yourself.",
        prompt="""
        Yield lists of at most n items from iterable. Last batch may be smaller.
        n must be >= 1.
        """,
        fn_name="batched",
        stub="def batched(iterable, n):\n    raise NotImplementedError\n",
        solution="""
        def batched(iterable, n):
            if n < 1:
                raise ValueError('n must be >= 1')
            batch = []
            for item in iterable:
                batch.append(item)
                if len(batch) == n:
                    yield batch
                    batch = []
            if batch:
                yield batch
        """,
        test="""
        assert list(batched(range(5), 2)) == [[0, 1], [2, 3], [4]]
        assert list(batched([], 3)) == []
        """,
    )
    add(
        slug="itertools-groupby-words",
        track="iterators",
        title="groupby runs of consecutive keys",
        difficulty="medium",
        java_trap="groupby only groups *consecutive* keys — classic interview trap.",
        prompt="""
        Given a pre-sorted list of (key, value), return dict key -> list of values
        using itertools.groupby.
        """,
        fn_name="group_sorted",
        stub="def group_sorted(pairs):\n    raise NotImplementedError\n",
        solution="""
        from itertools import groupby
        from operator import itemgetter

        def group_sorted(pairs):
            out = {}
            for key, group in groupby(pairs, key=itemgetter(0)):
                out[key] = [v for _, v in group]
            return out
        """,
        test="""
        pairs = [('a', 1), ('a', 2), ('b', 3), ('c', 4), ('c', 5)]
        assert group_sorted(pairs) == {'a': [1, 2], 'b': [3], 'c': [4, 5]}
        """,
    )
    add(
        slug="islice-page",
        track="iterators",
        title="Pagination with islice",
        difficulty="easy",
        java_trap="Stream.skip/limit; itertools.islice is the stdlib tool.",
        prompt="Return page (0-based) of size page_size from xs as a list.",
        fn_name="page",
        stub="def page(xs, page_size, page_idx):\n    raise NotImplementedError\n",
        solution="""
        from itertools import islice

        def page(xs, page_size, page_idx):
            start = page_idx * page_size
            return list(islice(xs, start, start + page_size))
        """,
        test="assert page(range(10), 3, 1) == [3, 4, 5]\n",
    )
    add(
        slug="tee-branch",
        track="iterators",
        title="tee for dual pass",
        difficulty="medium",
        java_trap="Need two passes over a one-shot iterator without list() — itertools.tee.",
        prompt="""
        Given a one-shot iterable of numbers, return (count, total) without
        converting the whole thing to a list first. Use itertools.tee.
        """,
        fn_name="count_and_sum",
        stub="def count_and_sum(iterable):\n    raise NotImplementedError\n",
        solution="""
        from itertools import tee

        def count_and_sum(iterable):
            a, b = tee(iterable)
            return sum(1 for _ in a), sum(b)
        """,
        test="assert count_and_sum(x for x in [1, 2, 3, 4]) == (4, 10)\n",
    )
    add(
        slug="accumulate-running",
        track="iterators",
        title="Running balance with accumulate",
        difficulty="easy",
        java_trap="Manual loop is fine; accumulate shows stdlib fluency.",
        prompt="Given deltas starting from 0, return list of running balances via itertools.accumulate.",
        fn_name="running_balance",
        stub="def running_balance(deltas):\n    raise NotImplementedError\n",
        solution="""
        from itertools import accumulate

        def running_balance(deltas):
            return list(accumulate(deltas))
        """,
        test="assert running_balance([5, -2, 3]) == [5, 3, 6]\n",
    )
    add(
        slug="unique-everseen",
        track="iterators",
        title="Unique ever-seen lazy",
        difficulty="medium",
        java_trap="LinkedHashSet; Python generator + set for lazy unique.",
        prompt="Yield unique items preserving first-seen order (lazy).",
        fn_name="unique_everseen",
        stub="def unique_everseen(iterable):\n    raise NotImplementedError\n",
        solution="""
        def unique_everseen(iterable):
            seen = set()
            for item in iterable:
                if item not in seen:
                    seen.add(item)
                    yield item
        """,
        test="assert list(unique_everseen([1, 2, 1, 3, 2])) == [1, 2, 3]\n",
    )
    add(
        slug="roundrobin",
        track="iterators",
        title="Round-robin merge",
        difficulty="hard",
        java_trap="Fair scheduling across iterators — good concurrency mental model.",
        prompt="""
        Round-robin yield from multiple iterables until all exhausted.
        Skip exhausted ones. roundrobin('ABC', 'D', 'EF') -> A D E B F C
        """,
        fn_name="roundrobin",
        stub="def roundrobin(*iterables):\n    raise NotImplementedError\n",
        solution="""
        from itertools import cycle, islice

        def roundrobin(*iterables):
            iterators = [iter(it) for it in iterables]
            pending = len(iterators)
            nexts = cycle(iter(it).__next__ for it in iterators)
            while pending:
                try:
                    for next_fn in nexts:
                        yield next_fn()
                except StopIteration:
                    pending -= 1
                    nexts = cycle(islice(nexts, pending))
        """,
        test="assert ''.join(roundrobin('ABC', 'D', 'EF')) == 'ADEBFC'\n",
    )
    add(
        slug="pipeline-lazy",
        track="iterators",
        title="Lazy processing pipeline",
        difficulty="medium",
        java_trap="Stream pipeline; keep generators — no intermediate lists.",
        prompt="""
        pipeline(nums): yield str(n*n) for even n only, lazy.
        """,
        fn_name="pipeline",
        stub="def pipeline(nums):\n    raise NotImplementedError\n",
        solution="""
        def pipeline(nums):
            return (str(n * n) for n in nums if n % 2 == 0)
        """,
        test="""
        g = pipeline([1, 2, 3, 4])
        assert next(g) == '4'
        assert list(g) == ['16']
        """,
    )
    add(
        slug="send-running-avg",
        track="iterators",
        title="Generator .send for running average",
        difficulty="hard",
        java_trap="Coroutines via send() — niche but shows depth beyond for-loops.",
        prompt="""
        running_avg() coroutine: prime with next()/__next__, then send numbers.
        After each send, yield the arithmetic mean so far. Send None to stop.
        """,
        fn_name="running_avg",
        stub="def running_avg():\n    raise NotImplementedError\n",
        solution="""
        def running_avg():
            total = 0.0
            count = 0
            avg = None
            while True:
                x = yield avg
                if x is None:
                    return
                total += x
                count += 1
                avg = total / count
        """,
        test="""
        g = running_avg()
        next(g)
        assert g.send(10) == 10
        assert g.send(20) == 15
        assert g.send(30) == 20
        """,
    )
    add(
        slug="iter-with-sentinel",
        track="iterators",
        title="iter(callable, sentinel)",
        difficulty="medium",
        java_trap="Two-arg iter is underused and very Pythonic for readers.",
        prompt="""
        drain_reader(read_fn, sentinel='') collects read_fn() results until sentinel.
        Use iter(read_fn, sentinel).
        """,
        fn_name="drain_reader",
        stub="def drain_reader(read_fn, sentinel=''):\n    raise NotImplementedError\n",
        solution="""
        def drain_reader(read_fn, sentinel=''):
            return list(iter(read_fn, sentinel))
        """,
        test="""
        chunks = iter(['ab', 'cd', ''])
        assert drain_reader(lambda: next(chunks), '') == ['ab', 'cd']
        """,
    )
    add(
        slug="pairwise-diff",
        track="iterators",
        title="Pairwise differences",
        difficulty="easy",
        java_trap="Implement pairwise (itertools.pairwise in 3.10+).",
        prompt="Return list of (b-a) for consecutive pairs in xs.",
        fn_name="diffs",
        stub="def diffs(xs):\n    raise NotImplementedError\n",
        solution="""
        def diffs(xs):
            it = iter(xs)
            try:
                prev = next(it)
            except StopIteration:
                return []
            out = []
            for cur in it:
                out.append(cur - prev)
                prev = cur
            return out
        """,
        test="assert diffs([1, 4, 9, 16]) == [3, 5, 7] and diffs([1]) == []\n",
    )

    # Continue in part 2 via more adds — functions, collections, etc.
    _add_functions(add)
    _add_collections(add)
    _add_algorithms(add)
    _add_concurrency(add)
    _add_backend(add)
    _add_ai(add)
    _add_typing(add)
    return xs


def _add_functions(add):
    add(
        slug="closure-maker",
        track="functions",
        title="Closure factory",
        difficulty="easy",
        java_trap="Java lambdas capture effectively-final; Python closes over names (late binding!).",
        prompt="make_multiplier(n) returns a function that multiplies its argument by n.",
        fn_name="make_multiplier",
        stub="def make_multiplier(n):\n    raise NotImplementedError\n",
        solution="def make_multiplier(n):\n    def inner(x):\n        return x * n\n    return inner\n",
        test="assert make_multiplier(3)(4) == 12\n",
    )
    add(
        slug="late-binding-trap",
        track="functions",
        title="Fix late-binding lambdas",
        difficulty="medium",
        java_trap="Classic Python gotcha: lambdas in loop capture variable, not value.",
        prompt="""
        make_adders(n) should return a list of n functions where funcs[i](x) == x+i.
        Fix the late-binding bug (do not use a class).
        """,
        fn_name="make_adders",
        stub="def make_adders(n):\n    raise NotImplementedError\n",
        solution="""
        def make_adders(n):
            return [lambda x, i=i: x + i for i in range(n)]
        """,
        test="""
        fs = make_adders(3)
        assert [f(10) for f in fs] == [10, 11, 12]
        """,
    )
    add(
        slug="mutable-default",
        track="functions",
        title="Safe default for accumulating list",
        difficulty="easy",
        java_trap="Mutable default args are shared — deadly interview filter.",
        prompt="append_item(item, bucket=None) appends to bucket (new list if None) and returns it.",
        fn_name="append_item",
        stub="def append_item(item, bucket=None):\n    raise NotImplementedError\n",
        solution="""
        def append_item(item, bucket=None):
            if bucket is None:
                bucket = []
            bucket.append(item)
            return bucket
        """,
        test="""
        assert append_item(1) == [1]
        assert append_item(2) == [2]
        b = []
        append_item(1, b)
        append_item(2, b)
        assert b == [1, 2]
        """,
    )
    add(
        slug="decorator-time",
        track="functions",
        title="Timing decorator with wraps",
        difficulty="medium",
        java_trap="Annotations/AOP; Python decorators + functools.wraps preserve metadata.",
        prompt="""
        timed(fn) decorator: set fn_wrapper.last_elapsed after each call (perf_counter).
        Preserve __name__ via wraps.
        """,
        fn_name="timed",
        stub="def timed(fn):\n    raise NotImplementedError\n",
        solution="""
        import time
        from functools import wraps

        def timed(fn):
            @wraps(fn)
            def wrapper(*args, **kwargs):
                start = time.perf_counter()
                try:
                    return fn(*args, **kwargs)
                finally:
                    wrapper.last_elapsed = time.perf_counter() - start
            wrapper.last_elapsed = None
            return wrapper
        """,
        test="""
        @timed
        def add(a, b):
            return a + b
        assert add.__name__ == 'add'
        assert add(2, 3) == 5
        assert add.last_elapsed is not None
        """,
    )
    add(
        slug="decorator-retry",
        track="functions",
        title="Parameterized retry decorator",
        difficulty="medium",
        java_trap="Resilience4j annotations; show decorator factories (decorator with args).",
        prompt="""
        retry(times, exceptions=(Exception,)) retries the function up to times
        on matching exceptions. After final failure, re-raise.
        """,
        fn_name="retry",
        stub="def retry(times, exceptions=(Exception,)):\n    raise NotImplementedError\n",
        solution="""
        from functools import wraps

        def retry(times, exceptions=(Exception,)):
            def deco(fn):
                @wraps(fn)
                def wrapper(*args, **kwargs):
                    last = None
                    for _ in range(times):
                        try:
                            return fn(*args, **kwargs)
                        except exceptions as e:
                            last = e
                    raise last
                return wrapper
            return deco
        """,
        test="""
        state = {'n': 0}
        @retry(3, exceptions=(ValueError,))
        def flaky():
            state['n'] += 1
            if state['n'] < 3:
                raise ValueError('nope')
            return 'ok'
        assert flaky() == 'ok' and state['n'] == 3
        """,
    )
    add(
        slug="lru-cache-fib",
        track="functions",
        title="lru_cache fibonacci",
        difficulty="easy",
        java_trap="Memoization by hand vs @lru_cache — know both.",
        prompt="fib(n) with functools.lru_cache. n>=0, fib(0)=0, fib(1)=1.",
        fn_name="fib",
        stub="def fib(n):\n    raise NotImplementedError\n",
        solution="""
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def fib(n):
            if n < 2:
                return n
            return fib(n - 1) + fib(n - 2)
        """,
        test="assert fib(10) == 55 and fib(0) == 0\n",
    )
    add(
        slug="partial-sort-key",
        track="functions",
        title="partial for sort key",
        difficulty="easy",
        java_trap="Comparator.comparing; functools.partial binds args.",
        prompt="""
        sort_by_field(rows, field) returns rows sorted by dict field ascending,
        using functools.partial or operator.itemgetter (either ok).
        """,
        fn_name="sort_by_field",
        stub="def sort_by_field(rows, field):\n    raise NotImplementedError\n",
        solution="""
        from operator import itemgetter

        def sort_by_field(rows, field):
            return sorted(rows, key=itemgetter(field))
        """,
        test="""
        rows = [{'n': 'b', 'v': 2}, {'n': 'a', 'v': 1}]
        assert sort_by_field(rows, 'n')[0]['n'] == 'a'
        """,
    )
    add(
        slug="singledispatch-jsonish",
        track="functions",
        title="singledispatch serializer",
        difficulty="medium",
        java_trap="Visitor / overload; singledispatch is the stdlib multimethod.",
        prompt="""
        to_jsonish(obj):
          None -> None
          (bool,int,float,str) -> as-is
          list/tuple -> list of to_jsonish
          dict -> {str(k): to_jsonish(v)}
        Use functools.singledispatch.
        """,
        fn_name="to_jsonish",
        stub="def to_jsonish(obj):\n    raise NotImplementedError\n",
        solution="""
        from functools import singledispatch

        @singledispatch
        def to_jsonish(obj):
            raise TypeError(f'Unsupported: {type(obj)}')

        @to_jsonish.register(type(None))
        def _(obj):
            return None

        @to_jsonish.register(bool)
        @to_jsonish.register(int)
        @to_jsonish.register(float)
        @to_jsonish.register(str)
        def _(obj):
            return obj

        @to_jsonish.register(list)
        @to_jsonish.register(tuple)
        def _(obj):
            return [to_jsonish(x) for x in obj]

        @to_jsonish.register(dict)
        def _(obj):
            return {str(k): to_jsonish(v) for k, v in obj.items()}
        """,
        test="""
        assert to_jsonish({'a': [1, True, None]}) == {'a': [1, True, None]}
        """,
    )
    add(
        slug="callback-compose",
        track="functions",
        title="Function composition",
        difficulty="easy",
        java_trap="Function.andThen; compose(f,g)(x) == f(g(x)).",
        prompt="compose(f, g) returns a function that computes f(g(x)).",
        fn_name="compose",
        stub="def compose(f, g):\n    raise NotImplementedError\n",
        solution="def compose(f, g):\n    return lambda x: f(g(x))\n",
        test="assert compose(lambda x: x + 1, lambda x: x * 2)(3) == 7\n",
    )
    add(
        slug="map-filter-reduce",
        track="functions",
        title="map/filter/reduce pipeline",
        difficulty="easy",
        java_trap="Streams map/filter/reduce — know Python equivalents and when list comps win.",
        prompt="sum_squares_of_odds(xs) via filter/map/sum (or reduce). Odds only, square, sum.",
        fn_name="sum_squares_of_odds",
        stub="def sum_squares_of_odds(xs):\n    raise NotImplementedError\n",
        solution="""
        def sum_squares_of_odds(xs):
            return sum(map(lambda x: x * x, filter(lambda x: x % 2 == 1, xs)))
        """,
        test="assert sum_squares_of_odds([1, 2, 3, 4, 5]) == 35\n",
    )
    add(
        slug="decorator-count-calls",
        track="functions",
        title="Count calls decorator",
        difficulty="easy",
        java_trap="Simple decorator state on wrapper attributes.",
        prompt="count_calls(fn) adds .calls attribute starting at 0, increments each invocation.",
        fn_name="count_calls",
        stub="def count_calls(fn):\n    raise NotImplementedError\n",
        solution="""
        from functools import wraps

        def count_calls(fn):
            @wraps(fn)
            def wrapper(*args, **kwargs):
                wrapper.calls += 1
                return fn(*args, **kwargs)
            wrapper.calls = 0
            return wrapper
        """,
        test="""
        @count_calls
        def f(x):
            return x
        f(1); f(2)
        assert f.calls == 2
        """,
    )
    add(
        slug="cache-method-per-instance",
        track="functions",
        title="cached_property style",
        difficulty="medium",
        java_trap="Lazy init fields; functools.cached_property is the modern answer.",
        prompt="""
        class Loader with expensive() method that should compute once per instance.
        Use functools.cached_property. expensive returns len(self.data) * 2 and
        increments self.hits each real computation.
        """,
        fn_name="Loader",
        stub="""
        class Loader:
            def __init__(self, data):
                raise NotImplementedError
        """,
        solution="""
        from functools import cached_property

        class Loader:
            def __init__(self, data):
                self.data = data
                self.hits = 0

            @cached_property
            def expensive(self):
                self.hits += 1
                return len(self.data) * 2
        """,
        test="""
        L = Loader([1, 2, 3])
        assert L.expensive == 6 and L.expensive == 6 and L.hits == 1
        """,
    )


def _add_collections(add):
    add(
        slug="counter-anagram",
        track="collections",
        title="Anagram check with Counter",
        difficulty="easy",
        java_trap="HashMap frequency tables; Counter is the idiom.",
        prompt="are_anagrams(a, b) ignoring spaces and case.",
        fn_name="are_anagrams",
        stub="def are_anagrams(a, b):\n    raise NotImplementedError\n",
        solution="""
        from collections import Counter

        def are_anagrams(a, b):
            norm = lambda s: Counter(ch.lower() for ch in s if not ch.isspace())
            return norm(a) == norm(b)
        """,
        test="assert are_anagrams('Listen', 'Silent') and not are_anagrams('foo', 'bar')\n",
    )
    add(
        slug="defaultdict-graph",
        track="collections",
        title="Adjacency list with defaultdict",
        difficulty="easy",
        java_trap="computeIfAbsent; defaultdict(list) is cleaner.",
        prompt="build_graph(edges) where edges is list of (u,v) undirected → dict node->sorted neighbors.",
        fn_name="build_graph",
        stub="def build_graph(edges):\n    raise NotImplementedError\n",
        solution="""
        from collections import defaultdict

        def build_graph(edges):
            g = defaultdict(list)
            for u, v in edges:
                g[u].append(v)
                g[v].append(u)
            return {k: sorted(vs) for k, vs in g.items()}
        """,
        test="assert build_graph([(1, 2), (2, 3)]) == {1: [2], 2: [1, 3], 3: [2]}\n",
    )
    add(
        slug="deque-palindrome",
        track="collections",
        title="Palindrome with deque",
        difficulty="easy",
        java_trap="ArrayDeque; collections.deque for O(1) both ends.",
        prompt="is_palindrome(s) alphanumeric only, case-insensitive, using deque.",
        fn_name="is_palindrome",
        stub="def is_palindrome(s):\n    raise NotImplementedError\n",
        solution="""
        from collections import deque

        def is_palindrome(s):
            dq = deque(ch.lower() for ch in s if ch.isalnum())
            while len(dq) > 1:
                if dq.popleft() != dq.pop():
                    return False
            return True
        """,
        test="assert is_palindrome('A man, a plan, a canal: Panama') and not is_palindrome('abc')\n",
    )
    add(
        slug="heap-topk",
        track="collections",
        title="Top-k with heapq",
        difficulty="medium",
        java_trap="PriorityQueue; heapq.nlargest is idiomatic.",
        prompt="topk(xs, k) returns k largest sorted descending. k may exceed len.",
        fn_name="topk",
        stub="def topk(xs, k):\n    raise NotImplementedError\n",
        solution="""
        import heapq

        def topk(xs, k):
            return heapq.nlargest(k, xs)
        """,
        test="assert topk([1, 5, 2, 9, 3], 3) == [9, 5, 3]\n",
    )
    add(
        slug="heap-merge-k",
        track="collections",
        title="Merge k sorted lists",
        difficulty="medium",
        java_trap="heapq.merge lazily merges sorted inputs.",
        prompt="merge_sorted(list_of_sorted_lists) -> one sorted list.",
        fn_name="merge_sorted",
        stub="def merge_sorted(lists):\n    raise NotImplementedError\n",
        solution="""
        import heapq

        def merge_sorted(lists):
            return list(heapq.merge(*lists))
        """,
        test="assert merge_sorted([[1, 4], [2, 3], [0, 9]]) == [0, 1, 2, 3, 4, 9]\n",
    )
    add(
        slug="bisect-grade",
        track="collections",
        title="Grade bands with bisect",
        difficulty="medium",
        java_trap="binarySearch; bisect keeps sorted insertion points.",
        prompt="""
        grade(score) with breakpoints [60, 70, 80, 90] -> labels
        ['F','D','C','B','A'] using bisect.
        """,
        fn_name="grade",
        stub="def grade(score):\n    raise NotImplementedError\n",
        solution="""
        import bisect

        def grade(score):
            breakpoints = [60, 70, 80, 90]
            labels = ['F', 'D', 'C', 'B', 'A']
            return labels[bisect.bisect(breakpoints, score)]
        """,
        test="assert grade(85) == 'B' and grade(59) == 'F' and grade(90) == 'A'\n",
    )
    add(
        slug="namedtuple-row",
        track="collections",
        title="namedtuple records",
        difficulty="easy",
        java_trap="records; namedtuple is lightweight immutable row type.",
        prompt="make_trade(symbol, qty, price) returns a namedtuple Trade with .notional = qty*price property via method.",
        fn_name="make_trade",
        stub="def make_trade(symbol, qty, price):\n    raise NotImplementedError\n",
        solution="""
        from collections import namedtuple

        class Trade(namedtuple('Trade', 'symbol qty price')):
            @property
            def notional(self):
                return self.qty * self.price

        def make_trade(symbol, qty, price):
            return Trade(symbol, qty, price)
        """,
        test="""
        t = make_trade('AAPL', 10, 2.5)
        assert t.symbol == 'AAPL' and t.notional == 25.0
        """,
    )
    add(
        slug="dict-merge-deep",
        track="collections",
        title="Deep merge dicts",
        difficulty="medium",
        java_trap="Nested config overlays — common backend task.",
        prompt="""
        deep_merge(a, b) recursively merges dicts (b wins on conflicts).
        Non-dict values are replaced. Do not mutate inputs.
        """,
        fn_name="deep_merge",
        stub="def deep_merge(a, b):\n    raise NotImplementedError\n",
        solution="""
        def deep_merge(a, b):
            out = dict(a)
            for k, v in b.items():
                if k in out and isinstance(out[k], dict) and isinstance(v, dict):
                    out[k] = deep_merge(out[k], v)
                else:
                    out[k] = v
            return out
        """,
        test="""
        a = {'x': 1, 'y': {'a': 1, 'b': 2}}
        b = {'y': {'b': 9, 'c': 3}, 'z': 5}
        assert deep_merge(a, b) == {'x': 1, 'y': {'a': 1, 'b': 9, 'c': 3}, 'z': 5}
        assert a['y']['b'] == 2
        """,
    )
    add(
        slug="set-ops-index",
        track="collections",
        title="Set algebra for tags",
        difficulty="easy",
        java_trap="retainAll/removeAll; Python set operators are readable.",
        prompt="tag_report(required, have) -> dict with missing, extra, ok (bool all required present).",
        fn_name="tag_report",
        stub="def tag_report(required, have):\n    raise NotImplementedError\n",
        solution="""
        def tag_report(required, have):
            req, hv = set(required), set(have)
            missing = req - hv
            extra = hv - req
            return {'missing': missing, 'extra': extra, 'ok': not missing}
        """,
        test="""
        r = tag_report(['a', 'b'], ['b', 'c'])
        assert r['missing'] == {'a'} and r['extra'] == {'c'} and r['ok'] is False
        """,
    )
    add(
        slug="sort-stable-multi",
        track="collections",
        title="Stable multi-key sort",
        difficulty="medium",
        java_trap="Python sort is stable — sort by secondary then primary.",
        prompt="""
        sort_people(people): each is dict with name, dept, age.
        Sort by dept asc, then age asc, then name asc. Use stable sorts or a tuple key.
        """,
        fn_name="sort_people",
        stub="def sort_people(people):\n    raise NotImplementedError\n",
        solution="""
        def sort_people(people):
            return sorted(people, key=lambda p: (p['dept'], p['age'], p['name']))
        """,
        test="""
        people = [
            {'name': 'b', 'dept': 'eng', 'age': 30},
            {'name': 'a', 'dept': 'eng', 'age': 30},
            {'name': 'c', 'dept': 'ops', 'age': 20},
        ]
        got = sort_people(people)
        assert [p['name'] for p in got] == ['a', 'b', 'c']
        """,
    )
    add(
        slug="chainmap-defaults",
        track="collections",
        title="ChainMap layered settings",
        difficulty="medium",
        java_trap="Layered config without copying — ChainMap.",
        prompt="""
        resolve(key, overlays) where overlays is a list of dicts from highest to lowest priority.
        Return first found value or raise KeyError. Use ChainMap.
        """,
        fn_name="resolve",
        stub="def resolve(key, overlays):\n    raise NotImplementedError\n",
        solution="""
        from collections import ChainMap

        def resolve(key, overlays):
            return ChainMap(*overlays)[key]
        """,
        test="""
        assert resolve('host', [{'host': 'local'}, {'host': 'prod', 'port': 1}]) == 'local'
        assert resolve('port', [{'host': 'local'}, {'host': 'prod', 'port': 1}]) == 1
        """,
    )
    add(
        slug="counter-most-common",
        track="collections",
        title="Mode via most_common",
        difficulty="easy",
        java_trap="Frequency mode; Counter.most_common(1).",
        prompt="mode(xs) returns the most common element. Tie-break: smallest element.",
        fn_name="mode",
        stub="def mode(xs):\n    raise NotImplementedError\n",
        solution="""
        from collections import Counter

        def mode(xs):
            counts = Counter(xs)
            best = max(counts.values())
            return min(k for k, v in counts.items() if v == best)
        """,
        test="assert mode([1, 2, 2, 3, 3]) == 2\n",
    )
    add(
        slug="deque-maxlen-log",
        track="collections",
        title="Rolling log with maxlen",
        difficulty="easy",
        java_trap="Ring buffer; deque(maxlen=n).",
        prompt="RollingLog(n) with .add(item) and .items() list oldest→newest, capacity n.",
        fn_name="RollingLog",
        stub="""
        class RollingLog:
            def __init__(self, n):
                raise NotImplementedError
        """,
        solution="""
        from collections import deque

        class RollingLog:
            def __init__(self, n):
                self._q = deque(maxlen=n)

            def add(self, item):
                self._q.append(item)

            def items(self):
                return list(self._q)
        """,
        test="""
        log = RollingLog(2)
        log.add(1); log.add(2); log.add(3)
        assert log.items() == [2, 3]
        """,
    )
    add(
        slug="invert-index",
        track="collections",
        title="Inverted index",
        difficulty="medium",
        java_trap="Search indexing micro-exercise — defaultdict(set).",
        prompt="invert(docs: dict[id, list[str]]) -> dict[term, sorted list of ids].",
        fn_name="invert",
        stub="def invert(docs):\n    raise NotImplementedError\n",
        solution="""
        from collections import defaultdict

        def invert(docs):
            idx = defaultdict(set)
            for doc_id, terms in docs.items():
                for t in terms:
                    idx[t].add(doc_id)
            return {t: sorted(ids) for t, ids in idx.items()}
        """,
        test="""
        assert invert({1: ['a', 'b'], 2: ['b']}) == {'a': [1], 'b': [1, 2]}
        """,
    )
    add(
        slug="transpose-rows",
        track="collections",
        title="Transpose rows with zip",
        difficulty="easy",
        java_trap="zip(*matrix) transposition trick.",
        prompt="transpose(matrix) for rectangular list-of-lists.",
        fn_name="transpose",
        stub="def transpose(matrix):\n    raise NotImplementedError\n",
        solution="def transpose(matrix):\n    return [list(row) for row in zip(*matrix)]\n",
        test="assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]\n",
    )


def _add_algorithms(add):
    add(
        slug="two-sum-indices",
        track="algorithms",
        title="Two-sum indices",
        difficulty="easy",
        java_trap="HashMap one-pass; dict is the Python HashMap.",
        prompt="two_sum(nums, target) -> tuple of two indices (i<j) or None.",
        fn_name="two_sum",
        stub="def two_sum(nums, target):\n    raise NotImplementedError\n",
        solution="""
        def two_sum(nums, target):
            seen = {}
            for i, n in enumerate(nums):
                need = target - n
                if need in seen:
                    return seen[need], i
                seen[n] = i
            return None
        """,
        test="assert two_sum([2, 7, 11, 15], 9) == (0, 1)\n",
    )
    add(
        slug="sliding-window-max-sum",
        track="algorithms",
        title="Max sum subarray of size k",
        difficulty="easy",
        java_trap="Classic sliding window — show O(n) not O(nk).",
        prompt="max_sum_k(xs, k) maximum sum of any contiguous subarray of length k. Assume len>=k>=1.",
        fn_name="max_sum_k",
        stub="def max_sum_k(xs, k):\n    raise NotImplementedError\n",
        solution="""
        def max_sum_k(xs, k):
            window = sum(xs[:k])
            best = window
            for i in range(k, len(xs)):
                window += xs[i] - xs[i - k]
                if window > best:
                    best = window
            return best
        """,
        test="assert max_sum_k([2, 1, 5, 1, 3, 2], 3) == 9\n",
    )
    add(
        slug="prefix-range-sum",
        track="algorithms",
        title="Prefix sums range query",
        difficulty="easy",
        java_trap="Prefetch prefix array; inclusive indices.",
        prompt="class RangeSum(xs) with .sum(i, j) inclusive in O(1).",
        fn_name="RangeSum",
        stub="""
        class RangeSum:
            def __init__(self, xs):
                raise NotImplementedError
        """,
        solution="""
        class RangeSum:
            def __init__(self, xs):
                self.pref = [0]
                for x in xs:
                    self.pref.append(self.pref[-1] + x)

            def sum(self, i, j):
                return self.pref[j + 1] - self.pref[i]
        """,
        test="assert RangeSum([1, 2, 3, 4]).sum(1, 3) == 9\n",
    )
    add(
        slug="bfs-shortest",
        track="algorithms",
        title="BFS shortest path length",
        difficulty="medium",
        java_trap="Queue + visited; use collections.deque.",
        prompt="shortest(graph, start, goal) unweighted adjacency dict → fewest edges or -1.",
        fn_name="shortest",
        stub="def shortest(graph, start, goal):\n    raise NotImplementedError\n",
        solution="""
        from collections import deque

        def shortest(graph, start, goal):
            if start == goal:
                return 0
            q = deque([(start, 0)])
            seen = {start}
            while q:
                node, dist = q.popleft()
                for nxt in graph.get(node, []):
                    if nxt in seen:
                        continue
                    if nxt == goal:
                        return dist + 1
                    seen.add(nxt)
                    q.append((nxt, dist + 1))
            return -1
        """,
        test="""
        g = {1: [2, 3], 2: [4], 3: [4], 4: []}
        assert shortest(g, 1, 4) == 2
        assert shortest(g, 4, 1) == -1
        """,
    )
    add(
        slug="topo-sort",
        track="algorithms",
        title="Topological sort Kahn",
        difficulty="medium",
        java_trap="Kahn's algorithm with indegree + deque.",
        prompt="topo(nodes, edges) -> list order or None if cycle. edges list of (u,v) meaning u→v.",
        fn_name="topo",
        stub="def topo(nodes, edges):\n    raise NotImplementedError\n",
        solution="""
        from collections import defaultdict, deque

        def topo(nodes, edges):
            adj = defaultdict(list)
            indeg = {n: 0 for n in nodes}
            for u, v in edges:
                adj[u].append(v)
                indeg[v] += 1
            q = deque([n for n, d in indeg.items() if d == 0])
            order = []
            while q:
                n = q.popleft()
                order.append(n)
                for m in adj[n]:
                    indeg[m] -= 1
                    if indeg[m] == 0:
                        q.append(m)
            return order if len(order) == len(nodes) else None
        """,
        test="""
        assert topo([1, 2, 3], [(1, 2), (2, 3)]) == [1, 2, 3]
        assert topo([1, 2], [(1, 2), (2, 1)]) is None
        """,
    )
    add(
        slug="union-find",
        track="algorithms",
        title="Union-Find / Disjoint Set",
        difficulty="medium",
        java_trap="Path compression + union by rank — say it out loud.",
        prompt="DSU class with find/union/connected. union returns False if already connected.",
        fn_name="DSU",
        stub="""
        class DSU:
            def __init__(self, n):
                raise NotImplementedError
        """,
        solution="""
        class DSU:
            def __init__(self, n):
                self.p = list(range(n))
                self.r = [0] * n

            def find(self, x):
                while self.p[x] != x:
                    self.p[x] = self.p[self.p[x]]
                    x = self.p[x]
                return x

            def union(self, a, b):
                ra, rb = self.find(a), self.find(b)
                if ra == rb:
                    return False
                if self.r[ra] < self.r[rb]:
                    ra, rb = rb, ra
                self.p[rb] = ra
                if self.r[ra] == self.r[rb]:
                    self.r[ra] += 1
                return True

            def connected(self, a, b):
                return self.find(a) == self.find(b)
        """,
        test="""
        d = DSU(5)
        assert d.union(0, 1) is True
        assert d.union(1, 2) is True
        assert d.union(0, 2) is False
        assert d.connected(0, 2) and not d.connected(0, 3)
        """,
    )
    add(
        slug="binary-search-first",
        track="algorithms",
        title="Bisect leftmost boundary",
        difficulty="medium",
        java_trap="Lower bound; bisect_left or hand-rolled.",
        prompt="first_true(lo, hi, pred) find smallest x in [lo, hi) where pred(x) is True, else hi.",
        fn_name="first_true",
        stub="def first_true(lo, hi, pred):\n    raise NotImplementedError\n",
        solution="""
        def first_true(lo, hi, pred):
            while lo < hi:
                mid = (lo + hi) // 2
                if pred(mid):
                    hi = mid
                else:
                    lo = mid + 1
            return lo
        """,
        test="assert first_true(0, 10, lambda x: x >= 7) == 7\n",
    )
    add(
        slug="lru-cache-impl",
        track="algorithms",
        title="LRU cache implementation",
        difficulty="hard",
        java_trap="LinkedHashMap; Python OrderedDict move_to_end or dict + order.",
        prompt="LRUCache(capacity) with get/put. get misses return -1. Evict least recently used.",
        fn_name="LRUCache",
        stub="""
        class LRUCache:
            def __init__(self, capacity):
                raise NotImplementedError
        """,
        solution="""
        from collections import OrderedDict

        class LRUCache:
            def __init__(self, capacity):
                self.cap = capacity
                self.data = OrderedDict()

            def get(self, key):
                if key not in self.data:
                    return -1
                self.data.move_to_end(key)
                return self.data[key]

            def put(self, key, value):
                if key in self.data:
                    self.data.move_to_end(key)
                self.data[key] = value
                if len(self.data) > self.cap:
                    self.data.popitem(last=False)
        """,
        test="""
        c = LRUCache(2)
        c.put(1, 1); c.put(2, 2)
        assert c.get(1) == 1
        c.put(3, 3)
        assert c.get(2) == -1 and c.get(3) == 3
        """,
    )
    add(
        slug="interval-merge",
        track="algorithms",
        title="Merge intervals",
        difficulty="medium",
        java_trap="Sort then sweep — staple interview.",
        prompt="merge_intervals(intervals) list of [start,end] → merged sorted.",
        fn_name="merge_intervals",
        stub="def merge_intervals(intervals):\n    raise NotImplementedError\n",
        solution="""
        def merge_intervals(intervals):
            if not intervals:
                return []
            intervals = sorted(intervals)
            out = [intervals[0][:]]
            for s, e in intervals[1:]:
                if s <= out[-1][1]:
                    out[-1][1] = max(out[-1][1], e)
                else:
                    out.append([s, e])
            return out
        """,
        test="assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]\n",
    )
    add(
        slug="trie-prefix",
        track="algorithms",
        title="Trie insert/search/startswith",
        difficulty="medium",
        java_trap="Nested dicts beat class-heavy Java tries in interviews.",
        prompt="Trie with insert/search/starts_with.",
        fn_name="Trie",
        stub="""
        class Trie:
            def __init__(self):
                raise NotImplementedError
        """,
        solution="""
        class Trie:
            def __init__(self):
                self.root = {}

            def insert(self, word):
                node = self.root
                for ch in word:
                    node = node.setdefault(ch, {})
                node['$'] = True

            def search(self, word):
                node = self.root
                for ch in word:
                    if ch not in node:
                        return False
                    node = node[ch]
                return bool(node.get('$'))

            def starts_with(self, prefix):
                node = self.root
                for ch in prefix:
                    if ch not in node:
                        return False
                    node = node[ch]
                return True
        """,
        test="""
        t = Trie()
        t.insert('app'); t.insert('apple')
        assert t.search('app') and not t.search('ap')
        assert t.starts_with('ap') and not t.starts_with('b')
        """,
    )
    add(
        slug="dijkstra",
        track="algorithms",
        title="Dijkstra with heapq",
        difficulty="hard",
        java_trap="PriorityQueue + dist map; heapq with (dist, node).",
        prompt="dijkstra(graph, start) weighted adj dict node->{nbr:w} → dist dict.",
        fn_name="dijkstra",
        stub="def dijkstra(graph, start):\n    raise NotImplementedError\n",
        solution="""
        import heapq
        from math import inf

        def dijkstra(graph, start):
            dist = {start: 0}
            heap = [(0, start)]
            while heap:
                d, u = heapq.heappop(heap)
                if d != dist.get(u, inf):
                    continue
                for v, w in graph.get(u, {}).items():
                    nd = d + w
                    if nd < dist.get(v, inf):
                        dist[v] = nd
                        heapq.heappush(heap, (nd, v))
            return dist
        """,
        test="""
        g = {'A': {'B': 1, 'C': 4}, 'B': {'C': 2}, 'C': {}}
        assert dijkstra(g, 'A') == {'A': 0, 'B': 1, 'C': 3}
        """,
    )
    add(
        slug="serialize-tree",
        track="algorithms",
        title="Serialize / deserialize binary tree",
        difficulty="hard",
        java_trap="LeetCode-style; use None markers and BFS or preorder.",
        prompt="""
        Node(val, left=None, right=None).
        serialize(root)->str and deserialize(s)->root. Round-trip must work.
        Use '#' for null and commas.
        """,
        fn_name="serialize",
        stub="""
        class Node:
            def __init__(self, val, left=None, right=None):
                self.val = val
                self.left = left
                self.right = right

        def serialize(root):
            raise NotImplementedError

        def deserialize(data):
            raise NotImplementedError
        """,
        solution="""
        class Node:
            def __init__(self, val, left=None, right=None):
                self.val = val
                self.left = left
                self.right = right

        def serialize(root):
            out = []
            def dfs(n):
                if n is None:
                    out.append('#')
                    return
                out.append(str(n.val))
                dfs(n.left)
                dfs(n.right)
            dfs(root)
            return ','.join(out)

        def deserialize(data):
            vals = iter(data.split(','))
            def dfs():
                v = next(vals)
                if v == '#':
                    return None
                node = Node(int(v))
                node.left = dfs()
                node.right = dfs()
                return node
            return dfs()
        """,
        test="""
        root = Node(1, Node(2), Node(3, Node(4), None))
        assert deserialize(serialize(root)).left.val == 2
        assert deserialize(serialize(root)).right.left.val == 4
        """,
    )
    add(
        slug="kadane",
        track="algorithms",
        title="Kadane max subarray",
        difficulty="easy",
        java_trap="Classic DP; keep it tight.",
        prompt="max_subarray(nums) non-empty → maximum contiguous sum.",
        fn_name="max_subarray",
        stub="def max_subarray(nums):\n    raise NotImplementedError\n",
        solution="""
        def max_subarray(nums):
            best = cur = nums[0]
            for n in nums[1:]:
                cur = max(n, cur + n)
                best = max(best, cur)
            return best
        """,
        test="assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6\n",
    )
    add(
        slug="bit-single-number",
        track="algorithms",
        title="XOR single number",
        difficulty="easy",
        java_trap="Bit tricks transfer 1:1 — still ask XOR identity.",
        prompt="single_number(nums) every element appears twice except one.",
        fn_name="single_number",
        stub="def single_number(nums):\n    raise NotImplementedError\n",
        solution="""
        from functools import reduce
        import operator

        def single_number(nums):
            return reduce(operator.xor, nums, 0)
        """,
        test="assert single_number([4, 1, 2, 1, 2]) == 4\n",
    )
    add(
        slug="dp-coin-change",
        track="algorithms",
        title="Coin change fewest coins",
        difficulty="medium",
        java_trap="Bottom-up DP array; use math.inf.",
        prompt="coin_change(coins, amount) fewest coins or -1.",
        fn_name="coin_change",
        stub="def coin_change(coins, amount):\n    raise NotImplementedError\n",
        solution="""
        def coin_change(coins, amount):
            INF = amount + 1
            dp = [0] + [INF] * amount
            for x in range(1, amount + 1):
                for c in coins:
                    if c <= x:
                        dp[x] = min(dp[x], dp[x - c] + 1)
            return -1 if dp[amount] == INF else dp[amount]
        """,
        test="assert coin_change([1, 2, 5], 11) == 3 and coin_change([2], 3) == -1\n",
    )


def _add_concurrency(add):
    add(
        slug="thread-safe-counter",
        track="concurrency",
        title="Thread-safe counter",
        difficulty="medium",
        java_trap="synchronized / AtomicInteger; threading.Lock.",
        prompt="SafeCounter with .inc() and .value using a Lock.",
        fn_name="SafeCounter",
        stub="""
        class SafeCounter:
            def __init__(self):
                raise NotImplementedError
        """,
        solution="""
        import threading

        class SafeCounter:
            def __init__(self):
                self._n = 0
                self._lock = threading.Lock()

            def inc(self):
                with self._lock:
                    self._n += 1

            @property
            def value(self):
                with self._lock:
                    return self._n
        """,
        test="""
        import threading
        c = SafeCounter()
        threads = [threading.Thread(target=lambda: [c.inc() for _ in range(1000)]) for _ in range(5)]
        for t in threads: t.start()
        for t in threads: t.join()
        assert c.value == 5000
        """,
    )
    add(
        slug="bounded-queue-prodcon",
        track="concurrency",
        title="Producer-consumer with Queue",
        difficulty="medium",
        java_trap="BlockingQueue; queue.Queue is the stdlib answer.",
        prompt="""
        run_pipeline(items, workers, handler) fans out items via Queue,
        workers call handler(item), return list of results in completion-agnostic
        sorted order by item for determinism. Use queue.Queue and threads.
        """,
        fn_name="run_pipeline",
        stub="def run_pipeline(items, workers, handler):\n    raise NotImplementedError\n",
        solution="""
        import queue
        import threading

        def run_pipeline(items, workers, handler):
            q = queue.Queue()
            for item in items:
                q.put(item)
            results = []
            lock = threading.Lock()

            def worker():
                while True:
                    try:
                        item = q.get_nowait()
                    except queue.Empty:
                        return
                    try:
                        res = handler(item)
                        with lock:
                            results.append(res)
                    finally:
                        q.task_done()

            threads = [threading.Thread(target=worker) for _ in range(workers)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()
            return sorted(results)
        """,
        test="""
        assert run_pipeline([3, 1, 2], 2, lambda x: x * 10) == [10, 20, 30]
        """,
    )
    add(
        slug="concurrent-futures-map",
        track="concurrency",
        title="ThreadPoolExecutor map",
        difficulty="easy",
        java_trap="ExecutorService; concurrent.futures is the modern API.",
        prompt="parallel_square(xs) using ThreadPoolExecutor.map → list of squares.",
        fn_name="parallel_square",
        stub="def parallel_square(xs):\n    raise NotImplementedError\n",
        solution="""
        from concurrent.futures import ThreadPoolExecutor

        def parallel_square(xs):
            with ThreadPoolExecutor(max_workers=4) as ex:
                return list(ex.map(lambda x: x * x, xs))
        """,
        test="assert parallel_square([1, 2, 3, 4]) == [1, 4, 9, 16]\n",
    )
    add(
        slug="asyncio-gather",
        track="concurrency",
        title="asyncio.gather fan-out",
        difficulty="medium",
        java_trap="CompletableFuture.allOf; asyncio.gather.",
        prompt="""
        async def parallel_fetch(ids, fetch_coro) -> list results in same order.
        fetch_coro(id) is an async callable. Use asyncio.gather.
        """,
        fn_name="parallel_fetch",
        stub="async def parallel_fetch(ids, fetch_coro):\n    raise NotImplementedError\n",
        solution="""
        import asyncio

        async def parallel_fetch(ids, fetch_coro):
            return list(await asyncio.gather(*(fetch_coro(i) for i in ids)))
        """,
        test="""
        import asyncio
        async def fetch(i):
            await asyncio.sleep(0)
            return i * 2
        assert asyncio.run(parallel_fetch([1, 2, 3], fetch)) == [2, 4, 6]
        """,
    )
    add(
        slug="asyncio-timeout",
        track="concurrency",
        title="asyncio timeout wrapper",
        difficulty="medium",
        java_trap="orTimeout; asyncio.wait_for / timeout context.",
        prompt="async with_timeout(coro, seconds) returns result or raises TimeoutError.",
        fn_name="with_timeout",
        stub="async def with_timeout(coro, seconds):\n    raise NotImplementedError\n",
        solution="""
        import asyncio

        async def with_timeout(coro, seconds):
            return await asyncio.wait_for(coro, timeout=seconds)
        """,
        test="""
        import asyncio
        async def slow():
            await asyncio.sleep(1)
            return 1
        try:
            asyncio.run(with_timeout(slow(), 0.01))
            assert False
        except asyncio.TimeoutError:
            pass
        """,
    )
    add(
        slug="asyncio-semaphore",
        track="concurrency",
        title="Semaphore rate limit",
        difficulty="medium",
        java_trap="Limit concurrency for outbound API calls.",
        prompt="""
        async map_limited(xs, coro_fn, limit) runs at most limit tasks at once,
        preserves order of results.
        """,
        fn_name="map_limited",
        stub="async def map_limited(xs, coro_fn, limit):\n    raise NotImplementedError\n",
        solution="""
        import asyncio

        async def map_limited(xs, coro_fn, limit):
            sem = asyncio.Semaphore(limit)
            async def run(x):
                async with sem:
                    return await coro_fn(x)
            return list(await asyncio.gather(*(run(x) for x in xs)))
        """,
        test="""
        import asyncio
        active = 0
        max_active = 0
        async def work(x):
            nonlocal active, max_active
            active += 1
            max_active = max(max_active, active)
            await asyncio.sleep(0.01)
            active -= 1
            return x
        assert asyncio.run(map_limited([1, 2, 3, 4], work, 2)) == [1, 2, 3, 4]
        assert max_active <= 2
        """,
    )
    add(
        slug="asyncio-queue-workers",
        track="concurrency",
        title="asyncio.Queue workers",
        difficulty="hard",
        java_trap="Async worker pool draining a queue until sentinel/join.",
        prompt="""
        async process(items, worker_count, handler) — handler is async,
        return list of handler results sorted. Use asyncio.Queue.
        """,
        fn_name="process",
        stub="async def process(items, worker_count, handler):\n    raise NotImplementedError\n",
        solution="""
        import asyncio

        async def process(items, worker_count, handler):
            q = asyncio.Queue()
            for item in items:
                await q.put(item)
            results = []

            async def worker():
                while True:
                    try:
                        item = q.get_nowait()
                    except asyncio.QueueEmpty:
                        return
                    try:
                        results.append(await handler(item))
                    finally:
                        q.task_done()

            await asyncio.gather(*(worker() for _ in range(worker_count)))
            return sorted(results)
        """,
        test="""
        import asyncio
        async def h(x):
            return x + 1
        assert asyncio.run(process([3, 1, 2], 2, h)) == [2, 3, 4]
        """,
    )
    add(
        slug="mp-cpu-bound",
        track="concurrency",
        title="Process pool for CPU work",
        difficulty="medium",
        java_trap="GIL: threads won't help CPU-bound pure Python — use processes.",
        prompt="cpu_map(xs) squares via ProcessPoolExecutor. Explain GIL in comment.",
        fn_name="cpu_map",
        stub="def cpu_map(xs):\n    raise NotImplementedError\n",
        solution="""
        from concurrent.futures import ProcessPoolExecutor

        def _sq(x):
            return x * x

        def cpu_map(xs):
            # GIL: CPU-bound pure-Python won't scale on threads; processes bypass the GIL.
            xs = list(xs)
            if not xs:
                return []
            with ProcessPoolExecutor(max_workers=2) as ex:
                return list(ex.map(_sq, xs))
        """,
        test="assert cpu_map([1, 2, 3]) == [1, 4, 9]\n",
    )
    add(
        slug="event-wait",
        track="concurrency",
        title="threading.Event handoff",
        difficulty="easy",
        java_trap="CountDownLatch-ish; Event.set/wait.",
        prompt="""
        handoff(prepare, consume): start a thread that waits on Event until
        prepare() returns a value, sets it into a box, then Event.set();
        main thread... actually: prepare runs in worker after wait? Simpler:
        run_after_signal(fn): returns (start_fn, thread_getter) —
        Too messy. Instead:
        wait_for_flag(work) starts a daemon thread that blocks on Event until
        you call the returned release() function; work() then runs; return result via shared box.
        API: starter = Gate(); thread runs starter.wait_then(work); later starter.go(); join get result.
        """,
        fn_name="Gate",
        stub="""
        class Gate:
            def __init__(self):
                raise NotImplementedError
        """,
        solution="""
        import threading

        class Gate:
            def __init__(self):
                self._event = threading.Event()
                self.result = None
                self._error = None

            def wait_then(self, work):
                self._event.wait()
                try:
                    self.result = work()
                except Exception as e:
                    self._error = e

            def go(self):
                self._event.set()

            def get(self):
                if self._error:
                    raise self._error
                return self.result
        """,
        test="""
        import threading
        g = Gate()
        t = threading.Thread(target=g.wait_then, args=(lambda: 42,))
        t.start()
        g.go()
        t.join()
        assert g.get() == 42
        """,
    )
    add(
        slug="asyncio-taskgroup",
        track="concurrency",
        title="TaskGroup structured concurrency",
        difficulty="medium",
        java_trap="Structured concurrency — TaskGroup cancels siblings on failure (3.11+).",
        prompt="""
        async gather_tg(coros) runs coroutines in asyncio.TaskGroup and returns
        list of results in input order. If TaskGroup unavailable, fall back to gather.
        """,
        fn_name="gather_tg",
        stub="async def gather_tg(coros):\n    raise NotImplementedError\n",
        solution="""
        import asyncio

        async def gather_tg(coros):
            coros = list(coros)
            if hasattr(asyncio, 'TaskGroup'):
                results = [None] * len(coros)
                async with asyncio.TaskGroup() as tg:
                    async def run(i, c):
                        results[i] = await c
                    for i, c in enumerate(coros):
                        tg.create_task(run(i, c))
                return results
            return list(await asyncio.gather(*coros))
        """,
        test="""
        import asyncio
        async def f(x):
            return x
        assert asyncio.run(gather_tg([f(1), f(2)])) == [1, 2]
        """,
    )
    add(
        slug="rlock-reentrant",
        track="concurrency",
        title="RLock reentrancy",
        difficulty="easy",
        java_trap="ReentrantLock; threading.RLock allows same-thread reentry.",
        prompt="""
        class Bank: withdraw uses helper that also needs the lock.
        Implement transfer-safe balance with RLock; method .withdraw(n) and internal
        ._apply(n) both take the lock.
        """,
        fn_name="Bank",
        stub="""
        class Bank:
            def __init__(self, balance):
                raise NotImplementedError
        """,
        solution="""
        import threading

        class Bank:
            def __init__(self, balance):
                self.balance = balance
                self._lock = threading.RLock()

            def _apply(self, n):
                with self._lock:
                    self.balance += n

            def withdraw(self, n):
                with self._lock:
                    if n > self.balance:
                        raise ValueError('insufficient')
                    self._apply(-n)
        """,
        test="""
        b = Bank(100)
        b.withdraw(40)
        assert b.balance == 60
        """,
    )
    add(
        slug="gil-explanation-fn",
        track="concurrency",
        title="Choose pool: IO vs CPU",
        difficulty="easy",
        java_trap="Interview oral → code: return 'thread'|'process' for workload type.",
        prompt="choose_pool(kind) where kind is 'io' or 'cpu' → 'thread' or 'process'.",
        fn_name="choose_pool",
        stub="def choose_pool(kind):\n    raise NotImplementedError\n",
        solution="""
        def choose_pool(kind):
            if kind == 'io':
                return 'thread'
            if kind == 'cpu':
                return 'process'
            raise ValueError(kind)
        """,
        test="assert choose_pool('io') == 'thread' and choose_pool('cpu') == 'process'\n",
    )


def _add_backend(add):
    add(
        slug="retry-backoff",
        track="backend",
        title="Exponential backoff schedule",
        difficulty="easy",
        java_trap="Resilience4j; generate sleep schedule.",
        prompt="backoff_schedule(retries, base=0.1, factor=2) -> list of sleeps length retries.",
        fn_name="backoff_schedule",
        stub="def backoff_schedule(retries, base=0.1, factor=2):\n    raise NotImplementedError\n",
        solution="""
        def backoff_schedule(retries, base=0.1, factor=2):
            return [base * (factor ** i) for i in range(retries)]
        """,
        test="assert backoff_schedule(4, base=1, factor=2) == [1, 2, 4, 8]\n",
    )
    add(
        slug="token-bucket",
        track="backend",
        title="Token bucket rate limiter",
        difficulty="hard",
        java_trap="Rate limiting algorithm every backend interview loves.",
        prompt="""
        TokenBucket(rate, capacity) with allow(tokens=1) -> bool.
        Use time.monotonic. Refill continuously based on elapsed time.
        """,
        fn_name="TokenBucket",
        stub="""
        class TokenBucket:
            def __init__(self, rate, capacity):
                raise NotImplementedError
        """,
        solution="""
        import time

        class TokenBucket:
            def __init__(self, rate, capacity):
                self.rate = rate
                self.capacity = capacity
                self.tokens = capacity
                self.updated = time.monotonic()

            def allow(self, tokens=1):
                now = time.monotonic()
                elapsed = now - self.updated
                self.updated = now
                self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
                if self.tokens >= tokens:
                    self.tokens -= tokens
                    return True
                return False
        """,
        test="""
        b = TokenBucket(rate=1000, capacity=2)
        assert b.allow() and b.allow() and not b.allow()
        """,
    )
    add(
        slug="circuit-breaker",
        track="backend",
        title="Circuit breaker",
        difficulty="hard",
        java_trap="Closed/Open/Half-Open states — implement a minimal version.",
        prompt="""
        CircuitBreaker(fail_max, reset_timeout) wraps calls:
          call(fn, *args, **kwargs)
        After fail_max consecutive failures, open and reject with CircuitOpenError
        until reset_timeout seconds, then allow one trial (half-open).
        """,
        fn_name="CircuitBreaker",
        stub="""
        class CircuitOpenError(Exception):
            pass

        class CircuitBreaker:
            def __init__(self, fail_max, reset_timeout):
                raise NotImplementedError
        """,
        solution="""
        import time

        class CircuitOpenError(Exception):
            pass

        class CircuitBreaker:
            def __init__(self, fail_max, reset_timeout):
                self.fail_max = fail_max
                self.reset_timeout = reset_timeout
                self.failures = 0
                self.opened_at = None

            def call(self, fn, *args, **kwargs):
                if self.opened_at is not None:
                    if time.monotonic() - self.opened_at < self.reset_timeout:
                        raise CircuitOpenError('open')
                    # half-open trial
                try:
                    result = fn(*args, **kwargs)
                except Exception:
                    self.failures += 1
                    if self.failures >= self.fail_max:
                        self.opened_at = time.monotonic()
                    raise
                self.failures = 0
                self.opened_at = None
                return result
        """,
        test="""
        cb = CircuitBreaker(2, 10)
        def boom():
            raise RuntimeError('x')
        for _ in range(2):
            try:
                cb.call(boom)
            except RuntimeError:
                pass
        try:
            cb.call(lambda: 1)
            assert False
        except CircuitOpenError:
            pass
        """,
    )
    add(
        slug="paginate-iterator",
        track="backend",
        title="Cursor pagination iterator",
        difficulty="medium",
        java_trap="Lazy page fetching — generator over API pages.",
        prompt="""
        iterate_pages(fetch_page) where fetch_page(cursor) -> (items:list, next_cursor|None)
        First cursor is None. Yield items one by one.
        """,
        fn_name="iterate_pages",
        stub="def iterate_pages(fetch_page):\n    raise NotImplementedError\n",
        solution="""
        def iterate_pages(fetch_page):
            cursor = None
            while True:
                items, cursor = fetch_page(cursor)
                yield from items
                if cursor is None:
                    return
        """,
        test="""
        pages = {None: ([1, 2], 'a'), 'a': ([3], None)}
        def fetch(c):
            return pages[c]
        assert list(iterate_pages(fetch)) == [1, 2, 3]
        """,
    )
    add(
        slug="middleware-chain",
        track="backend",
        title="Onion middleware chain",
        difficulty="medium",
        java_trap="Servlet filters / Express middleware — compose onion.",
        prompt="""
        apply_middleware(handler, middlewares):
        each middleware is (request, call_next) -> response.
        First middleware is outermost. Return final response function(request).
        """,
        fn_name="apply_middleware",
        stub="def apply_middleware(handler, middlewares):\n    raise NotImplementedError\n",
        solution="""
        def apply_middleware(handler, middlewares):
            call = handler
            for mw in reversed(middlewares):
                next_call = call
                def call(request, mw=mw, next_call=next_call):
                    return mw(request, next_call)
            return call
        """,
        test="""
        def handler(req):
            return req + ['H']
        def mw_a(req, nxt):
            return nxt(req + ['A'])
        def mw_b(req, nxt):
            return nxt(req + ['B'])
        f = apply_middleware(handler, [mw_a, mw_b])
        assert f([]) == ['A', 'B', 'H']
        """,
    )
    add(
        slug="idempotency-cache",
        track="backend",
        title="Idempotency key store",
        difficulty="medium",
        java_trap="Payment APIs — store response by Idempotency-Key.",
        prompt="""
        IdempotencyStore: begin(key) -> 'new'|'inflight'|'done'
        complete(key, result); get(key)->result; fail(key) clears inflight.
        """,
        fn_name="IdempotencyStore",
        stub="""
        class IdempotencyStore:
            def __init__(self):
                raise NotImplementedError
        """,
        solution="""
        class IdempotencyStore:
            def __init__(self):
                self._state = {}

            def begin(self, key):
                st = self._state.get(key)
                if st is None:
                    self._state[key] = ('inflight', None)
                    return 'new'
                status, _ = st
                return status

            def complete(self, key, result):
                self._state[key] = ('done', result)

            def get(self, key):
                status, result = self._state[key]
                if status != 'done':
                    raise KeyError(key)
                return result

            def fail(self, key):
                st = self._state.get(key)
                if st and st[0] == 'inflight':
                    del self._state[key]
        """,
        test="""
        s = IdempotencyStore()
        assert s.begin('k') == 'new'
        assert s.begin('k') == 'inflight'
        s.complete('k', {'ok': True})
        assert s.begin('k') == 'done'
        assert s.get('k') == {'ok': True}
        """,
    )
    add(
        slug="env-config",
        track="backend",
        title="Env config with coercion",
        difficulty="easy",
        java_trap="@Value / Typesafe config — parse env with defaults.",
        prompt="""
        get_env(name, default=None, type_=str) reads os.environ.
        type_ in {str,int,float,bool}. bool accepts true/false/1/0 case-insensitive.
        Missing → default; if default is None and missing → KeyError.
        """,
        fn_name="get_env",
        stub="def get_env(name, default=None, type_=str):\n    raise NotImplementedError\n",
        solution="""
        import os

        def get_env(name, default=None, type_=str):
            if name not in os.environ:
                if default is None:
                    raise KeyError(name)
                return default
            raw = os.environ[name]
            if type_ is bool:
                return raw.lower() in {'1', 'true', 'yes', 'on'}
            return type_(raw)
        """,
        test="""
        import os
        os.environ['T_INT'] = '7'
        os.environ['T_BOOL'] = 'True'
        assert get_env('T_INT', type_=int) == 7
        assert get_env('T_BOOL', type_=bool) is True
        assert get_env('MISSING', default=5, type_=int) == 5
        """,
    )
    add(
        slug="structured-log",
        track="backend",
        title="Structured log line",
        difficulty="easy",
        java_trap="JSON logs for backends — stable key order optional.",
        prompt="log_json(level, msg, **fields) returns a dict suitable for json.dumps with keys level,msg + fields.",
        fn_name="log_json",
        stub="def log_json(level, msg, **fields):\n    raise NotImplementedError\n",
        solution="""
        def log_json(level, msg, **fields):
            return {'level': level, 'msg': msg, **fields}
        """,
        test="assert log_json('info', 'hi', user=1) == {'level': 'info', 'msg': 'hi', 'user': 1}\n",
    )
    add(
        slug="streaming-jsonl",
        track="backend",
        title="JSONL stream reader",
        difficulty="medium",
        java_trap="Line-delimited JSON — memory-safe streaming parse.",
        prompt="read_jsonl(text) yields dicts per non-empty line.",
        fn_name="read_jsonl",
        stub="def read_jsonl(text):\n    raise NotImplementedError\n",
        solution="""
        import json

        def read_jsonl(text):
            for line in text.splitlines():
                line = line.strip()
                if line:
                    yield json.loads(line)
        """,
        test="""
        text = '{"a":1}\\n\\n{"b":2}\\n'
        assert list(read_jsonl(text)) == [{'a': 1}, {'b': 2}]
        """,
    )
    add(
        slug="dependency-inject",
        track="backend",
        title="Tiny DI container",
        difficulty="medium",
        java_trap="Spring-lite: register factory by name, resolve once (singleton).",
        prompt="Container with register(name, factory) and resolve(name) caching instance.",
        fn_name="Container",
        stub="""
        class Container:
            def __init__(self):
                raise NotImplementedError
        """,
        solution="""
        class Container:
            def __init__(self):
                self._factories = {}
                self._instances = {}

            def register(self, name, factory):
                self._factories[name] = factory

            def resolve(self, name):
                if name not in self._instances:
                    self._instances[name] = self._factories[name]()
                return self._instances[name]
        """,
        test="""
        c = Container()
        c.register('x', lambda: {'v': 1})
        assert c.resolve('x') is c.resolve('x')
        """,
    )
    add(
        slug="etag-cache",
        track="backend",
        title="ETag conditional GET helper",
        difficulty="easy",
        java_trap="HTTP caching semantics — 304 vs body.",
        prompt="""
        respond(body, request_etag=None) -> (status, etag, body_or_none)
        etag is sha256 hex of body utf-8. If request_etag matches → 304 and body None.
        Else 200 with body.
        """,
        fn_name="respond",
        stub="def respond(body, request_etag=None):\n    raise NotImplementedError\n",
        solution="""
        import hashlib

        def respond(body, request_etag=None):
            etag = hashlib.sha256(body.encode('utf-8')).hexdigest()
            if request_etag is not None and request_etag == etag:
                return 304, etag, None
            return 200, etag, body
        """,
        test="""
        status, etag, body = respond('hello')
        assert status == 200 and body == 'hello'
        assert respond('hello', etag)[0] == 304
        """,
    )
    add(
        slug="validate-payload",
        track="backend",
        title="Hand-rolled schema validation",
        difficulty="medium",
        java_trap="Bean Validation / Pydantic mental model without the library.",
        prompt="""
        validate(payload, schema) where schema maps field -> type (or (type, required bool)).
        Default required True. Return cleaned dict or raise ValueError with message.
        """,
        fn_name="validate",
        stub="def validate(payload, schema):\n    raise NotImplementedError\n",
        solution="""
        def validate(payload, schema):
            out = {}
            for field, spec in schema.items():
                if isinstance(spec, tuple):
                    typ, required = spec
                else:
                    typ, required = spec, True
                if field not in payload:
                    if required:
                        raise ValueError(f'missing {field}')
                    continue
                val = payload[field]
                if not isinstance(val, typ):
                    raise ValueError(f'bad type {field}')
                out[field] = val
            return out
        """,
        test="""
        sch = {'id': int, 'name': (str, True), 'nick': (str, False)}
        assert validate({'id': 1, 'name': 'a'}, sch) == {'id': 1, 'name': 'a'}
        try:
            validate({'id': 'x', 'name': 'a'}, sch)
            assert False
        except ValueError:
            pass
        """,
    )
    add(
        slug="url-join-query",
        track="backend",
        title="URL build with query",
        difficulty="easy",
        java_trap="UriBuilder; urllib.parse.urlencode.",
        prompt="build_url(base, path, query:dict) joins and encodes query. No trailing ? if empty.",
        fn_name="build_url",
        stub="def build_url(base, path, query=None):\n    raise NotImplementedError\n",
        solution="""
        from urllib.parse import urlencode

        def build_url(base, path, query=None):
            base = base.rstrip('/')
            path = '/' + path.lstrip('/')
            url = base + path
            if query:
                url += '?' + urlencode(query, doseq=True)
            return url
        """,
        test="""
        assert build_url('http://x', 'v1/items', {'q': 'a b'}) == 'http://x/v1/items?q=a+b'
        assert build_url('http://x/', '/y', None) == 'http://x/y'
        """,
    )
    add(
        slug="chunked-upload",
        track="backend",
        title="Chunked byte upload iterator",
        difficulty="easy",
        java_trap="Stream file in chunks for uploads.",
        prompt="read_chunks(data: bytes, size) yields chunks of at most size.",
        fn_name="read_chunks",
        stub="def read_chunks(data, size):\n    raise NotImplementedError\n",
        solution="""
        def read_chunks(data, size):
            for i in range(0, len(data), size):
                yield data[i:i + size]
        """,
        test="assert list(read_chunks(b'abcdef', 2)) == [b'ab', b'cd', b'ef']\n",
    )
    add(
        slug="hmac-sign",
        track="backend",
        title="HMAC request signature",
        difficulty="medium",
        java_trap="API signing; hmac.compare_digest for safety.",
        prompt="""
        sign(secret, message) -> hex digest sha256.
        verify(secret, message, signature) -> bool using compare_digest.
        """,
        fn_name="sign",
        stub="""
        def sign(secret, message):
            raise NotImplementedError

        def verify(secret, message, signature):
            raise NotImplementedError
        """,
        solution="""
        import hmac
        import hashlib

        def sign(secret, message):
            return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()

        def verify(secret, message, signature):
            expected = sign(secret, message)
            return hmac.compare_digest(expected, signature)
        """,
        test="""
        sig = sign('s', 'body')
        assert verify('s', 'body', sig) and not verify('s', 'body', 'dead')
        """,
    )


def _add_ai(add):
    add(
        slug="batch-prompts",
        track="ai-python",
        title="Batch prompts for embedding API",
        difficulty="easy",
        java_trap="Same as batched — AI APIs need batching for throughput.",
        prompt="batch_texts(texts, n) yield lists size <= n.",
        fn_name="batch_texts",
        stub="def batch_texts(texts, n):\n    raise NotImplementedError\n",
        solution="""
        def batch_texts(texts, n):
            batch = []
            for t in texts:
                batch.append(t)
                if len(batch) == n:
                    yield batch
                    batch = []
            if batch:
                yield batch
        """,
        test="assert list(batch_texts(['a', 'b', 'c'], 2)) == [['a', 'b'], ['c']]\n",
    )
    add(
        slug="topk-heap-scores",
        track="ai-python",
        title="Top-k scored documents",
        difficulty="easy",
        java_trap="Retrieval ranking — heapq.nlargest with key.",
        prompt="topk_docs(docs, k) docs are (id, score) → k ids by score desc.",
        fn_name="topk_docs",
        stub="def topk_docs(docs, k):\n    raise NotImplementedError\n",
        solution="""
        import heapq

        def topk_docs(docs, k):
            return [doc_id for doc_id, _ in heapq.nlargest(k, docs, key=lambda x: x[1])]
        """,
        test="assert topk_docs([('a', 1), ('b', 5), ('c', 3)], 2) == ['b', 'c']\n",
    )
    add(
        slug="cosine-similarity",
        track="ai-python",
        title="Cosine similarity pure Python",
        difficulty="medium",
        java_trap="Know the formula without numpy; mention vectorization later.",
        prompt="cosine(a, b) for equal-length vectors. Empty → 0.0. Guard zero norms.",
        fn_name="cosine",
        stub="def cosine(a, b):\n    raise NotImplementedError\n",
        solution="""
        import math

        def cosine(a, b):
            if not a or not b:
                return 0.0
            dot = sum(x * y for x, y in zip(a, b))
            na = math.sqrt(sum(x * x for x in a))
            nb = math.sqrt(sum(y * y for y in b))
            if na == 0 or nb == 0:
                return 0.0
            return dot / (na * nb)
        """,
        test="""
        assert abs(cosine([1, 0], [1, 0]) - 1.0) < 1e-9
        assert abs(cosine([1, 0], [0, 1])) < 1e-9
        """,
    )
    add(
        slug="softmax",
        track="ai-python",
        title="Numerically stable softmax",
        difficulty="medium",
        java_trap="Subtract max before exp — classic ML numerical hygiene.",
        prompt="softmax(xs) -> list of floats summing ~1.",
        fn_name="softmax",
        stub="def softmax(xs):\n    raise NotImplementedError\n",
        solution="""
        import math

        def softmax(xs):
            m = max(xs)
            exps = [math.exp(x - m) for x in xs]
            s = sum(exps)
            return [e / s for e in exps]
        """,
        test="""
        r = softmax([1.0, 2.0, 3.0])
        assert abs(sum(r) - 1.0) < 1e-9 and r[2] == max(r)
        """,
    )
    add(
        slug="chunk-documents",
        track="ai-python",
        title="Overlap document chunking",
        difficulty="medium",
        java_trap="RAG chunking with overlap — interview staple for AI eng.",
        prompt="""
        chunk_text(text, size, overlap) splits on character boundaries.
        Windows advance by size-overlap. Reject overlap >= size.
        """,
        fn_name="chunk_text",
        stub="def chunk_text(text, size, overlap):\n    raise NotImplementedError\n",
        solution="""
        def chunk_text(text, size, overlap):
            if overlap >= size:
                raise ValueError('overlap must be < size')
            if not text:
                return []
            chunks = []
            step = size - overlap
            for i in range(0, len(text), step):
                piece = text[i:i + size]
                if piece:
                    chunks.append(piece)
                if i + size >= len(text):
                    break
            return chunks
        """,
        test="""
        assert chunk_text('abcdefghij', 4, 1) == ['abcd', 'defg', 'ghij']
        """,
    )
    add(
        slug="tokenize-whitespace",
        track="ai-python",
        title="Simple BPE-ish vocab encode",
        difficulty="medium",
        java_trap="Token ids — build vocab from corpus, encode unknown as <unk>.",
        prompt="""
        build_vocab(texts, min_freq=1) -> dict token->id (sorted tokens, id from 1; 0 reserved unk).
        encode(text, vocab) -> list ids whitespace tokens.
        """,
        fn_name="build_vocab",
        stub="""
        def build_vocab(texts, min_freq=1):
            raise NotImplementedError

        def encode(text, vocab):
            raise NotImplementedError
        """,
        solution="""
        from collections import Counter

        def build_vocab(texts, min_freq=1):
            counts = Counter()
            for t in texts:
                counts.update(t.split())
            tokens = sorted(tok for tok, c in counts.items() if c >= min_freq)
            return {tok: i for i, tok in enumerate(tokens, start=1)}

        def encode(text, vocab):
            return [vocab.get(tok, 0) for tok in text.split()]
        """,
        test="""
        vocab = build_vocab(['hi there', 'hi bob'])
        assert encode('hi zzz', vocab)[0] == vocab['hi']
        assert encode('hi zzz', vocab)[1] == 0
        """,
    )
    add(
        slug="stream-tokens",
        track="ai-python",
        title="SSE token stream assembler",
        difficulty="medium",
        java_trap="LLM streaming — assemble deltas into final string.",
        prompt="assemble(deltas) where each delta is a string chunk → final text.",
        fn_name="assemble",
        stub="def assemble(deltas):\n    raise NotImplementedError\n",
        solution="def assemble(deltas):\n    return ''.join(deltas)\n",
        test="assert assemble(['Hel', 'lo', '', '!']) == 'Hello!'\n",
    )
    add(
        slug="prompt-template",
        track="ai-python",
        title="Safe prompt template",
        difficulty="easy",
        java_trap="str.format with escaped braces for JSON examples.",
        prompt="""
        render(template, **vars) uses str.format_map.
        Provide format_map that leaves missing keys as '{key}'.
        """,
        fn_name="render",
        stub="def render(template, **vars):\n    raise NotImplementedError\n",
        solution="""
        class _Safe(dict):
            def __missing__(self, key):
                return '{' + key + '}'

        def render(template, **vars):
            return template.format_map(_Safe(**vars))
        """,
        test="assert render('Hi {name}, {x}', name='Ada') == 'Hi Ada, {x}'\n",
    )
    add(
        slug="eval-harness",
        track="ai-python",
        title="Tiny eval harness",
        difficulty="medium",
        java_trap="AI eng interviews: accuracy over cases with predicate.",
        prompt="""
        evaluate(cases, predict) cases: list of (input, expected).
        predict(input)->output. Return dict accuracy, total, correct.
        """,
        fn_name="evaluate",
        stub="def evaluate(cases, predict):\n    raise NotImplementedError\n",
        solution="""
        def evaluate(cases, predict):
            correct = sum(1 for x, y in cases if predict(x) == y)
            total = len(cases)
            return {'correct': correct, 'total': total, 'accuracy': correct / total if total else 0.0}
        """,
        test="""
        cases = [(1, 2), (2, 4), (3, 9)]
        r = evaluate(cases, lambda x: x * 2)
        assert r['correct'] == 2 and abs(r['accuracy'] - 2 / 3) < 1e-9
        """,
    )
    add(
        slug="rate-limited-client",
        track="ai-python",
        title="Rate-limited LLM client stub",
        difficulty="medium",
        java_trap="Combine token bucket with call wrapper.",
        prompt="""
        RateLimitedClient(limiter, call_fn): .ask(prompt) waits until limiter.allow()
        then returns call_fn(prompt). limiter has allow()->bool; busy-wait with
        time.sleep(0.001) until allowed (ok for exercise).
        """,
        fn_name="RateLimitedClient",
        stub="""
        class RateLimitedClient:
            def __init__(self, limiter, call_fn):
                raise NotImplementedError
        """,
        solution="""
        import time

        class RateLimitedClient:
            def __init__(self, limiter, call_fn):
                self.limiter = limiter
                self.call_fn = call_fn

            def ask(self, prompt):
                while not self.limiter.allow():
                    time.sleep(0.001)
                return self.call_fn(prompt)
        """,
        test="""
        class L:
            def __init__(self):
                self.n = 0
            def allow(self):
                self.n += 1
                return self.n >= 2
        c = RateLimitedClient(L(), lambda p: 'A:' + p)
        assert c.ask('x') == 'A:x'
        """,
    )
    add(
        slug="embedding-lookup",
        track="ai-python",
        title="Embedding table lookup",
        difficulty="easy",
        java_trap="dict of vectors; mean-pool token embeddings.",
        prompt="mean_pool(table, token_ids) average vectors; unknown id → skip; all missing → zeros dim from any table value or [].",
        fn_name="mean_pool",
        stub="def mean_pool(table, token_ids):\n    raise NotImplementedError\n",
        solution="""
        def mean_pool(table, token_ids):
            vecs = [table[i] for i in token_ids if i in table]
            if not vecs:
                if not table:
                    return []
                dim = len(next(iter(table.values())))
                return [0.0] * dim
            dim = len(vecs[0])
            acc = [0.0] * dim
            for v in vecs:
                for i, x in enumerate(v):
                    acc[i] += x
            n = float(len(vecs))
            return [x / n for x in acc]
        """,
        test="""
        table = {1: [1.0, 0.0], 2: [0.0, 1.0]}
        assert mean_pool(table, [1, 2]) == [0.5, 0.5]
        """,
    )
    add(
        slug="attention-scores",
        track="ai-python",
        title="Scaled dot-product scores",
        difficulty="hard",
        java_trap="Attention interview whiteboard in pure Python.",
        prompt="""
        attention(q, ks) q vector, ks list of key vectors (same dim).
        Return softmax over [dot(q,k)/sqrt(dim) for k in ks].
        """,
        fn_name="attention",
        stub="def attention(q, ks):\n    raise NotImplementedError\n",
        solution="""
        import math

        def attention(q, ks):
            dim = len(q)
            scale = math.sqrt(dim)
            scores = [sum(a * b for a, b in zip(q, k)) / scale for k in ks]
            m = max(scores)
            exps = [math.exp(s - m) for s in scores]
            s = sum(exps)
            return [e / s for e in exps]
        """,
        test="""
        w = attention([1.0, 0.0], [[1.0, 0.0], [0.0, 1.0]])
        assert w[0] > w[1] and abs(sum(w) - 1) < 1e-9
        """,
    )


def _add_typing(add):
    add(
        slug="type-hints-generics",
        track="typing-tests",
        title="Generic Stack with TypeVar",
        difficulty="medium",
        java_trap="Java Stack<E>; typing.TypeVar + Generic.",
        prompt="Generic Stack[T] with push/pop/peek. pop on empty raises IndexError.",
        fn_name="Stack",
        stub="""
        from typing import Generic, TypeVar
        T = TypeVar('T')

        class Stack(Generic[T]):
            def __init__(self):
                raise NotImplementedError
        """,
        solution="""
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
        """,
        test="""
        s = Stack()
        s.push(1); s.push(2)
        assert s.peek() == 2 and s.pop() == 2
        """,
    )
    add(
        slug="overload-parse",
        track="typing-tests",
        title="typing.overload documentation",
        difficulty="medium",
        java_trap="Method overloads — Python uses @overload stubs + one impl.",
        prompt="""
        parse(x: str)->int and parse(x: list[str])->list[int] via overload.
        Implementation accepts both.
        """,
        fn_name="parse",
        stub="def parse(x):\n    raise NotImplementedError\n",
        solution="""
        from typing import overload, List, Union

        @overload
        def parse(x: str) -> int: ...
        @overload
        def parse(x: list) -> list: ...

        def parse(x: Union[str, list]):
            if isinstance(x, str):
                return int(x)
            return [int(i) for i in x]
        """,
        test="assert parse('5') == 5 and parse(['1', '2']) == [1, 2]\n",
    )
    add(
        slug="typed-dict-user",
        track="typing-tests",
        title="TypedDict payload",
        difficulty="easy",
        java_trap="DTOs without classes — TypedDict.",
        prompt="define UserDict TypedDict with id:int, name:str, active:bool optional total=False for active only — use inheritance or Required.",
        fn_name="make_user",
        stub="""
        def make_user(id, name, active=True):
            raise NotImplementedError
        """,
        solution="""
        from typing import TypedDict, Required

        class UserDict(TypedDict, total=False):
            id: Required[int]
            name: Required[str]
            active: bool

        def make_user(id, name, active=True) -> UserDict:
            return {'id': id, 'name': name, 'active': active}
        """,
        test="assert make_user(1, 'a')['active'] is True\n",
    )
    add(
        slug="pytest-parametrize-fn",
        track="typing-tests",
        title="Parametrize cases builder",
        difficulty="easy",
        java_trap="JUnitParameterized; build list of (input, expected) tuples.",
        prompt="cases_for_square() returns [(0,0),(2,4),(-3,9)] for a square function test table.",
        fn_name="cases_for_square",
        stub="def cases_for_square():\n    raise NotImplementedError\n",
        solution="def cases_for_square():\n    return [(0, 0), (2, 4), (-3, 9)]\n",
        test="""
        for x, y in cases_for_square():
            assert x * x == y
        """,
    )
    add(
        slug="dataclass-slots-py312",
        track="typing-tests",
        title="dataclass slots=True",
        difficulty="easy",
        java_trap="Frozen + slots record.",
        prompt="Item dataclass with sku:str, qty:int, slots=True, frozen=True.",
        fn_name="Item",
        stub="""
        from dataclasses import dataclass

        @dataclass
        class Item:
            pass
        """,
        solution="""
        from dataclasses import dataclass

        @dataclass(slots=True, frozen=True)
        class Item:
            sku: str
            qty: int
        """,
        test="""
        i = Item('a', 1)
        assert i.sku == 'a'
        try:
            i.qty = 2
            assert False
        except Exception:
            pass
        """,
    )
    add(
        slug="main-entrypoint",
        track="typing-tests",
        title="__main__ argv parse",
        difficulty="easy",
        java_trap="public static void main; Python __name__ == '__main__'.",
        prompt="parse_args(argv) where argv like ['prog','--name','Ada'] → {'name':'Ada'}. Only --name supported.",
        fn_name="parse_args",
        stub="def parse_args(argv):\n    raise NotImplementedError\n",
        solution="""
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
        """,
        test="assert parse_args(['prog', '--name', 'Ada']) == {'name': 'Ada'}\n",
    )
    add(
        slug="pathlib-atomic-write",
        track="typing-tests",
        title="Atomic file write",
        difficulty="medium",
        java_trap="Write temp then replace — crash-safe config writes.",
        prompt="atomic_write(path, text) write via temp file in same dir then os.replace.",
        fn_name="atomic_write",
        stub="def atomic_write(path, text):\n    raise NotImplementedError\n",
        solution="""
        import os
        from pathlib import Path

        def atomic_write(path, text):
            path = Path(path)
            tmp = path.with_suffix(path.suffix + '.tmp')
            tmp.write_text(text, encoding='utf-8')
            os.replace(tmp, path)
        """,
        test="""
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'f.txt'
            atomic_write(p, 'hello')
            assert p.read_text() == 'hello'
        """,
    )
    add(
        slug="context-null",
        track="typing-tests",
        title="nullcontext optional resource",
        difficulty="easy",
        java_trap="Optional AutoCloseable; contextlib.nullcontext.",
        prompt="maybe_open(path_or_none) returns context manager yielding file or None.",
        fn_name="maybe_open",
        stub="def maybe_open(path_or_none):\n    raise NotImplementedError\n",
        solution="""
        from contextlib import nullcontext

        def maybe_open(path_or_none):
            if path_or_none is None:
                return nullcontext(None)
            return open(path_or_none, 'r', encoding='utf-8')
        """,
        test="""
        import tempfile, os
        with maybe_open(None) as f:
            assert f is None
        with tempfile.NamedTemporaryFile('w', delete=False, encoding='utf-8') as t:
            t.write('z')
            name = t.name
        with maybe_open(name) as f:
            assert f.read() == 'z'
        os.unlink(name)
        """,
    )
    add(
        slug="exception-group-notes",
        track="typing-tests",
        title="Exception notes / chaining",
        difficulty="medium",
        java_trap="Suppressed/causes; Python raise X from Y and add_note (3.11).",
        prompt="""
        wrap_failure(fn) calls fn(); on exception raise RuntimeError('wrap') from e
        and if add_note exists, add note 'failed in wrap_failure'.
        """,
        fn_name="wrap_failure",
        stub="def wrap_failure(fn):\n    raise NotImplementedError\n",
        solution="""
        def wrap_failure(fn):
            try:
                return fn()
            except Exception as e:
                err = RuntimeError('wrap')
                if hasattr(err, 'add_note'):
                    err.add_note('failed in wrap_failure')
                raise err from e
        """,
        test="""
        try:
            wrap_failure(lambda: 1 / 0)
            assert False
        except RuntimeError as e:
            assert e.__cause__ is not None
        """,
    )
    add(
        slug="protocol-supports-close",
        track="typing-tests",
        title="runtime_checkable Protocol",
        difficulty="medium",
        java_trap="instanceof interface; @runtime_checkable Protocol.",
        prompt="""
        SupportsClose Protocol with close(). closer(obj) calls close if isinstance
        via Protocol, else no-op. Mark runtime_checkable.
        """,
        fn_name="closer",
        stub="""
        def closer(obj):
            raise NotImplementedError
        """,
        solution="""
        from typing import Protocol, runtime_checkable

        @runtime_checkable
        class SupportsClose(Protocol):
            def close(self) -> None: ...

        def closer(obj):
            if isinstance(obj, SupportsClose):
                obj.close()
        """,
        test="""
        class R:
            def __init__(self):
                self.closed = False
            def close(self):
                self.closed = True
        r = R()
        closer(r)
        closer(123)
        assert r.closed is True
        """,
    )


def materialize(exercises: list[Ex]) -> None:
    for d in (MUSCLE / "solutions", STUBS, TESTS, MUSCLE):
        d.mkdir(parents=True, exist_ok=True)

    catalog = []
    # group solution modules by track
    by_track: dict[str, list[Ex]] = {}
    for ex in exercises:
        by_track.setdefault(ex.track, []).append(ex)
        catalog.append(
            {
                "id": ex.id,
                "slug": ex.slug,
                "track": ex.track,
                "title": ex.title,
                "difficulty": ex.difficulty,
                "java_trap": ex.java_trap,
                "prompt": ex.prompt,
                "fn_name": ex.fn_name,
            }
        )

    (MUSCLE / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n")

    init_exports = []
    for track, items in by_track.items():
        mod_name = track.replace("-", "_")
        parts = [f'"""Official solutions for track: {track}."""', "from __future__ import annotations", ""]
        for ex in items:
            parts.append(f"# --- {ex.id:03d} {ex.slug} ---")
            parts.append(ex.solution.rstrip())
            parts.append("")
            # stub file
            stub_path = STUBS / f"{ex.id:03d}_{ex.slug}.py"
            stub_body = (
                f'"""\n'
                f"{ex.id:03d}. {ex.title}\n"
                f"Track: {ex.track} | Difficulty: {ex.difficulty}\n\n"
                f"Java trap: {ex.java_trap}\n\n"
                f"{ex.prompt}\n"
                f'"""\n'
                f"from __future__ import annotations\n\n"
                f"{ex.stub}"
            )
            stub_path.write_text(stub_body)
            # per-exercise test module that imports solution
            test_path = TESTS / f"test_{ex.id:03d}_{ex.slug}.py"
            # Import all names from solution module — tests use bare names
            test_fn = "test_" + ex.slug.replace("-", "_")
            test_body = (
                f"from __future__ import annotations\n"
                f"from muscle.solutions.{mod_name} import *  # noqa: F403\n\n"
                f"def {test_fn}():\n"
                + "".join(f"    {line}\n" for line in ex.test.splitlines() if line.strip())
            )
            test_path.write_text(test_body)
            init_exports.append(ex)

        (MUSCLE / "solutions" / f"{mod_name}.py").write_text("\n".join(parts) + "\n")

    (MUSCLE / "solutions" / "__init__.py").write_text(
        '"""Official solutions. Prefer stubs/ for practice."""\n'
    )

    # runner
    (MUSCLE / "__main__.py").write_text(
        textwrap.dedent(
            '''
            from __future__ import annotations

            import argparse
            import json
            import runpy
            import sys
            import traceback
            from pathlib import Path

            ROOT = Path(__file__).resolve().parents[1]
            CATALOG = json.loads((Path(__file__).resolve().parent / "catalog.json").read_text())


            def find(ex_id: int):
                for row in CATALOG:
                    if row["id"] == ex_id:
                        return row
                raise SystemExit(f"Unknown exercise id: {ex_id}")


            def reveal(ex_id: int) -> None:
                row = find(ex_id)
                track = row["track"].replace("-", "_")
                path = Path(__file__).resolve().parent / "solutions" / f"{track}.py"
                text = path.read_text()
                marker = f"# --- {ex_id:03d} {row['slug']} ---"
                if marker not in text:
                    raise SystemExit("Solution marker not found")
                chunk = text.split(marker, 1)[1]
                next_mark = chunk.find("\\n# --- ")
                if next_mark != -1:
                    chunk = chunk[:next_mark]
                print(f"# {ex_id:03d} {row['title']}\\n")
                print(chunk.strip())


            def run_test_file(path: Path) -> bool:
                try:
                    runpy.run_path(str(path), run_name="__test__")
                    # execute test_* functions
                    ns = runpy.run_path(str(path))
                    ok = True
                    for name, fn in list(ns.items()):
                        if name.startswith("test_") and callable(fn):
                            fn()
                    return ok
                except Exception:
                    traceback.print_exc()
                    return False


            def check(ex_id: int | None, track: str | None, use_solutions: bool) -> int:
                # Tests currently import official solutions. For stub practice,
                # users copy stubs → implement → temporarily point imports, or use reveal after.
                rows = CATALOG
                if ex_id is not None:
                    rows = [find(ex_id)]
                if track is not None:
                    rows = [r for r in rows if r["track"] == track]
                if not use_solutions:
                    print(
                        "Practice mode: implement files in stubs/, then compare with "
                        "`python -m muscle reveal <id>`. Running official solution tests.\\n"
                    )
                failed = 0
                for row in rows:
                    test = ROOT / "tests" / f"test_{row['id']:03d}_{row['slug']}.py"
                    # Import and run test function properly
                    import importlib.util

                    spec = importlib.util.spec_from_file_location(test.stem, test)
                    mod = importlib.util.module_from_spec(spec)
                    try:
                        spec.loader.exec_module(mod)
                        for name in dir(mod):
                            if name.startswith("test_"):
                                getattr(mod, name)()
                        print(f"PASS  {row['id']:03d} {row['slug']}")
                    except Exception as e:
                        failed += 1
                        print(f"FAIL  {row['id']:03d} {row['slug']}: {e}")
                print(f"\\n{len(rows) - failed}/{len(rows)} passed")
                return 1 if failed else 0


            def list_ex(track: str | None) -> None:
                rows = CATALOG if track is None else [r for r in CATALOG if r["track"] == track]
                for r in rows:
                    print(f"{r['id']:03d}  {r['track']:<14} {r['difficulty']:<7} {r['title']}")


            def main(argv: list[str]) -> int:
                p = argparse.ArgumentParser(prog="python -m muscle")
                sub = p.add_subparsers(dest="cmd", required=True)

                p_list = sub.add_parser("list", help="list exercises")
                p_list.add_argument("--track")

                p_check = sub.add_parser("check", help="run tests")
                p_check.add_argument("id", nargs="?", type=int)
                p_check.add_argument("--track")
                p_check.add_argument("--solutions", action="store_true")

                p_reveal = sub.add_parser("reveal", help="show official solution")
                p_reveal.add_argument("id", type=int)

                p_show = sub.add_parser("show", help="show prompt")
                p_show.add_argument("id", type=int)

                args = p.parse_args(argv)
                if args.cmd == "list":
                    list_ex(args.track)
                    return 0
                if args.cmd == "reveal":
                    reveal(args.id)
                    return 0
                if args.cmd == "show":
                    row = find(args.id)
                    print(f"{row['id']:03d}. {row['title']}")
                    print(f"Track: {row['track']} | {row['difficulty']}")
                    print(f"Java trap: {row['java_trap']}\\n")
                    print(row["prompt"])
                    print(f"\\nStub: stubs/{row['id']:03d}_{row['slug']}.py")
                    return 0
                if args.cmd == "check":
                    return check(args.id, args.track, args.solutions)
                return 2


            if __name__ == "__main__":
                raise SystemExit(main(sys.argv[1:]))
            '''
        ).lstrip()
    )

    # PRACTICE guide
    (ROOT / "PRACTICE.md").write_text(
        textwrap.dedent(
            """
            # Practice protocol (Java → Python)

            You already know algorithms. What interviewers probe is whether you
            **think in Python** under pressure.

            ## Daily loop (90 minutes)

            1. Warm-up: 3 `java-rewire` drills (no peeking).
            2. One medium from `data-model` or `functions`.
            3. One hard from `concurrency` / `backend` / `ai-python` alternating days.
            4. End by narrating aloud: *Java would… / In Python I… / Complexity…*

            ## Anti-tutorial rules

            - No video. No scrolling blogs mid-drill.
            - Fail for 15 minutes before `reveal`.
            - After reveal, delete your stub body and redo from memory next day.
            - Prefer stdlib. Naming libraries is fine; implementing the idea is better.

            ## What "really good at Python" sounds like

            - Uses unpacking, `enumerate`, `zip(strict=True)`, comprehensions appropriately
            - Reaches for `deque`, `Counter`, `heapq`, `bisect`, `itertools` without hesitation
            - Writes generators for IO/API pipelines instead of stuffing lists
            - Knows GIL implications and picks threads vs processes vs asyncio deliberately
            - Can sketch retry/backoff, circuit breaker, pagination, rate limit in 10 minutes
            - For AI roles: chunking, top-k, cosine, softmax stability, eval harness, streaming

            ## Commands

            ```bash
            python3 -m muscle list
            python3 -m muscle list --track backend
            python3 -m muscle show 42
            # implement stubs/042_*.py
            python3 -m muscle reveal 42
            python3 -m muscle check --solutions
            ```
            """
        ).lstrip()
    )

    print(f"Built {len(exercises)} exercises across {len(by_track)} tracks")


if __name__ == "__main__":
    exercises = build()
    assert len(exercises) >= 100, len(exercises)
    materialize(exercises)
    print("IDs:", exercises[0].id, "...", exercises[-1].id, "count=", len(exercises))
