# Python Interview Muscle — Questions & Answers

133 Q&A drills for Java → Python (backend / AI engineer interviews).

Format for every item: **Question** then **Answer**.
Cover the question, write your solution, then read the answer.

## Tracks

- 01 — Java → Python rewiring (15)
- 02 — Data model & dunders (12)
- 03 — Iterators, generators, itertools (15)
- 04 — Functions, closures, decorators (12)
- 05 — Collections mastery (15)
- 06 — Algorithms in Pythonic style (15)
- 07 — Concurrency & asyncio (12)
- 08 — Backend muscle (15)
- 09 — AI engineer Python (12)
- 10 — Typing, packaging, tests (10)

---

## 01 — Java → Python rewiring

### Q001. Tuple swap without temp

*easy*

**Question**

Return (b, a) using tuple unpacking. No temp variable, no list.

*Java trap:* Java needs a temp variable or array swap helper.

**Answer**

```python
def swap(a, b):
    return b, a
```

---

### Q002. Star-unpack head / rest / tail

*easy*

**Question**

Given a non-empty sequence, return (first, middle_list, last).
middle_list is everything between first and last (possibly empty).
For a single-element sequence, treat first==last and middle=[].
Actually: require len >= 2. For len==1, raise ValueError.

*Java trap:* Java arrays force manual index math; Python unpacks.

**Answer**

```python
def head_rest_tail(xs):
    if len(xs) < 2:
        raise ValueError('need at least 2 elements')
    first, *middle, last = xs
    return first, middle, last
```

---

### Q003. Filter by Python truthiness

*easy*

**Question**

Return a new list keeping only truthy values (use bool protocol, not `is True`).

*Java trap:* Java has no single truthiness; empty list/0/'' are falsey in Python.

**Answer**

```python
def keep_truthy(xs):
    return [x for x in xs if x]
```

---

### Q004. EAFP parse ints from mixed list

*easy*

**Question**

Given a list of mixed objects, return a list of ints successfully parsed
via int(x). Skip values that raise ValueError or TypeError. Do not
pre-check types — use EAFP.

*Java trap:* Java LBYL with instanceof; Python prefers try/except (EAFP).

**Answer**

```python
def parse_ints(xs):
    out = []
    for x in xs:
        try:
            out.append(int(x))
        except (TypeError, ValueError):
            continue
    return out
```

---

### Q005. Rotate list with slicing

*easy*

**Question**

Rotate list xs left by k positions (k may be > len or negative).
Return a new list. Empty list → empty list.

*Java trap:* Java Collections.rotate or manual loops; Python slicing is O(n) and clear.

**Answer**

```python
def rotate_left(xs, k):
    n = len(xs)
    if n == 0:
        return []
    k %= n
    return xs[k:] + xs[:k]
```

---

### Q006. Nested dict get without KeyError

*easy*

**Question**

Return data['user']['profile']['name'] if the path exists, else default.
Do not use try/except. Do not use pandas.

*Java trap:* Java Map.get returns null; chaining NPEs. Use .get with defaults.

**Answer**

```python
def nested_name(data, default='anonymous'):
    return data.get('user', {}).get('profile', {}).get('name', default)
```

---

### Q007. Index-aware transform with enumerate

*easy*

**Question**

Return list of strings f'{i}:{value}' for each item, i starting at start.

*Java trap:* Java indexed for-loop; Python uses enumerate.

**Answer**

```python
def label_items(xs, start=0):
    return [f'{i}:{v}' for i, v in enumerate(xs, start=start)]
```

---

### Q008. Zip dict from parallel lists (strict)

*easy*

**Question**

Build a dict from keys and values. If lengths differ, raise ValueError.
Use zip(strict=True) if available; otherwise emulate.

*Java trap:* Java needs a loop and length check; zip(strict=True) is the Python 3.10+ idiom.

**Answer**

```python
def dict_from_parallel(keys, values):
    try:
        return dict(zip(keys, values, strict=True))
    except TypeError:
        if len(keys) != len(values):
            raise ValueError('length mismatch')
        return dict(zip(keys, values))
```

---

### Q009. Identity vs equality helper

*easy*

**Question**

Return a tuple (equal, identical) for a and b comparing with == and is.

*Java trap:* Java == is reference for objects; equals() for value. Python == is value, is is identity.

**Answer**

```python
def compare_pair(a, b):
    return (a == b, a is b)
```

---

### Q010. Walrus operator chunk loop

*medium*

**Question**

Given a callable read_chunk() that returns a list of items or [] when done,
collect all items into one list. Use the walrus operator in a while loop.
Do not call read_chunk more than necessary.

*Java trap:* Java while((n=read())!=-1); Python 3.8+ walrus does the same cleanly.

**Answer**

```python
def drain_chunks(read_chunk):
    out = []
    while chunk := read_chunk():
        out.extend(chunk)
    return out
```

---

### Q011. with-statement temp file pattern

*medium*

**Question**

Write text to path using a with-open context manager (utf-8), then read it
back and return the content. Truncate/overwrite if exists.

*Java trap:* Java try-with-resources; Python `with` is the same idea — always show it.

**Answer**

```python
def write_and_read(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
```

---

### Q012. Debug f-string self-documenting

*easy*

**Question**

Given name and score, return a debug string exactly like:
name='Ada' score=99
using self-documenting f-string syntax (no manual labels beyond the vars).

*Java trap:* Java string concat / SLF4J; Python 3.8 f'{x=}' is interview candy when used tastefully.

**Answer**

```python
def debug_score(name, score):
    return f'{name=} {score=}'
```

---

### Q013. Structural pattern match on status

*medium*

**Question**

Classify HTTP status code:
  1xx -> 'informational'
  2xx -> 'success'
  3xx -> 'redirect'
  4xx -> 'client_error'
  5xx -> 'server_error'
  else -> 'invalid'
Use match/case (not a chain of ifs).

*Java trap:* Java switch expressions; Python 3.10 match/case with guards.

**Answer**

```python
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
```

---

### Q014. Kwargs overlay on defaults

*easy*

**Question**

Merge defaults and overrides (overrides win). Return a new dict.
Neither input should be mutated.

*Java trap:* Java Builder pattern; Python dict merge | or {**a, **b}.

**Answer**

```python
def merge_config(defaults, overrides):
    return {**defaults, **overrides}
```

---

### Q015. Pathlib collect suffixes

*medium*

**Question**

Recursively find all files under root with the given suffix (e.g. '.py').
Return sorted paths as strings. Use pathlib.

*Java trap:* Java NIO Files.walk; Python pathlib is the modern answer.

**Answer**

```python
from pathlib import Path

def find_by_suffix(root, suffix):
    root = Path(root)
    return sorted(str(p) for p in root.rglob(f'*{suffix}') if p.is_file())
```

---

## 02 — Data model & dunders

### Q016. Point with __repr__ and __str__

*easy*

**Question**

Implement class Point(x, y) with:
  str(p) -> '(x, y)'
  repr(p) -> 'Point(x, y)' with values.

*Java trap:* Java toString serves both; Python splits debug (__repr__) vs human (__str__).

**Answer**

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x}, {self.y})'

    def __repr__(self):
        return f'Point({self.x}, {self.y})'
```

---

### Q017. Equality + hash for value object

*medium*

**Question**

Implement immutable UserId(value: str) usable as dict keys.
Equal when value equal. Raise TypeError if value is not str.

*Java trap:* Java equals/hashCode contract; same in Python — mutable hashed objects are a footgun.

**Answer**

```python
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
```

---

### Q018. Ordered dataclass

*easy*

**Question**

Create a dataclass Version(major, minor, patch) that sorts naturally
and is frozen. Field order defines comparison.

*Java trap:* Java record + Comparable; Python dataclass(order=True).

**Answer**

```python
from dataclasses import dataclass

@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int
```

---

### Q019. Sequence protocol Vector

*medium*

**Question**

Vector wrapping a list of numbers. Support len(), indexing, and slicing
(slicing returns a new Vector). Iteration should work automatically.

*Java trap:* Java List interface; Python __len__ + __getitem__ enables iteration/slicing.

**Answer**

```python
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
```

---

### Q020. Context manager timer

*medium*

**Question**

Timer context manager. On exit, set .elapsed to seconds (float) spent inside.
Use time.perf_counter. Suppress nothing.

*Java trap:* Java AutoCloseable; Python __enter__/__exit__ or contextlib.

**Answer**

```python
import time

class Timer:
    def __enter__(self):
        self._start = time.perf_counter()
        self.elapsed = None
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self._start
        return False
```

---

### Q021. contextlib.contextmanager generator

*medium*

**Question**

Write @contextmanager function acquired(lock) that acquires lock (call .acquire()),
yields the lock, and always releases in finally.

*Java trap:* Generator-based resource lifecycle is a Python-specific idiom interviewers love.

**Answer**

```python
from contextlib import contextmanager

@contextmanager
def acquired(lock):
    lock.acquire()
    try:
        yield lock
    finally:
        lock.release()
```

---

### Q022. Callable object with __call__

*easy*

**Question**

Counter() instance: each call increments and returns the new count.
Start at 0; first call returns 1.

*Java trap:* Java Function/Supplier interfaces; Python any object can be callable.

**Answer**

```python
class CounterCall:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.count
```

---

### Q023. Validated property

*medium*

**Question**

class Temperature with .celsius property. Setter rejects values below -273.15
with ValueError. Init via Temperature(celsius=...).

*Java trap:* Java getters/setters; Python @property keeps attribute syntax.

**Answer**

```python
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
```

---

### Q024. Typing Protocol for dump()

*medium*

**Question**

Define Protocol Dumpable with method dump(self) -> dict.
Implement to_jsonable(obj: Dumpable) -> dict that calls dump().
Also implement User(name) with dump.
(Runtime check optional; focus on Protocol + function.)

*Java trap:* Java interfaces; Python Protocol is structural typing (duck typing + types).

**Answer**

```python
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
```

---

### Q025. __slots__ tiny record

*easy*

**Question**

class Node with __slots__ = ('value', 'next'). Init value, next=None.
Assigning an unknown attribute must raise AttributeError.

*Java trap:* Java objects have fixed fields; Python __dict__ is flexible but heavier — slots when it matters.

**Answer**

```python
class Node:
    __slots__ = ('value', 'next')

    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

---

### Q026. Simple data descriptor

*hard*

**Question**

LoggedAttr descriptor: stores per-instance value under a private name.
On set, append (name, value) to instance._log list (create if missing).
On get, return stored value or default if unset.
class Demo: x = LoggedAttr('x', default=0)

*Java trap:* Rare in Java; descriptors power @property and ORMs — senior signal if you know them.

**Answer**

```python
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
```

---

### Q027. ABC repository interface

*medium*

**Question**

Abstract Repository with abstract get(id) and save(entity).
InMemoryRepo implements with a dict. save uses entity.id as key.

*Java trap:* Java abstract class/interface; Python abc.ABC + @abstractmethod.

**Answer**

```python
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
```

---

## 03 — Iterators, generators, itertools

### Q028. Countdown generator

*easy*

**Question**

Yield n, n-1, ... 1. If n<=0, yield nothing.

*Java trap:* Java Iterator/Stream; Python yield is lighter and stateful.

**Answer**

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1
```

---

### Q029. Generators are single-pass

*easy*

**Question**

Implement sum_twice(iterable) that tries to sum an iterable twice and returns
(first_sum, second_sum). This demonstrates generators exhaust.

*Java trap:* Java Streams also single-pass; candidates forget and 'reuse' a generator.

**Answer**

```python
def sum_twice(iterable):
    # sum() calls iter() each time — lists re-iterate; generators stay exhausted.
    first = sum(iterable)
    second = sum(iterable)
    return first, second
```

---

### Q030. yield from flatten one level

*easy*

**Question**

Flatten one level: flatten([[1,2],[3],[],[4,5]]) -> 1..5 as generator.

*Java trap:* Java flatMap; Python yield from delegates iteration.

**Answer**

```python
def flatten(list_of_lists):
    for xs in list_of_lists:
        yield from xs
```

---

### Q031. Sliding window iterator

*medium*

**Question**

Yield tuples of size size over xs. If len(xs) < size, yield nothing.

*Java trap:* Common ML/backend batching cousin; use collections.deque.

**Answer**

```python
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
```

---

### Q032. Batch iterable into lists of n

*medium*

**Question**

Yield lists of at most n items from iterable. Last batch may be smaller.
n must be >= 1.

*Java trap:* Guava Lists.partition; Python 3.12 itertools.batched — implement yourself.

**Answer**

```python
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
```

---

### Q033. groupby runs of consecutive keys

*medium*

**Question**

Given a pre-sorted list of (key, value), return dict key -> list of values
using itertools.groupby.

*Java trap:* groupby only groups *consecutive* keys — classic interview trap.

**Answer**

```python
from itertools import groupby
from operator import itemgetter

def group_sorted(pairs):
    out = {}
    for key, group in groupby(pairs, key=itemgetter(0)):
        out[key] = [v for _, v in group]
    return out
```

---

### Q034. Pagination with islice

*easy*

**Question**

Return page (0-based) of size page_size from xs as a list.

*Java trap:* Stream.skip/limit; itertools.islice is the stdlib tool.

**Answer**

```python
from itertools import islice

def page(xs, page_size, page_idx):
    start = page_idx * page_size
    return list(islice(xs, start, start + page_size))
```

---

### Q035. tee for dual pass

*medium*

**Question**

Given a one-shot iterable of numbers, return (count, total) without
converting the whole thing to a list first. Use itertools.tee.

*Java trap:* Need two passes over a one-shot iterator without list() — itertools.tee.

**Answer**

```python
from itertools import tee

def count_and_sum(iterable):
    a, b = tee(iterable)
    return sum(1 for _ in a), sum(b)
```

---

### Q036. Running balance with accumulate

*easy*

**Question**

Given deltas starting from 0, return list of running balances via itertools.accumulate.

*Java trap:* Manual loop is fine; accumulate shows stdlib fluency.

**Answer**

```python
from itertools import accumulate

def running_balance(deltas):
    return list(accumulate(deltas))
```

---

### Q037. Unique ever-seen lazy

*medium*

**Question**

Yield unique items preserving first-seen order (lazy).

*Java trap:* LinkedHashSet; Python generator + set for lazy unique.

**Answer**

```python
def unique_everseen(iterable):
    seen = set()
    for item in iterable:
        if item not in seen:
            seen.add(item)
            yield item
```

---

### Q038. Round-robin merge

*hard*

**Question**

Round-robin yield from multiple iterables until all exhausted.
Skip exhausted ones. roundrobin('ABC', 'D', 'EF') -> A D E B F C

*Java trap:* Fair scheduling across iterators — good concurrency mental model.

**Answer**

```python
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
```

---

### Q039. Lazy processing pipeline

*medium*

**Question**

pipeline(nums): yield str(n*n) for even n only, lazy.

*Java trap:* Stream pipeline; keep generators — no intermediate lists.

**Answer**

```python
def pipeline(nums):
    return (str(n * n) for n in nums if n % 2 == 0)
```

---

### Q040. Generator .send for running average

*hard*

**Question**

running_avg() coroutine: prime with next()/__next__, then send numbers.
After each send, yield the arithmetic mean so far. Send None to stop.

*Java trap:* Coroutines via send() — niche but shows depth beyond for-loops.

**Answer**

```python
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
```

---

### Q041. iter(callable, sentinel)

*medium*

**Question**

drain_reader(read_fn, sentinel='') collects read_fn() results until sentinel.
Use iter(read_fn, sentinel).

*Java trap:* Two-arg iter is underused and very Pythonic for readers.

**Answer**

```python
def drain_reader(read_fn, sentinel=''):
    return list(iter(read_fn, sentinel))
```

---

### Q042. Pairwise differences

*easy*

**Question**

Return list of (b-a) for consecutive pairs in xs.

*Java trap:* Implement pairwise (itertools.pairwise in 3.10+).

**Answer**

```python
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
```

---

## 04 — Functions, closures, decorators

### Q043. Closure factory

*easy*

**Question**

make_multiplier(n) returns a function that multiplies its argument by n.

*Java trap:* Java lambdas capture effectively-final; Python closes over names (late binding!).

**Answer**

```python
def make_multiplier(n):
    def inner(x):
        return x * n
    return inner
```

---

### Q044. Fix late-binding lambdas

*medium*

**Question**

make_adders(n) should return a list of n functions where funcs[i](x) == x+i.
Fix the late-binding bug (do not use a class).

*Java trap:* Classic Python gotcha: lambdas in loop capture variable, not value.

**Answer**

```python
def make_adders(n):
    return [lambda x, i=i: x + i for i in range(n)]
```

---

### Q045. Safe default for accumulating list

*easy*

**Question**

append_item(item, bucket=None) appends to bucket (new list if None) and returns it.

*Java trap:* Mutable default args are shared — deadly interview filter.

**Answer**

```python
def append_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

---

### Q046. Timing decorator with wraps

*medium*

**Question**

timed(fn) decorator: set fn_wrapper.last_elapsed after each call (perf_counter).
Preserve __name__ via wraps.

*Java trap:* Annotations/AOP; Python decorators + functools.wraps preserve metadata.

**Answer**

```python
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
```

---

### Q047. Parameterized retry decorator

*medium*

**Question**

retry(times, exceptions=(Exception,)) retries the function up to times
on matching exceptions. After final failure, re-raise.

*Java trap:* Resilience4j annotations; show decorator factories (decorator with args).

**Answer**

```python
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
```

---

### Q048. lru_cache fibonacci

*easy*

**Question**

fib(n) with functools.lru_cache. n>=0, fib(0)=0, fib(1)=1.

*Java trap:* Memoization by hand vs @lru_cache — know both.

**Answer**

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

---

### Q049. partial for sort key

*easy*

**Question**

sort_by_field(rows, field) returns rows sorted by dict field ascending,
using functools.partial or operator.itemgetter (either ok).

*Java trap:* Comparator.comparing; functools.partial binds args.

**Answer**

```python
from operator import itemgetter

def sort_by_field(rows, field):
    return sorted(rows, key=itemgetter(field))
```

---

### Q050. singledispatch serializer

*medium*

**Question**

to_jsonish(obj):
  None -> None
  (bool,int,float,str) -> as-is
  list/tuple -> list of to_jsonish
  dict -> {str(k): to_jsonish(v)}
Use functools.singledispatch.

*Java trap:* Visitor / overload; singledispatch is the stdlib multimethod.

**Answer**

```python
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
```

---

### Q051. Function composition

*easy*

**Question**

compose(f, g) returns a function that computes f(g(x)).

*Java trap:* Function.andThen; compose(f,g)(x) == f(g(x)).

**Answer**

```python
def compose(f, g):
    return lambda x: f(g(x))
```

---

### Q052. map/filter/reduce pipeline

*easy*

**Question**

sum_squares_of_odds(xs) via filter/map/sum (or reduce). Odds only, square, sum.

*Java trap:* Streams map/filter/reduce — know Python equivalents and when list comps win.

**Answer**

```python
def sum_squares_of_odds(xs):
    return sum(map(lambda x: x * x, filter(lambda x: x % 2 == 1, xs)))
```

---

### Q053. Count calls decorator

*easy*

**Question**

count_calls(fn) adds .calls attribute starting at 0, increments each invocation.

*Java trap:* Simple decorator state on wrapper attributes.

**Answer**

```python
from functools import wraps

def count_calls(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return fn(*args, **kwargs)
    wrapper.calls = 0
    return wrapper
```

---

### Q054. cached_property style

*medium*

**Question**

class Loader with expensive() method that should compute once per instance.
Use functools.cached_property. expensive returns len(self.data) * 2 and
increments self.hits each real computation.

*Java trap:* Lazy init fields; functools.cached_property is the modern answer.

**Answer**

```python
from functools import cached_property

class Loader:
    def __init__(self, data):
        self.data = data
        self.hits = 0

    @cached_property
    def expensive(self):
        self.hits += 1
        return len(self.data) * 2
```

---

## 05 — Collections mastery

### Q055. Anagram check with Counter

*easy*

**Question**

are_anagrams(a, b) ignoring spaces and case.

*Java trap:* HashMap frequency tables; Counter is the idiom.

**Answer**

```python
from collections import Counter

def are_anagrams(a, b):
    norm = lambda s: Counter(ch.lower() for ch in s if not ch.isspace())
    return norm(a) == norm(b)
```

---

### Q056. Adjacency list with defaultdict

*easy*

**Question**

build_graph(edges) where edges is list of (u,v) undirected → dict node->sorted neighbors.

*Java trap:* computeIfAbsent; defaultdict(list) is cleaner.

**Answer**

```python
from collections import defaultdict

def build_graph(edges):
    g = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    return {k: sorted(vs) for k, vs in g.items()}
```

---

### Q057. Palindrome with deque

*easy*

**Question**

is_palindrome(s) alphanumeric only, case-insensitive, using deque.

*Java trap:* ArrayDeque; collections.deque for O(1) both ends.

**Answer**

```python
from collections import deque

def is_palindrome(s):
    dq = deque(ch.lower() for ch in s if ch.isalnum())
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True
```

---

### Q058. Top-k with heapq

*medium*

**Question**

topk(xs, k) returns k largest sorted descending. k may exceed len.

*Java trap:* PriorityQueue; heapq.nlargest is idiomatic.

**Answer**

```python
import heapq

def topk(xs, k):
    return heapq.nlargest(k, xs)
```

---

### Q059. Merge k sorted lists

*medium*

**Question**

merge_sorted(list_of_sorted_lists) -> one sorted list.

*Java trap:* heapq.merge lazily merges sorted inputs.

**Answer**

```python
import heapq

def merge_sorted(lists):
    return list(heapq.merge(*lists))
```

---

### Q060. Grade bands with bisect

*medium*

**Question**

grade(score) with breakpoints [60, 70, 80, 90] -> labels
['F','D','C','B','A'] using bisect.

*Java trap:* binarySearch; bisect keeps sorted insertion points.

**Answer**

```python
import bisect

def grade(score):
    breakpoints = [60, 70, 80, 90]
    labels = ['F', 'D', 'C', 'B', 'A']
    return labels[bisect.bisect(breakpoints, score)]
```

---

### Q061. namedtuple records

*easy*

**Question**

make_trade(symbol, qty, price) returns a namedtuple Trade with .notional = qty*price property via method.

*Java trap:* records; namedtuple is lightweight immutable row type.

**Answer**

```python
from collections import namedtuple

class Trade(namedtuple('Trade', 'symbol qty price')):
    @property
    def notional(self):
        return self.qty * self.price

def make_trade(symbol, qty, price):
    return Trade(symbol, qty, price)
```

---

### Q062. Deep merge dicts

*medium*

**Question**

deep_merge(a, b) recursively merges dicts (b wins on conflicts).
Non-dict values are replaced. Do not mutate inputs.

*Java trap:* Nested config overlays — common backend task.

**Answer**

```python
def deep_merge(a, b):
    out = dict(a)
    for k, v in b.items():
        if k in out and isinstance(out[k], dict) and isinstance(v, dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out
```

---

### Q063. Set algebra for tags

*easy*

**Question**

tag_report(required, have) -> dict with missing, extra, ok (bool all required present).

*Java trap:* retainAll/removeAll; Python set operators are readable.

**Answer**

```python
def tag_report(required, have):
    req, hv = set(required), set(have)
    missing = req - hv
    extra = hv - req
    return {'missing': missing, 'extra': extra, 'ok': not missing}
```

---

### Q064. Stable multi-key sort

*medium*

**Question**

sort_people(people): each is dict with name, dept, age.
Sort by dept asc, then age asc, then name asc. Use stable sorts or a tuple key.

*Java trap:* Python sort is stable — sort by secondary then primary.

**Answer**

```python
def sort_people(people):
    return sorted(people, key=lambda p: (p['dept'], p['age'], p['name']))
```

---

### Q065. ChainMap layered settings

*medium*

**Question**

resolve(key, overlays) where overlays is a list of dicts from highest to lowest priority.
Return first found value or raise KeyError. Use ChainMap.

*Java trap:* Layered config without copying — ChainMap.

**Answer**

```python
from collections import ChainMap

def resolve(key, overlays):
    return ChainMap(*overlays)[key]
```

---

### Q066. Mode via most_common

*easy*

**Question**

mode(xs) returns the most common element. Tie-break: smallest element.

*Java trap:* Frequency mode; Counter.most_common(1).

**Answer**

```python
from collections import Counter

def mode(xs):
    counts = Counter(xs)
    best = max(counts.values())
    return min(k for k, v in counts.items() if v == best)
```

---

### Q067. Rolling log with maxlen

*easy*

**Question**

RollingLog(n) with .add(item) and .items() list oldest→newest, capacity n.

*Java trap:* Ring buffer; deque(maxlen=n).

**Answer**

```python
from collections import deque

class RollingLog:
    def __init__(self, n):
        self._q = deque(maxlen=n)

    def add(self, item):
        self._q.append(item)

    def items(self):
        return list(self._q)
```

---

### Q068. Inverted index

*medium*

**Question**

invert(docs: dict[id, list[str]]) -> dict[term, sorted list of ids].

*Java trap:* Search indexing micro-exercise — defaultdict(set).

**Answer**

```python
from collections import defaultdict

def invert(docs):
    idx = defaultdict(set)
    for doc_id, terms in docs.items():
        for t in terms:
            idx[t].add(doc_id)
    return {t: sorted(ids) for t, ids in idx.items()}
```

---

### Q069. Transpose rows with zip

*easy*

**Question**

transpose(matrix) for rectangular list-of-lists.

*Java trap:* zip(*matrix) transposition trick.

**Answer**

```python
def transpose(matrix):
    return [list(row) for row in zip(*matrix)]
```

---

## 06 — Algorithms in Pythonic style

### Q070. Two-sum indices

*easy*

**Question**

two_sum(nums, target) -> tuple of two indices (i<j) or None.

*Java trap:* HashMap one-pass; dict is the Python HashMap.

**Answer**

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        need = target - n
        if need in seen:
            return seen[need], i
        seen[n] = i
    return None
```

---

### Q071. Max sum subarray of size k

*easy*

**Question**

max_sum_k(xs, k) maximum sum of any contiguous subarray of length k. Assume len>=k>=1.

*Java trap:* Classic sliding window — show O(n) not O(nk).

**Answer**

```python
def max_sum_k(xs, k):
    window = sum(xs[:k])
    best = window
    for i in range(k, len(xs)):
        window += xs[i] - xs[i - k]
        if window > best:
            best = window
    return best
```

---

### Q072. Prefix sums range query

*easy*

**Question**

class RangeSum(xs) with .sum(i, j) inclusive in O(1).

*Java trap:* Prefetch prefix array; inclusive indices.

**Answer**

```python
class RangeSum:
    def __init__(self, xs):
        self.pref = [0]
        for x in xs:
            self.pref.append(self.pref[-1] + x)

    def sum(self, i, j):
        return self.pref[j + 1] - self.pref[i]
```

---

### Q073. BFS shortest path length

*medium*

**Question**

shortest(graph, start, goal) unweighted adjacency dict → fewest edges or -1.

*Java trap:* Queue + visited; use collections.deque.

**Answer**

```python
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
```

---

### Q074. Topological sort Kahn

*medium*

**Question**

topo(nodes, edges) -> list order or None if cycle. edges list of (u,v) meaning u→v.

*Java trap:* Kahn's algorithm with indegree + deque.

**Answer**

```python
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
```

---

### Q075. Union-Find / Disjoint Set

*medium*

**Question**

DSU class with find/union/connected. union returns False if already connected.

*Java trap:* Path compression + union by rank — say it out loud.

**Answer**

```python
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
```

---

### Q076. Bisect leftmost boundary

*medium*

**Question**

first_true(lo, hi, pred) find smallest x in [lo, hi) where pred(x) is True, else hi.

*Java trap:* Lower bound; bisect_left or hand-rolled.

**Answer**

```python
def first_true(lo, hi, pred):
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

---

### Q077. LRU cache implementation

*hard*

**Question**

LRUCache(capacity) with get/put. get misses return -1. Evict least recently used.

*Java trap:* LinkedHashMap; Python OrderedDict move_to_end or dict + order.

**Answer**

```python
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
```

---

### Q078. Merge intervals

*medium*

**Question**

merge_intervals(intervals) list of [start,end] → merged sorted.

*Java trap:* Sort then sweep — staple interview.

**Answer**

```python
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
```

---

### Q079. Trie insert/search/startswith

*medium*

**Question**

Trie with insert/search/starts_with.

*Java trap:* Nested dicts beat class-heavy Java tries in interviews.

**Answer**

```python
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
```

---

### Q080. Dijkstra with heapq

*hard*

**Question**

dijkstra(graph, start) weighted adj dict node->{nbr:w} → dist dict.

*Java trap:* PriorityQueue + dist map; heapq with (dist, node).

**Answer**

```python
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
```

---

### Q081. Serialize / deserialize binary tree

*hard*

**Question**

Node(val, left=None, right=None).
serialize(root)->str and deserialize(s)->root. Round-trip must work.
Use '#' for null and commas.

*Java trap:* LeetCode-style; use None markers and BFS or preorder.

**Answer**

```python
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
```

---

### Q082. Kadane max subarray

*easy*

**Question**

max_subarray(nums) non-empty → maximum contiguous sum.

*Java trap:* Classic DP; keep it tight.

**Answer**

```python
def max_subarray(nums):
    best = cur = nums[0]
    for n in nums[1:]:
        cur = max(n, cur + n)
        best = max(best, cur)
    return best
```

---

### Q083. XOR single number

*easy*

**Question**

single_number(nums) every element appears twice except one.

*Java trap:* Bit tricks transfer 1:1 — still ask XOR identity.

**Answer**

```python
from functools import reduce
import operator

def single_number(nums):
    return reduce(operator.xor, nums, 0)
```

---

### Q084. Coin change fewest coins

*medium*

**Question**

coin_change(coins, amount) fewest coins or -1.

*Java trap:* Bottom-up DP array; use math.inf.

**Answer**

```python
def coin_change(coins, amount):
    INF = amount + 1
    dp = [0] + [INF] * amount
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x:
                dp[x] = min(dp[x], dp[x - c] + 1)
    return -1 if dp[amount] == INF else dp[amount]
```

---

## 07 — Concurrency & asyncio

### Q085. Thread-safe counter

*medium*

**Question**

SafeCounter with .inc() and .value using a Lock.

*Java trap:* synchronized / AtomicInteger; threading.Lock.

**Answer**

```python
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
```

---

### Q086. Producer-consumer with Queue

*medium*

**Question**

run_pipeline(items, workers, handler) fans out items via Queue,
workers call handler(item), return list of results in completion-agnostic
sorted order by item for determinism. Use queue.Queue and threads.

*Java trap:* BlockingQueue; queue.Queue is the stdlib answer.

**Answer**

```python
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
```

---

### Q087. ThreadPoolExecutor map

*easy*

**Question**

parallel_square(xs) using ThreadPoolExecutor.map → list of squares.

*Java trap:* ExecutorService; concurrent.futures is the modern API.

**Answer**

```python
from concurrent.futures import ThreadPoolExecutor

def parallel_square(xs):
    with ThreadPoolExecutor(max_workers=4) as ex:
        return list(ex.map(lambda x: x * x, xs))
```

---

### Q088. asyncio.gather fan-out

*medium*

**Question**

async def parallel_fetch(ids, fetch_coro) -> list results in same order.
fetch_coro(id) is an async callable. Use asyncio.gather.

*Java trap:* CompletableFuture.allOf; asyncio.gather.

**Answer**

```python
import asyncio

async def parallel_fetch(ids, fetch_coro):
    return list(await asyncio.gather(*(fetch_coro(i) for i in ids)))
```

---

### Q089. asyncio timeout wrapper

*medium*

**Question**

async with_timeout(coro, seconds) returns result or raises TimeoutError.

*Java trap:* orTimeout; asyncio.wait_for / timeout context.

**Answer**

```python
import asyncio

async def with_timeout(coro, seconds):
    return await asyncio.wait_for(coro, timeout=seconds)
```

---

### Q090. Semaphore rate limit

*medium*

**Question**

async map_limited(xs, coro_fn, limit) runs at most limit tasks at once,
preserves order of results.

*Java trap:* Limit concurrency for outbound API calls.

**Answer**

```python
import asyncio

async def map_limited(xs, coro_fn, limit):
    sem = asyncio.Semaphore(limit)
    async def run(x):
        async with sem:
            return await coro_fn(x)
    return list(await asyncio.gather(*(run(x) for x in xs)))
```

---

### Q091. asyncio.Queue workers

*hard*

**Question**

async process(items, worker_count, handler) — handler is async,
return list of handler results sorted. Use asyncio.Queue.

*Java trap:* Async worker pool draining a queue until sentinel/join.

**Answer**

```python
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
```

---

### Q092. Process pool for CPU work

*medium*

**Question**

cpu_map(xs) squares via ProcessPoolExecutor. Explain GIL in comment.

*Java trap:* GIL: threads won't help CPU-bound pure Python — use processes.

**Answer**

```python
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
```

---

### Q093. threading.Event handoff

*easy*

**Question**

handoff(prepare, consume): start a thread that waits on Event until
prepare() returns a value, sets it into a box, then Event.set();
main thread... actually: prepare runs in worker after wait? Simpler:
run_after_signal(fn): returns (start_fn, thread_getter) —
Too messy. Instead:
wait_for_flag(work) starts a daemon thread that blocks on Event until
you call the returned release() function; work() then runs; return result via shared box.
API: starter = Gate(); thread runs starter.wait_then(work); later starter.go(); join get result.

*Java trap:* CountDownLatch-ish; Event.set/wait.

**Answer**

```python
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
```

---

### Q094. TaskGroup structured concurrency

*medium*

**Question**

async gather_tg(coros) runs coroutines in asyncio.TaskGroup and returns
list of results in input order. If TaskGroup unavailable, fall back to gather.

*Java trap:* Structured concurrency — TaskGroup cancels siblings on failure (3.11+).

**Answer**

```python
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
```

---

### Q095. RLock reentrancy

*easy*

**Question**

class Bank: withdraw uses helper that also needs the lock.
Implement transfer-safe balance with RLock; method .withdraw(n) and internal
._apply(n) both take the lock.

*Java trap:* ReentrantLock; threading.RLock allows same-thread reentry.

**Answer**

```python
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
```

---

### Q096. Choose pool: IO vs CPU

*easy*

**Question**

choose_pool(kind) where kind is 'io' or 'cpu' → 'thread' or 'process'.

*Java trap:* Interview oral → code: return 'thread'|'process' for workload type.

**Answer**

```python
def choose_pool(kind):
    if kind == 'io':
        return 'thread'
    if kind == 'cpu':
        return 'process'
    raise ValueError(kind)
```

---

## 08 — Backend muscle

### Q097. Exponential backoff schedule

*easy*

**Question**

backoff_schedule(retries, base=0.1, factor=2) -> list of sleeps length retries.

*Java trap:* Resilience4j; generate sleep schedule.

**Answer**

```python
def backoff_schedule(retries, base=0.1, factor=2):
    return [base * (factor ** i) for i in range(retries)]
```

---

### Q098. Token bucket rate limiter

*hard*

**Question**

TokenBucket(rate, capacity) with allow(tokens=1) -> bool.
Use time.monotonic. Refill continuously based on elapsed time.

*Java trap:* Rate limiting algorithm every backend interview loves.

**Answer**

```python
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
```

---

### Q099. Circuit breaker

*hard*

**Question**

CircuitBreaker(fail_max, reset_timeout) wraps calls:
  call(fn, *args, **kwargs)
After fail_max consecutive failures, open and reject with CircuitOpenError
until reset_timeout seconds, then allow one trial (half-open).

*Java trap:* Closed/Open/Half-Open states — implement a minimal version.

**Answer**

```python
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
```

---

### Q100. Cursor pagination iterator

*medium*

**Question**

iterate_pages(fetch_page) where fetch_page(cursor) -> (items:list, next_cursor|None)
First cursor is None. Yield items one by one.

*Java trap:* Lazy page fetching — generator over API pages.

**Answer**

```python
def iterate_pages(fetch_page):
    cursor = None
    while True:
        items, cursor = fetch_page(cursor)
        yield from items
        if cursor is None:
            return
```

---

### Q101. Onion middleware chain

*medium*

**Question**

apply_middleware(handler, middlewares):
each middleware is (request, call_next) -> response.
First middleware is outermost. Return final response function(request).

*Java trap:* Servlet filters / Express middleware — compose onion.

**Answer**

```python
def apply_middleware(handler, middlewares):
    call = handler
    for mw in reversed(middlewares):
        next_call = call
        def call(request, mw=mw, next_call=next_call):
            return mw(request, next_call)
    return call
```

---

### Q102. Idempotency key store

*medium*

**Question**

IdempotencyStore: begin(key) -> 'new'|'inflight'|'done'
complete(key, result); get(key)->result; fail(key) clears inflight.

*Java trap:* Payment APIs — store response by Idempotency-Key.

**Answer**

```python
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
```

---

### Q103. Env config with coercion

*easy*

**Question**

get_env(name, default=None, type_=str) reads os.environ.
type_ in {str,int,float,bool}. bool accepts true/false/1/0 case-insensitive.
Missing → default; if default is None and missing → KeyError.

*Java trap:* @Value / Typesafe config — parse env with defaults.

**Answer**

```python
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
```

---

### Q104. Structured log line

*easy*

**Question**

log_json(level, msg, **fields) returns a dict suitable for json.dumps with keys level,msg + fields.

*Java trap:* JSON logs for backends — stable key order optional.

**Answer**

```python
def log_json(level, msg, **fields):
    return {'level': level, 'msg': msg, **fields}
```

---

### Q105. JSONL stream reader

*medium*

**Question**

read_jsonl(text) yields dicts per non-empty line.

*Java trap:* Line-delimited JSON — memory-safe streaming parse.

**Answer**

```python
import json

def read_jsonl(text):
    for line in text.splitlines():
        line = line.strip()
        if line:
            yield json.loads(line)
```

---

### Q106. Tiny DI container

*medium*

**Question**

Container with register(name, factory) and resolve(name) caching instance.

*Java trap:* Spring-lite: register factory by name, resolve once (singleton).

**Answer**

```python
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
```

---

### Q107. ETag conditional GET helper

*easy*

**Question**

respond(body, request_etag=None) -> (status, etag, body_or_none)
etag is sha256 hex of body utf-8. If request_etag matches → 304 and body None.
Else 200 with body.

*Java trap:* HTTP caching semantics — 304 vs body.

**Answer**

```python
import hashlib

def respond(body, request_etag=None):
    etag = hashlib.sha256(body.encode('utf-8')).hexdigest()
    if request_etag is not None and request_etag == etag:
        return 304, etag, None
    return 200, etag, body
```

---

### Q108. Hand-rolled schema validation

*medium*

**Question**

validate(payload, schema) where schema maps field -> type (or (type, required bool)).
Default required True. Return cleaned dict or raise ValueError with message.

*Java trap:* Bean Validation / Pydantic mental model without the library.

**Answer**

```python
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
```

---

### Q109. URL build with query

*easy*

**Question**

build_url(base, path, query:dict) joins and encodes query. No trailing ? if empty.

*Java trap:* UriBuilder; urllib.parse.urlencode.

**Answer**

```python
from urllib.parse import urlencode

def build_url(base, path, query=None):
    base = base.rstrip('/')
    path = '/' + path.lstrip('/')
    url = base + path
    if query:
        url += '?' + urlencode(query, doseq=True)
    return url
```

---

### Q110. Chunked byte upload iterator

*easy*

**Question**

read_chunks(data: bytes, size) yields chunks of at most size.

*Java trap:* Stream file in chunks for uploads.

**Answer**

```python
def read_chunks(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]
```

---

### Q111. HMAC request signature

*medium*

**Question**

sign(secret, message) -> hex digest sha256.
verify(secret, message, signature) -> bool using compare_digest.

*Java trap:* API signing; hmac.compare_digest for safety.

**Answer**

```python
import hmac
import hashlib

def sign(secret, message):
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()

def verify(secret, message, signature):
    expected = sign(secret, message)
    return hmac.compare_digest(expected, signature)
```

---

## 09 — AI engineer Python

### Q112. Batch prompts for embedding API

*easy*

**Question**

batch_texts(texts, n) yield lists size <= n.

*Java trap:* Same as batched — AI APIs need batching for throughput.

**Answer**

```python
def batch_texts(texts, n):
    batch = []
    for t in texts:
        batch.append(t)
        if len(batch) == n:
            yield batch
            batch = []
    if batch:
        yield batch
```

---

### Q113. Top-k scored documents

*easy*

**Question**

topk_docs(docs, k) docs are (id, score) → k ids by score desc.

*Java trap:* Retrieval ranking — heapq.nlargest with key.

**Answer**

```python
import heapq

def topk_docs(docs, k):
    return [doc_id for doc_id, _ in heapq.nlargest(k, docs, key=lambda x: x[1])]
```

---

### Q114. Cosine similarity pure Python

*medium*

**Question**

cosine(a, b) for equal-length vectors. Empty → 0.0. Guard zero norms.

*Java trap:* Know the formula without numpy; mention vectorization later.

**Answer**

```python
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
```

---

### Q115. Numerically stable softmax

*medium*

**Question**

softmax(xs) -> list of floats summing ~1.

*Java trap:* Subtract max before exp — classic ML numerical hygiene.

**Answer**

```python
import math

def softmax(xs):
    m = max(xs)
    exps = [math.exp(x - m) for x in xs]
    s = sum(exps)
    return [e / s for e in exps]
```

---

### Q116. Overlap document chunking

*medium*

**Question**

chunk_text(text, size, overlap) splits on character boundaries.
Windows advance by size-overlap. Reject overlap >= size.

*Java trap:* RAG chunking with overlap — interview staple for AI eng.

**Answer**

```python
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
```

---

### Q117. Simple BPE-ish vocab encode

*medium*

**Question**

build_vocab(texts, min_freq=1) -> dict token->id (sorted tokens, id from 1; 0 reserved unk).
encode(text, vocab) -> list ids whitespace tokens.

*Java trap:* Token ids — build vocab from corpus, encode unknown as <unk>.

**Answer**

```python
from collections import Counter

def build_vocab(texts, min_freq=1):
    counts = Counter()
    for t in texts:
        counts.update(t.split())
    tokens = sorted(tok for tok, c in counts.items() if c >= min_freq)
    return {tok: i for i, tok in enumerate(tokens, start=1)}

def encode(text, vocab):
    return [vocab.get(tok, 0) for tok in text.split()]
```

---

### Q118. SSE token stream assembler

*medium*

**Question**

assemble(deltas) where each delta is a string chunk → final text.

*Java trap:* LLM streaming — assemble deltas into final string.

**Answer**

```python
def assemble(deltas):
    return ''.join(deltas)
```

---

### Q119. Safe prompt template

*easy*

**Question**

render(template, **vars) uses str.format_map.
Provide format_map that leaves missing keys as '{key}'.

*Java trap:* str.format with escaped braces for JSON examples.

**Answer**

```python
class _Safe(dict):
    def __missing__(self, key):
        return '{' + key + '}'

def render(template, **vars):
    return template.format_map(_Safe(**vars))
```

---

### Q120. Tiny eval harness

*medium*

**Question**

evaluate(cases, predict) cases: list of (input, expected).
predict(input)->output. Return dict accuracy, total, correct.

*Java trap:* AI eng interviews: accuracy over cases with predicate.

**Answer**

```python
def evaluate(cases, predict):
    correct = sum(1 for x, y in cases if predict(x) == y)
    total = len(cases)
    return {'correct': correct, 'total': total, 'accuracy': correct / total if total else 0.0}
```

---

### Q121. Rate-limited LLM client stub

*medium*

**Question**

RateLimitedClient(limiter, call_fn): .ask(prompt) waits until limiter.allow()
then returns call_fn(prompt). limiter has allow()->bool; busy-wait with
time.sleep(0.001) until allowed (ok for exercise).

*Java trap:* Combine token bucket with call wrapper.

**Answer**

```python
import time

class RateLimitedClient:
    def __init__(self, limiter, call_fn):
        self.limiter = limiter
        self.call_fn = call_fn

    def ask(self, prompt):
        while not self.limiter.allow():
            time.sleep(0.001)
        return self.call_fn(prompt)
```

---

### Q122. Embedding table lookup

*easy*

**Question**

mean_pool(table, token_ids) average vectors; unknown id → skip; all missing → zeros dim from any table value or [].

*Java trap:* dict of vectors; mean-pool token embeddings.

**Answer**

```python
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
```

---

### Q123. Scaled dot-product scores

*hard*

**Question**

attention(q, ks) q vector, ks list of key vectors (same dim).
Return softmax over [dot(q,k)/sqrt(dim) for k in ks].

*Java trap:* Attention interview whiteboard in pure Python.

**Answer**

```python
import math

def attention(q, ks):
    dim = len(q)
    scale = math.sqrt(dim)
    scores = [sum(a * b for a, b in zip(q, k)) / scale for k in ks]
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    s = sum(exps)
    return [e / s for e in exps]
```

---

## 10 — Typing, packaging, tests

### Q124. Generic Stack with TypeVar

*medium*

**Question**

Generic Stack[T] with push/pop/peek. pop on empty raises IndexError.

*Java trap:* Java Stack<E>; typing.TypeVar + Generic.

**Answer**

```python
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
```

---

### Q125. typing.overload documentation

*medium*

**Question**

parse(x: str)->int and parse(x: list[str])->list[int] via overload.
Implementation accepts both.

*Java trap:* Method overloads — Python uses @overload stubs + one impl.

**Answer**

```python
from typing import overload, List, Union

@overload
def parse(x: str) -> int: ...
@overload
def parse(x: list) -> list: ...

def parse(x: Union[str, list]):
    if isinstance(x, str):
        return int(x)
    return [int(i) for i in x]
```

---

### Q126. TypedDict payload

*easy*

**Question**

define UserDict TypedDict with id:int, name:str, active:bool optional total=False for active only — use inheritance or Required.

*Java trap:* DTOs without classes — TypedDict.

**Answer**

```python
from typing import TypedDict, Required

class UserDict(TypedDict, total=False):
    id: Required[int]
    name: Required[str]
    active: bool

def make_user(id, name, active=True) -> UserDict:
    return {'id': id, 'name': name, 'active': active}
```

---

### Q127. Parametrize cases builder

*easy*

**Question**

cases_for_square() returns [(0,0),(2,4),(-3,9)] for a square function test table.

*Java trap:* JUnitParameterized; build list of (input, expected) tuples.

**Answer**

```python
def cases_for_square():
    return [(0, 0), (2, 4), (-3, 9)]
```

---

### Q128. dataclass slots=True

*easy*

**Question**

Item dataclass with sku:str, qty:int, slots=True, frozen=True.

*Java trap:* Frozen + slots record.

**Answer**

```python
from dataclasses import dataclass

@dataclass(slots=True, frozen=True)
class Item:
    sku: str
    qty: int
```

---

### Q129. __main__ argv parse

*easy*

**Question**

parse_args(argv) where argv like ['prog','--name','Ada'] → {'name':'Ada'}. Only --name supported.

*Java trap:* public static void main; Python __name__ == '__main__'.

**Answer**

```python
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
```

---

### Q130. Atomic file write

*medium*

**Question**

atomic_write(path, text) write via temp file in same dir then os.replace.

*Java trap:* Write temp then replace — crash-safe config writes.

**Answer**

```python
import os
from pathlib import Path

def atomic_write(path, text):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    os.replace(tmp, path)
```

---

### Q131. nullcontext optional resource

*easy*

**Question**

maybe_open(path_or_none) returns context manager yielding file or None.

*Java trap:* Optional AutoCloseable; contextlib.nullcontext.

**Answer**

```python
from contextlib import nullcontext

def maybe_open(path_or_none):
    if path_or_none is None:
        return nullcontext(None)
    return open(path_or_none, 'r', encoding='utf-8')
```

---

### Q132. Exception notes / chaining

*medium*

**Question**

wrap_failure(fn) calls fn(); on exception raise RuntimeError('wrap') from e
and if add_note exists, add note 'failed in wrap_failure'.

*Java trap:* Suppressed/causes; Python raise X from Y and add_note (3.11).

**Answer**

```python
def wrap_failure(fn):
    try:
        return fn()
    except Exception as e:
        err = RuntimeError('wrap')
        if hasattr(err, 'add_note'):
            err.add_note('failed in wrap_failure')
        raise err from e
```

---

### Q133. runtime_checkable Protocol

*medium*

**Question**

SupportsClose Protocol with close(). closer(obj) calls close if isinstance
via Protocol, else no-op. Mark runtime_checkable.

*Java trap:* instanceof interface; @runtime_checkable Protocol.

**Answer**

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None: ...

def closer(obj):
    if isinstance(obj, SupportsClose):
        obj.close()
```

---
