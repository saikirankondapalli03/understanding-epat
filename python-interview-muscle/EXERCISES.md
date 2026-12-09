# Python Interview Muscle — 133 Exercises & Solutions

For Java engineers (12+ years) pivoting to **Python backend** and **AI engineer** interviews.

No tutorial rot. Each drill has a **Java trap**, a short prompt, and an idiomatic solution.
Prefer writing the answer yourself first; solutions are right below each prompt so you can check fast.

## How to use

1. Read the Java trap.
2. Solve without peeking (15 minutes max struggle).
3. Compare to the solution — note the *idiom*, not just correctness.
4. Say out loud: *In Java I would… / In Python I…*

Optional runnable stubs live in `stubs/` if you want a file to edit:

```bash
cd python-interview-muscle
python3 -m muscle show 42
python3 -m muscle reveal 42
python3 -m muscle check --solutions   # 133/133
```

## Tracks

| Track | Count | Focus |
|-------|------:|-------|
| 01 — Java → Python rewiring | 15 | see section below |
| 02 — Data model & dunders | 12 | see section below |
| 03 — Iterators, generators, itertools | 15 | see section below |
| 04 — Functions, closures, decorators | 12 | see section below |
| 05 — Collections mastery | 15 | see section below |
| 06 — Algorithms in Pythonic style | 15 | see section below |
| 07 — Concurrency & asyncio | 12 | see section below |
| 08 — Backend muscle | 15 | see section below |
| 09 — AI engineer Python | 12 | see section below |
| 10 — Typing, packaging, tests | 10 | see section below |

---

## 01 — Java → Python rewiring

### 001. Tuple swap without temp

**Difficulty:** easy · **Slug:** `tuple-swap`

**Java trap:** Java needs a temp variable or array swap helper.

**Prompt**

Return (b, a) using tuple unpacking. No temp variable, no list.

<details>
<summary>Solution</summary>

```python
def swap(a, b):
    return b, a
```

</details>

### 002. Star-unpack head / rest / tail

**Difficulty:** easy · **Slug:** `unpack-rest`

**Java trap:** Java arrays force manual index math; Python unpacks.

**Prompt**

Given a non-empty sequence, return (first, middle_list, last).
middle_list is everything between first and last (possibly empty).
For a single-element sequence, treat first==last and middle=[].
Actually: require len >= 2. For len==1, raise ValueError.

<details>
<summary>Solution</summary>

```python
def head_rest_tail(xs):
    if len(xs) < 2:
        raise ValueError('need at least 2 elements')
    first, *middle, last = xs
    return first, middle, last
```

</details>

### 003. Filter by Python truthiness

**Difficulty:** easy · **Slug:** `truthiness-filter`

**Java trap:** Java has no single truthiness; empty list/0/'' are falsey in Python.

**Prompt**

Return a new list keeping only truthy values (use bool protocol, not `is True`).

<details>
<summary>Solution</summary>

```python
def keep_truthy(xs):
    return [x for x in xs if x]
```

</details>

### 004. EAFP parse ints from mixed list

**Difficulty:** easy · **Slug:** `eafp-parse-int`

**Java trap:** Java LBYL with instanceof; Python prefers try/except (EAFP).

**Prompt**

Given a list of mixed objects, return a list of ints successfully parsed
via int(x). Skip values that raise ValueError or TypeError. Do not
pre-check types — use EAFP.

<details>
<summary>Solution</summary>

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

</details>

### 005. Rotate list with slicing

**Difficulty:** easy · **Slug:** `slice-rotate`

**Java trap:** Java Collections.rotate or manual loops; Python slicing is O(n) and clear.

**Prompt**

Rotate list xs left by k positions (k may be > len or negative).
Return a new list. Empty list → empty list.

<details>
<summary>Solution</summary>

```python
def rotate_left(xs, k):
    n = len(xs)
    if n == 0:
        return []
    k %= n
    return xs[k:] + xs[:k]
```

</details>

### 006. Nested dict get without KeyError

**Difficulty:** easy · **Slug:** `dict-get-default`

**Java trap:** Java Map.get returns null; chaining NPEs. Use .get with defaults.

**Prompt**

Return data['user']['profile']['name'] if the path exists, else default.
Do not use try/except. Do not use pandas.

<details>
<summary>Solution</summary>

```python
def nested_name(data, default='anonymous'):
    return data.get('user', {}).get('profile', {}).get('name', default)
```

</details>

### 007. Index-aware transform with enumerate

**Difficulty:** easy · **Slug:** `enumerate-pairs`

**Java trap:** Java indexed for-loop; Python uses enumerate.

**Prompt**

Return list of strings f'{i}:{value}' for each item, i starting at start.

<details>
<summary>Solution</summary>

```python
def label_items(xs, start=0):
    return [f'{i}:{v}' for i, v in enumerate(xs, start=start)]
```

</details>

### 008. Zip dict from parallel lists (strict)

**Difficulty:** easy · **Slug:** `zip-strict`

**Java trap:** Java needs a loop and length check; zip(strict=True) is the Python 3.10+ idiom.

**Prompt**

Build a dict from keys and values. If lengths differ, raise ValueError.
Use zip(strict=True) if available; otherwise emulate.

<details>
<summary>Solution</summary>

```python
def dict_from_parallel(keys, values):
    try:
        return dict(zip(keys, values, strict=True))
    except TypeError:
        if len(keys) != len(values):
            raise ValueError('length mismatch')
        return dict(zip(keys, values))
```

</details>

### 009. Identity vs equality helper

**Difficulty:** easy · **Slug:** `is-vs-eq`

**Java trap:** Java == is reference for objects; equals() for value. Python == is value, is is identity.

**Prompt**

Return a tuple (equal, identical) for a and b comparing with == and is.

<details>
<summary>Solution</summary>

```python
def compare_pair(a, b):
    return (a == b, a is b)
```

</details>

### 010. Walrus operator chunk loop

**Difficulty:** medium · **Slug:** `walrus-chunk-read`

**Java trap:** Java while((n=read())!=-1); Python 3.8+ walrus does the same cleanly.

**Prompt**

Given a callable read_chunk() that returns a list of items or [] when done,
collect all items into one list. Use the walrus operator in a while loop.
Do not call read_chunk more than necessary.

<details>
<summary>Solution</summary>

```python
def drain_chunks(read_chunk):
    out = []
    while chunk := read_chunk():
        out.extend(chunk)
    return out
```

</details>

### 011. with-statement temp file pattern

**Difficulty:** medium · **Slug:** `context-temp-file`

**Java trap:** Java try-with-resources; Python `with` is the same idea — always show it.

**Prompt**

Write text to path using a with-open context manager (utf-8), then read it
back and return the content. Truncate/overwrite if exists.

<details>
<summary>Solution</summary>

```python
def write_and_read(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
```

</details>

### 012. Debug f-string self-documenting

**Difficulty:** easy · **Slug:** `fstring-debug`

**Java trap:** Java string concat / SLF4J; Python 3.8 f'{x=}' is interview candy when used tastefully.

**Prompt**

Given name and score, return a debug string exactly like:
name='Ada' score=99
using self-documenting f-string syntax (no manual labels beyond the vars).

<details>
<summary>Solution</summary>

```python
def debug_score(name, score):
    return f'{name=} {score=}'
```

</details>

### 013. Structural pattern match on status

**Difficulty:** medium · **Slug:** `match-http`

**Java trap:** Java switch expressions; Python 3.10 match/case with guards.

**Prompt**

Classify HTTP status code:
  1xx -> 'informational'
  2xx -> 'success'
  3xx -> 'redirect'
  4xx -> 'client_error'
  5xx -> 'server_error'
  else -> 'invalid'
Use match/case (not a chain of ifs).

<details>
<summary>Solution</summary>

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

</details>

### 014. Kwargs overlay on defaults

**Difficulty:** easy · **Slug:** `kwargs-merge-config`

**Java trap:** Java Builder pattern; Python dict merge | or {**a, **b}.

**Prompt**

Merge defaults and overrides (overrides win). Return a new dict.
Neither input should be mutated.

<details>
<summary>Solution</summary>

```python
def merge_config(defaults, overrides):
    return {**defaults, **overrides}
```

</details>

### 015. Pathlib collect suffixes

**Difficulty:** medium · **Slug:** `pathlib-suffix-walk`

**Java trap:** Java NIO Files.walk; Python pathlib is the modern answer.

**Prompt**

Recursively find all files under root with the given suffix (e.g. '.py').
Return sorted paths as strings. Use pathlib.

<details>
<summary>Solution</summary>

```python
from pathlib import Path

def find_by_suffix(root, suffix):
    root = Path(root)
    return sorted(str(p) for p in root.rglob(f'*{suffix}') if p.is_file())
```

</details>

## 02 — Data model & dunders

### 016. Point with __repr__ and __str__

**Difficulty:** easy · **Slug:** `repr-vs-str`

**Java trap:** Java toString serves both; Python splits debug (__repr__) vs human (__str__).

**Prompt**

Implement class Point(x, y) with:
  str(p) -> '(x, y)'
  repr(p) -> 'Point(x, y)' with values.

<details>
<summary>Solution</summary>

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

</details>

### 017. Equality + hash for value object

**Difficulty:** medium · **Slug:** `eq-hash-frozen`

**Java trap:** Java equals/hashCode contract; same in Python — mutable hashed objects are a footgun.

**Prompt**

Implement immutable UserId(value: str) usable as dict keys.
Equal when value equal. Raise TypeError if value is not str.

<details>
<summary>Solution</summary>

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

</details>

### 018. Ordered dataclass

**Difficulty:** easy · **Slug:** `dataclass-order`

**Java trap:** Java record + Comparable; Python dataclass(order=True).

**Prompt**

Create a dataclass Version(major, minor, patch) that sorts naturally
and is frozen. Field order defines comparison.

<details>
<summary>Solution</summary>

```python
from dataclasses import dataclass

@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int
```

</details>

### 019. Sequence protocol Vector

**Difficulty:** medium · **Slug:** `getitem-vector`

**Java trap:** Java List interface; Python __len__ + __getitem__ enables iteration/slicing.

**Prompt**

Vector wrapping a list of numbers. Support len(), indexing, and slicing
(slicing returns a new Vector). Iteration should work automatically.

<details>
<summary>Solution</summary>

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

</details>

### 020. Context manager timer

**Difficulty:** medium · **Slug:** `context-timer`

**Java trap:** Java AutoCloseable; Python __enter__/__exit__ or contextlib.

**Prompt**

Timer context manager. On exit, set .elapsed to seconds (float) spent inside.
Use time.perf_counter. Suppress nothing.

<details>
<summary>Solution</summary>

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

</details>

### 021. contextlib.contextmanager generator

**Difficulty:** medium · **Slug:** `contextlib-closing`

**Java trap:** Generator-based resource lifecycle is a Python-specific idiom interviewers love.

**Prompt**

Write @contextmanager function acquired(lock) that acquires lock (call .acquire()),
yields the lock, and always releases in finally.

<details>
<summary>Solution</summary>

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

</details>

### 022. Callable object with __call__

**Difficulty:** easy · **Slug:** `callable-counter`

**Java trap:** Java Function/Supplier interfaces; Python any object can be callable.

**Prompt**

Counter() instance: each call increments and returns the new count.
Start at 0; first call returns 1.

<details>
<summary>Solution</summary>

```python
class CounterCall:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.count
```

</details>

### 023. Validated property

**Difficulty:** medium · **Slug:** `property-validated`

**Java trap:** Java getters/setters; Python @property keeps attribute syntax.

**Prompt**

class Temperature with .celsius property. Setter rejects values below -273.15
with ValueError. Init via Temperature(celsius=...).

<details>
<summary>Solution</summary>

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

</details>

### 024. Typing Protocol for dump()

**Difficulty:** medium · **Slug:** `protocol-dumpable`

**Java trap:** Java interfaces; Python Protocol is structural typing (duck typing + types).

**Prompt**

Define Protocol Dumpable with method dump(self) -> dict.
Implement to_jsonable(obj: Dumpable) -> dict that calls dump().
Also implement User(name) with dump.
(Runtime check optional; focus on Protocol + function.)

<details>
<summary>Solution</summary>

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

</details>

### 025. __slots__ tiny record

**Difficulty:** easy · **Slug:** `slots-memory`

**Java trap:** Java objects have fixed fields; Python __dict__ is flexible but heavier — slots when it matters.

**Prompt**

class Node with __slots__ = ('value', 'next'). Init value, next=None.
Assigning an unknown attribute must raise AttributeError.

<details>
<summary>Solution</summary>

```python
class Node:
    __slots__ = ('value', 'next')

    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

</details>

### 026. Simple data descriptor

**Difficulty:** hard · **Slug:** `descriptor-logged-attr`

**Java trap:** Rare in Java; descriptors power @property and ORMs — senior signal if you know them.

**Prompt**

LoggedAttr descriptor: stores per-instance value under a private name.
On set, append (name, value) to instance._log list (create if missing).
On get, return stored value or default if unset.
class Demo: x = LoggedAttr('x', default=0)

<details>
<summary>Solution</summary>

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

</details>

### 027. ABC repository interface

**Difficulty:** medium · **Slug:** `abc-repository`

**Java trap:** Java abstract class/interface; Python abc.ABC + @abstractmethod.

**Prompt**

Abstract Repository with abstract get(id) and save(entity).
InMemoryRepo implements with a dict. save uses entity.id as key.

<details>
<summary>Solution</summary>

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

</details>

## 03 — Iterators, generators, itertools

### 028. Countdown generator

**Difficulty:** easy · **Slug:** `gen-countdown`

**Java trap:** Java Iterator/Stream; Python yield is lighter and stateful.

**Prompt**

Yield n, n-1, ... 1. If n<=0, yield nothing.

<details>
<summary>Solution</summary>

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1
```

</details>

### 029. Generators are single-pass

**Difficulty:** easy · **Slug:** `gen-exhaust-once`

**Java trap:** Java Streams also single-pass; candidates forget and 'reuse' a generator.

**Prompt**

Implement sum_twice(iterable) that tries to sum an iterable twice and returns
(first_sum, second_sum). This demonstrates generators exhaust.

<details>
<summary>Solution</summary>

```python
def sum_twice(iterable):
    # sum() calls iter() each time — lists re-iterate; generators stay exhausted.
    first = sum(iterable)
    second = sum(iterable)
    return first, second
```

</details>

### 030. yield from flatten one level

**Difficulty:** easy · **Slug:** `yield-from-flatten`

**Java trap:** Java flatMap; Python yield from delegates iteration.

**Prompt**

Flatten one level: flatten([[1,2],[3],[],[4,5]]) -> 1..5 as generator.

<details>
<summary>Solution</summary>

```python
def flatten(list_of_lists):
    for xs in list_of_lists:
        yield from xs
```

</details>

### 031. Sliding window iterator

**Difficulty:** medium · **Slug:** `sliding-window`

**Java trap:** Common ML/backend batching cousin; use collections.deque.

**Prompt**

Yield tuples of size size over xs. If len(xs) < size, yield nothing.

<details>
<summary>Solution</summary>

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

</details>

### 032. Batch iterable into lists of n

**Difficulty:** medium · **Slug:** `batched-iter`

**Java trap:** Guava Lists.partition; Python 3.12 itertools.batched — implement yourself.

**Prompt**

Yield lists of at most n items from iterable. Last batch may be smaller.
n must be >= 1.

<details>
<summary>Solution</summary>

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

</details>

### 033. groupby runs of consecutive keys

**Difficulty:** medium · **Slug:** `itertools-groupby-words`

**Java trap:** groupby only groups *consecutive* keys — classic interview trap.

**Prompt**

Given a pre-sorted list of (key, value), return dict key -> list of values
using itertools.groupby.

<details>
<summary>Solution</summary>

```python
from itertools import groupby
from operator import itemgetter

def group_sorted(pairs):
    out = {}
    for key, group in groupby(pairs, key=itemgetter(0)):
        out[key] = [v for _, v in group]
    return out
```

</details>

### 034. Pagination with islice

**Difficulty:** easy · **Slug:** `islice-page`

**Java trap:** Stream.skip/limit; itertools.islice is the stdlib tool.

**Prompt**

Return page (0-based) of size page_size from xs as a list.

<details>
<summary>Solution</summary>

```python
from itertools import islice

def page(xs, page_size, page_idx):
    start = page_idx * page_size
    return list(islice(xs, start, start + page_size))
```

</details>

### 035. tee for dual pass

**Difficulty:** medium · **Slug:** `tee-branch`

**Java trap:** Need two passes over a one-shot iterator without list() — itertools.tee.

**Prompt**

Given a one-shot iterable of numbers, return (count, total) without
converting the whole thing to a list first. Use itertools.tee.

<details>
<summary>Solution</summary>

```python
from itertools import tee

def count_and_sum(iterable):
    a, b = tee(iterable)
    return sum(1 for _ in a), sum(b)
```

</details>

### 036. Running balance with accumulate

**Difficulty:** easy · **Slug:** `accumulate-running`

**Java trap:** Manual loop is fine; accumulate shows stdlib fluency.

**Prompt**

Given deltas starting from 0, return list of running balances via itertools.accumulate.

<details>
<summary>Solution</summary>

```python
from itertools import accumulate

def running_balance(deltas):
    return list(accumulate(deltas))
```

</details>

### 037. Unique ever-seen lazy

**Difficulty:** medium · **Slug:** `unique-everseen`

**Java trap:** LinkedHashSet; Python generator + set for lazy unique.

**Prompt**

Yield unique items preserving first-seen order (lazy).

<details>
<summary>Solution</summary>

```python
def unique_everseen(iterable):
    seen = set()
    for item in iterable:
        if item not in seen:
            seen.add(item)
            yield item
```

</details>

### 038. Round-robin merge

**Difficulty:** hard · **Slug:** `roundrobin`

**Java trap:** Fair scheduling across iterators — good concurrency mental model.

**Prompt**

Round-robin yield from multiple iterables until all exhausted.
Skip exhausted ones. roundrobin('ABC', 'D', 'EF') -> A D E B F C

<details>
<summary>Solution</summary>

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

</details>

### 039. Lazy processing pipeline

**Difficulty:** medium · **Slug:** `pipeline-lazy`

**Java trap:** Stream pipeline; keep generators — no intermediate lists.

**Prompt**

pipeline(nums): yield str(n*n) for even n only, lazy.

<details>
<summary>Solution</summary>

```python
def pipeline(nums):
    return (str(n * n) for n in nums if n % 2 == 0)
```

</details>

### 040. Generator .send for running average

**Difficulty:** hard · **Slug:** `send-running-avg`

**Java trap:** Coroutines via send() — niche but shows depth beyond for-loops.

**Prompt**

running_avg() coroutine: prime with next()/__next__, then send numbers.
After each send, yield the arithmetic mean so far. Send None to stop.

<details>
<summary>Solution</summary>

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

</details>

### 041. iter(callable, sentinel)

**Difficulty:** medium · **Slug:** `iter-with-sentinel`

**Java trap:** Two-arg iter is underused and very Pythonic for readers.

**Prompt**

drain_reader(read_fn, sentinel='') collects read_fn() results until sentinel.
Use iter(read_fn, sentinel).

<details>
<summary>Solution</summary>

```python
def drain_reader(read_fn, sentinel=''):
    return list(iter(read_fn, sentinel))
```

</details>

### 042. Pairwise differences

**Difficulty:** easy · **Slug:** `pairwise-diff`

**Java trap:** Implement pairwise (itertools.pairwise in 3.10+).

**Prompt**

Return list of (b-a) for consecutive pairs in xs.

<details>
<summary>Solution</summary>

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

</details>

## 04 — Functions, closures, decorators

### 043. Closure factory

**Difficulty:** easy · **Slug:** `closure-maker`

**Java trap:** Java lambdas capture effectively-final; Python closes over names (late binding!).

**Prompt**

make_multiplier(n) returns a function that multiplies its argument by n.

<details>
<summary>Solution</summary>

```python
def make_multiplier(n):
    def inner(x):
        return x * n
    return inner
```

</details>

### 044. Fix late-binding lambdas

**Difficulty:** medium · **Slug:** `late-binding-trap`

**Java trap:** Classic Python gotcha: lambdas in loop capture variable, not value.

**Prompt**

make_adders(n) should return a list of n functions where funcs[i](x) == x+i.
Fix the late-binding bug (do not use a class).

<details>
<summary>Solution</summary>

```python
def make_adders(n):
    return [lambda x, i=i: x + i for i in range(n)]
```

</details>

### 045. Safe default for accumulating list

**Difficulty:** easy · **Slug:** `mutable-default`

**Java trap:** Mutable default args are shared — deadly interview filter.

**Prompt**

append_item(item, bucket=None) appends to bucket (new list if None) and returns it.

<details>
<summary>Solution</summary>

```python
def append_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

</details>

### 046. Timing decorator with wraps

**Difficulty:** medium · **Slug:** `decorator-time`

**Java trap:** Annotations/AOP; Python decorators + functools.wraps preserve metadata.

**Prompt**

timed(fn) decorator: set fn_wrapper.last_elapsed after each call (perf_counter).
Preserve __name__ via wraps.

<details>
<summary>Solution</summary>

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

</details>

### 047. Parameterized retry decorator

**Difficulty:** medium · **Slug:** `decorator-retry`

**Java trap:** Resilience4j annotations; show decorator factories (decorator with args).

**Prompt**

retry(times, exceptions=(Exception,)) retries the function up to times
on matching exceptions. After final failure, re-raise.

<details>
<summary>Solution</summary>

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

</details>

### 048. lru_cache fibonacci

**Difficulty:** easy · **Slug:** `lru-cache-fib`

**Java trap:** Memoization by hand vs @lru_cache — know both.

**Prompt**

fib(n) with functools.lru_cache. n>=0, fib(0)=0, fib(1)=1.

<details>
<summary>Solution</summary>

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

</details>

### 049. partial for sort key

**Difficulty:** easy · **Slug:** `partial-sort-key`

**Java trap:** Comparator.comparing; functools.partial binds args.

**Prompt**

sort_by_field(rows, field) returns rows sorted by dict field ascending,
using functools.partial or operator.itemgetter (either ok).

<details>
<summary>Solution</summary>

```python
from operator import itemgetter

def sort_by_field(rows, field):
    return sorted(rows, key=itemgetter(field))
```

</details>

### 050. singledispatch serializer

**Difficulty:** medium · **Slug:** `singledispatch-jsonish`

**Java trap:** Visitor / overload; singledispatch is the stdlib multimethod.

**Prompt**

to_jsonish(obj):
  None -> None
  (bool,int,float,str) -> as-is
  list/tuple -> list of to_jsonish
  dict -> {str(k): to_jsonish(v)}
Use functools.singledispatch.

<details>
<summary>Solution</summary>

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

</details>

### 051. Function composition

**Difficulty:** easy · **Slug:** `callback-compose`

**Java trap:** Function.andThen; compose(f,g)(x) == f(g(x)).

**Prompt**

compose(f, g) returns a function that computes f(g(x)).

<details>
<summary>Solution</summary>

```python
def compose(f, g):
    return lambda x: f(g(x))
```

</details>

### 052. map/filter/reduce pipeline

**Difficulty:** easy · **Slug:** `map-filter-reduce`

**Java trap:** Streams map/filter/reduce — know Python equivalents and when list comps win.

**Prompt**

sum_squares_of_odds(xs) via filter/map/sum (or reduce). Odds only, square, sum.

<details>
<summary>Solution</summary>

```python
def sum_squares_of_odds(xs):
    return sum(map(lambda x: x * x, filter(lambda x: x % 2 == 1, xs)))
```

</details>

### 053. Count calls decorator

**Difficulty:** easy · **Slug:** `decorator-count-calls`

**Java trap:** Simple decorator state on wrapper attributes.

**Prompt**

count_calls(fn) adds .calls attribute starting at 0, increments each invocation.

<details>
<summary>Solution</summary>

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

</details>

### 054. cached_property style

**Difficulty:** medium · **Slug:** `cache-method-per-instance`

**Java trap:** Lazy init fields; functools.cached_property is the modern answer.

**Prompt**

class Loader with expensive() method that should compute once per instance.
Use functools.cached_property. expensive returns len(self.data) * 2 and
increments self.hits each real computation.

<details>
<summary>Solution</summary>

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

</details>

## 05 — Collections mastery

### 055. Anagram check with Counter

**Difficulty:** easy · **Slug:** `counter-anagram`

**Java trap:** HashMap frequency tables; Counter is the idiom.

**Prompt**

are_anagrams(a, b) ignoring spaces and case.

<details>
<summary>Solution</summary>

```python
from collections import Counter

def are_anagrams(a, b):
    norm = lambda s: Counter(ch.lower() for ch in s if not ch.isspace())
    return norm(a) == norm(b)
```

</details>

### 056. Adjacency list with defaultdict

**Difficulty:** easy · **Slug:** `defaultdict-graph`

**Java trap:** computeIfAbsent; defaultdict(list) is cleaner.

**Prompt**

build_graph(edges) where edges is list of (u,v) undirected → dict node->sorted neighbors.

<details>
<summary>Solution</summary>

```python
from collections import defaultdict

def build_graph(edges):
    g = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    return {k: sorted(vs) for k, vs in g.items()}
```

</details>

### 057. Palindrome with deque

**Difficulty:** easy · **Slug:** `deque-palindrome`

**Java trap:** ArrayDeque; collections.deque for O(1) both ends.

**Prompt**

is_palindrome(s) alphanumeric only, case-insensitive, using deque.

<details>
<summary>Solution</summary>

```python
from collections import deque

def is_palindrome(s):
    dq = deque(ch.lower() for ch in s if ch.isalnum())
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True
```

</details>

### 058. Top-k with heapq

**Difficulty:** medium · **Slug:** `heap-topk`

**Java trap:** PriorityQueue; heapq.nlargest is idiomatic.

**Prompt**

topk(xs, k) returns k largest sorted descending. k may exceed len.

<details>
<summary>Solution</summary>

```python
import heapq

def topk(xs, k):
    return heapq.nlargest(k, xs)
```

</details>

### 059. Merge k sorted lists

**Difficulty:** medium · **Slug:** `heap-merge-k`

**Java trap:** heapq.merge lazily merges sorted inputs.

**Prompt**

merge_sorted(list_of_sorted_lists) -> one sorted list.

<details>
<summary>Solution</summary>

```python
import heapq

def merge_sorted(lists):
    return list(heapq.merge(*lists))
```

</details>

### 060. Grade bands with bisect

**Difficulty:** medium · **Slug:** `bisect-grade`

**Java trap:** binarySearch; bisect keeps sorted insertion points.

**Prompt**

grade(score) with breakpoints [60, 70, 80, 90] -> labels
['F','D','C','B','A'] using bisect.

<details>
<summary>Solution</summary>

```python
import bisect

def grade(score):
    breakpoints = [60, 70, 80, 90]
    labels = ['F', 'D', 'C', 'B', 'A']
    return labels[bisect.bisect(breakpoints, score)]
```

</details>

### 061. namedtuple records

**Difficulty:** easy · **Slug:** `namedtuple-row`

**Java trap:** records; namedtuple is lightweight immutable row type.

**Prompt**

make_trade(symbol, qty, price) returns a namedtuple Trade with .notional = qty*price property via method.

<details>
<summary>Solution</summary>

```python
from collections import namedtuple

class Trade(namedtuple('Trade', 'symbol qty price')):
    @property
    def notional(self):
        return self.qty * self.price

def make_trade(symbol, qty, price):
    return Trade(symbol, qty, price)
```

</details>

### 062. Deep merge dicts

**Difficulty:** medium · **Slug:** `dict-merge-deep`

**Java trap:** Nested config overlays — common backend task.

**Prompt**

deep_merge(a, b) recursively merges dicts (b wins on conflicts).
Non-dict values are replaced. Do not mutate inputs.

<details>
<summary>Solution</summary>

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

</details>

### 063. Set algebra for tags

**Difficulty:** easy · **Slug:** `set-ops-index`

**Java trap:** retainAll/removeAll; Python set operators are readable.

**Prompt**

tag_report(required, have) -> dict with missing, extra, ok (bool all required present).

<details>
<summary>Solution</summary>

```python
def tag_report(required, have):
    req, hv = set(required), set(have)
    missing = req - hv
    extra = hv - req
    return {'missing': missing, 'extra': extra, 'ok': not missing}
```

</details>

### 064. Stable multi-key sort

**Difficulty:** medium · **Slug:** `sort-stable-multi`

**Java trap:** Python sort is stable — sort by secondary then primary.

**Prompt**

sort_people(people): each is dict with name, dept, age.
Sort by dept asc, then age asc, then name asc. Use stable sorts or a tuple key.

<details>
<summary>Solution</summary>

```python
def sort_people(people):
    return sorted(people, key=lambda p: (p['dept'], p['age'], p['name']))
```

</details>

### 065. ChainMap layered settings

**Difficulty:** medium · **Slug:** `chainmap-defaults`

**Java trap:** Layered config without copying — ChainMap.

**Prompt**

resolve(key, overlays) where overlays is a list of dicts from highest to lowest priority.
Return first found value or raise KeyError. Use ChainMap.

<details>
<summary>Solution</summary>

```python
from collections import ChainMap

def resolve(key, overlays):
    return ChainMap(*overlays)[key]
```

</details>

### 066. Mode via most_common

**Difficulty:** easy · **Slug:** `counter-most-common`

**Java trap:** Frequency mode; Counter.most_common(1).

**Prompt**

mode(xs) returns the most common element. Tie-break: smallest element.

<details>
<summary>Solution</summary>

```python
from collections import Counter

def mode(xs):
    counts = Counter(xs)
    best = max(counts.values())
    return min(k for k, v in counts.items() if v == best)
```

</details>

### 067. Rolling log with maxlen

**Difficulty:** easy · **Slug:** `deque-maxlen-log`

**Java trap:** Ring buffer; deque(maxlen=n).

**Prompt**

RollingLog(n) with .add(item) and .items() list oldest→newest, capacity n.

<details>
<summary>Solution</summary>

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

</details>

### 068. Inverted index

**Difficulty:** medium · **Slug:** `invert-index`

**Java trap:** Search indexing micro-exercise — defaultdict(set).

**Prompt**

invert(docs: dict[id, list[str]]) -> dict[term, sorted list of ids].

<details>
<summary>Solution</summary>

```python
from collections import defaultdict

def invert(docs):
    idx = defaultdict(set)
    for doc_id, terms in docs.items():
        for t in terms:
            idx[t].add(doc_id)
    return {t: sorted(ids) for t, ids in idx.items()}
```

</details>

### 069. Transpose rows with zip

**Difficulty:** easy · **Slug:** `transpose-rows`

**Java trap:** zip(*matrix) transposition trick.

**Prompt**

transpose(matrix) for rectangular list-of-lists.

<details>
<summary>Solution</summary>

```python
def transpose(matrix):
    return [list(row) for row in zip(*matrix)]
```

</details>

## 06 — Algorithms in Pythonic style

### 070. Two-sum indices

**Difficulty:** easy · **Slug:** `two-sum-indices`

**Java trap:** HashMap one-pass; dict is the Python HashMap.

**Prompt**

two_sum(nums, target) -> tuple of two indices (i<j) or None.

<details>
<summary>Solution</summary>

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

</details>

### 071. Max sum subarray of size k

**Difficulty:** easy · **Slug:** `sliding-window-max-sum`

**Java trap:** Classic sliding window — show O(n) not O(nk).

**Prompt**

max_sum_k(xs, k) maximum sum of any contiguous subarray of length k. Assume len>=k>=1.

<details>
<summary>Solution</summary>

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

</details>

### 072. Prefix sums range query

**Difficulty:** easy · **Slug:** `prefix-range-sum`

**Java trap:** Prefetch prefix array; inclusive indices.

**Prompt**

class RangeSum(xs) with .sum(i, j) inclusive in O(1).

<details>
<summary>Solution</summary>

```python
class RangeSum:
    def __init__(self, xs):
        self.pref = [0]
        for x in xs:
            self.pref.append(self.pref[-1] + x)

    def sum(self, i, j):
        return self.pref[j + 1] - self.pref[i]
```

</details>

### 073. BFS shortest path length

**Difficulty:** medium · **Slug:** `bfs-shortest`

**Java trap:** Queue + visited; use collections.deque.

**Prompt**

shortest(graph, start, goal) unweighted adjacency dict → fewest edges or -1.

<details>
<summary>Solution</summary>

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

</details>

### 074. Topological sort Kahn

**Difficulty:** medium · **Slug:** `topo-sort`

**Java trap:** Kahn's algorithm with indegree + deque.

**Prompt**

topo(nodes, edges) -> list order or None if cycle. edges list of (u,v) meaning u→v.

<details>
<summary>Solution</summary>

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

</details>

### 075. Union-Find / Disjoint Set

**Difficulty:** medium · **Slug:** `union-find`

**Java trap:** Path compression + union by rank — say it out loud.

**Prompt**

DSU class with find/union/connected. union returns False if already connected.

<details>
<summary>Solution</summary>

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

</details>

### 076. Bisect leftmost boundary

**Difficulty:** medium · **Slug:** `binary-search-first`

**Java trap:** Lower bound; bisect_left or hand-rolled.

**Prompt**

first_true(lo, hi, pred) find smallest x in [lo, hi) where pred(x) is True, else hi.

<details>
<summary>Solution</summary>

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

</details>

### 077. LRU cache implementation

**Difficulty:** hard · **Slug:** `lru-cache-impl`

**Java trap:** LinkedHashMap; Python OrderedDict move_to_end or dict + order.

**Prompt**

LRUCache(capacity) with get/put. get misses return -1. Evict least recently used.

<details>
<summary>Solution</summary>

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

</details>

### 078. Merge intervals

**Difficulty:** medium · **Slug:** `interval-merge`

**Java trap:** Sort then sweep — staple interview.

**Prompt**

merge_intervals(intervals) list of [start,end] → merged sorted.

<details>
<summary>Solution</summary>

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

</details>

### 079. Trie insert/search/startswith

**Difficulty:** medium · **Slug:** `trie-prefix`

**Java trap:** Nested dicts beat class-heavy Java tries in interviews.

**Prompt**

Trie with insert/search/starts_with.

<details>
<summary>Solution</summary>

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

</details>

### 080. Dijkstra with heapq

**Difficulty:** hard · **Slug:** `dijkstra`

**Java trap:** PriorityQueue + dist map; heapq with (dist, node).

**Prompt**

dijkstra(graph, start) weighted adj dict node->{nbr:w} → dist dict.

<details>
<summary>Solution</summary>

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

</details>

### 081. Serialize / deserialize binary tree

**Difficulty:** hard · **Slug:** `serialize-tree`

**Java trap:** LeetCode-style; use None markers and BFS or preorder.

**Prompt**

Node(val, left=None, right=None).
serialize(root)->str and deserialize(s)->root. Round-trip must work.
Use '#' for null and commas.

<details>
<summary>Solution</summary>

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

</details>

### 082. Kadane max subarray

**Difficulty:** easy · **Slug:** `kadane`

**Java trap:** Classic DP; keep it tight.

**Prompt**

max_subarray(nums) non-empty → maximum contiguous sum.

<details>
<summary>Solution</summary>

```python
def max_subarray(nums):
    best = cur = nums[0]
    for n in nums[1:]:
        cur = max(n, cur + n)
        best = max(best, cur)
    return best
```

</details>

### 083. XOR single number

**Difficulty:** easy · **Slug:** `bit-single-number`

**Java trap:** Bit tricks transfer 1:1 — still ask XOR identity.

**Prompt**

single_number(nums) every element appears twice except one.

<details>
<summary>Solution</summary>

```python
from functools import reduce
import operator

def single_number(nums):
    return reduce(operator.xor, nums, 0)
```

</details>

### 084. Coin change fewest coins

**Difficulty:** medium · **Slug:** `dp-coin-change`

**Java trap:** Bottom-up DP array; use math.inf.

**Prompt**

coin_change(coins, amount) fewest coins or -1.

<details>
<summary>Solution</summary>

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

</details>

## 07 — Concurrency & asyncio

### 085. Thread-safe counter

**Difficulty:** medium · **Slug:** `thread-safe-counter`

**Java trap:** synchronized / AtomicInteger; threading.Lock.

**Prompt**

SafeCounter with .inc() and .value using a Lock.

<details>
<summary>Solution</summary>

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

</details>

### 086. Producer-consumer with Queue

**Difficulty:** medium · **Slug:** `bounded-queue-prodcon`

**Java trap:** BlockingQueue; queue.Queue is the stdlib answer.

**Prompt**

run_pipeline(items, workers, handler) fans out items via Queue,
workers call handler(item), return list of results in completion-agnostic
sorted order by item for determinism. Use queue.Queue and threads.

<details>
<summary>Solution</summary>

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

</details>

### 087. ThreadPoolExecutor map

**Difficulty:** easy · **Slug:** `concurrent-futures-map`

**Java trap:** ExecutorService; concurrent.futures is the modern API.

**Prompt**

parallel_square(xs) using ThreadPoolExecutor.map → list of squares.

<details>
<summary>Solution</summary>

```python
from concurrent.futures import ThreadPoolExecutor

def parallel_square(xs):
    with ThreadPoolExecutor(max_workers=4) as ex:
        return list(ex.map(lambda x: x * x, xs))
```

</details>

### 088. asyncio.gather fan-out

**Difficulty:** medium · **Slug:** `asyncio-gather`

**Java trap:** CompletableFuture.allOf; asyncio.gather.

**Prompt**

async def parallel_fetch(ids, fetch_coro) -> list results in same order.
fetch_coro(id) is an async callable. Use asyncio.gather.

<details>
<summary>Solution</summary>

```python
import asyncio

async def parallel_fetch(ids, fetch_coro):
    return list(await asyncio.gather(*(fetch_coro(i) for i in ids)))
```

</details>

### 089. asyncio timeout wrapper

**Difficulty:** medium · **Slug:** `asyncio-timeout`

**Java trap:** orTimeout; asyncio.wait_for / timeout context.

**Prompt**

async with_timeout(coro, seconds) returns result or raises TimeoutError.

<details>
<summary>Solution</summary>

```python
import asyncio

async def with_timeout(coro, seconds):
    return await asyncio.wait_for(coro, timeout=seconds)
```

</details>

### 090. Semaphore rate limit

**Difficulty:** medium · **Slug:** `asyncio-semaphore`

**Java trap:** Limit concurrency for outbound API calls.

**Prompt**

async map_limited(xs, coro_fn, limit) runs at most limit tasks at once,
preserves order of results.

<details>
<summary>Solution</summary>

```python
import asyncio

async def map_limited(xs, coro_fn, limit):
    sem = asyncio.Semaphore(limit)
    async def run(x):
        async with sem:
            return await coro_fn(x)
    return list(await asyncio.gather(*(run(x) for x in xs)))
```

</details>

### 091. asyncio.Queue workers

**Difficulty:** hard · **Slug:** `asyncio-queue-workers`

**Java trap:** Async worker pool draining a queue until sentinel/join.

**Prompt**

async process(items, worker_count, handler) — handler is async,
return list of handler results sorted. Use asyncio.Queue.

<details>
<summary>Solution</summary>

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

</details>

### 092. Process pool for CPU work

**Difficulty:** medium · **Slug:** `mp-cpu-bound`

**Java trap:** GIL: threads won't help CPU-bound pure Python — use processes.

**Prompt**

cpu_map(xs) squares via ProcessPoolExecutor. Explain GIL in comment.

<details>
<summary>Solution</summary>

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

</details>

### 093. threading.Event handoff

**Difficulty:** easy · **Slug:** `event-wait`

**Java trap:** CountDownLatch-ish; Event.set/wait.

**Prompt**

handoff(prepare, consume): start a thread that waits on Event until
prepare() returns a value, sets it into a box, then Event.set();
main thread... actually: prepare runs in worker after wait? Simpler:
run_after_signal(fn): returns (start_fn, thread_getter) —
Too messy. Instead:
wait_for_flag(work) starts a daemon thread that blocks on Event until
you call the returned release() function; work() then runs; return result via shared box.
API: starter = Gate(); thread runs starter.wait_then(work); later starter.go(); join get result.

<details>
<summary>Solution</summary>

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

</details>

### 094. TaskGroup structured concurrency

**Difficulty:** medium · **Slug:** `asyncio-taskgroup`

**Java trap:** Structured concurrency — TaskGroup cancels siblings on failure (3.11+).

**Prompt**

async gather_tg(coros) runs coroutines in asyncio.TaskGroup and returns
list of results in input order. If TaskGroup unavailable, fall back to gather.

<details>
<summary>Solution</summary>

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

</details>

### 095. RLock reentrancy

**Difficulty:** easy · **Slug:** `rlock-reentrant`

**Java trap:** ReentrantLock; threading.RLock allows same-thread reentry.

**Prompt**

class Bank: withdraw uses helper that also needs the lock.
Implement transfer-safe balance with RLock; method .withdraw(n) and internal
._apply(n) both take the lock.

<details>
<summary>Solution</summary>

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

</details>

### 096. Choose pool: IO vs CPU

**Difficulty:** easy · **Slug:** `gil-explanation-fn`

**Java trap:** Interview oral → code: return 'thread'|'process' for workload type.

**Prompt**

choose_pool(kind) where kind is 'io' or 'cpu' → 'thread' or 'process'.

<details>
<summary>Solution</summary>

```python
def choose_pool(kind):
    if kind == 'io':
        return 'thread'
    if kind == 'cpu':
        return 'process'
    raise ValueError(kind)
```

</details>

## 08 — Backend muscle

### 097. Exponential backoff schedule

**Difficulty:** easy · **Slug:** `retry-backoff`

**Java trap:** Resilience4j; generate sleep schedule.

**Prompt**

backoff_schedule(retries, base=0.1, factor=2) -> list of sleeps length retries.

<details>
<summary>Solution</summary>

```python
def backoff_schedule(retries, base=0.1, factor=2):
    return [base * (factor ** i) for i in range(retries)]
```

</details>

### 098. Token bucket rate limiter

**Difficulty:** hard · **Slug:** `token-bucket`

**Java trap:** Rate limiting algorithm every backend interview loves.

**Prompt**

TokenBucket(rate, capacity) with allow(tokens=1) -> bool.
Use time.monotonic. Refill continuously based on elapsed time.

<details>
<summary>Solution</summary>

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

</details>

### 099. Circuit breaker

**Difficulty:** hard · **Slug:** `circuit-breaker`

**Java trap:** Closed/Open/Half-Open states — implement a minimal version.

**Prompt**

CircuitBreaker(fail_max, reset_timeout) wraps calls:
  call(fn, *args, **kwargs)
After fail_max consecutive failures, open and reject with CircuitOpenError
until reset_timeout seconds, then allow one trial (half-open).

<details>
<summary>Solution</summary>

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

</details>

### 100. Cursor pagination iterator

**Difficulty:** medium · **Slug:** `paginate-iterator`

**Java trap:** Lazy page fetching — generator over API pages.

**Prompt**

iterate_pages(fetch_page) where fetch_page(cursor) -> (items:list, next_cursor|None)
First cursor is None. Yield items one by one.

<details>
<summary>Solution</summary>

```python
def iterate_pages(fetch_page):
    cursor = None
    while True:
        items, cursor = fetch_page(cursor)
        yield from items
        if cursor is None:
            return
```

</details>

### 101. Onion middleware chain

**Difficulty:** medium · **Slug:** `middleware-chain`

**Java trap:** Servlet filters / Express middleware — compose onion.

**Prompt**

apply_middleware(handler, middlewares):
each middleware is (request, call_next) -> response.
First middleware is outermost. Return final response function(request).

<details>
<summary>Solution</summary>

```python
def apply_middleware(handler, middlewares):
    call = handler
    for mw in reversed(middlewares):
        next_call = call
        def call(request, mw=mw, next_call=next_call):
            return mw(request, next_call)
    return call
```

</details>

### 102. Idempotency key store

**Difficulty:** medium · **Slug:** `idempotency-cache`

**Java trap:** Payment APIs — store response by Idempotency-Key.

**Prompt**

IdempotencyStore: begin(key) -> 'new'|'inflight'|'done'
complete(key, result); get(key)->result; fail(key) clears inflight.

<details>
<summary>Solution</summary>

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

</details>

### 103. Env config with coercion

**Difficulty:** easy · **Slug:** `env-config`

**Java trap:** @Value / Typesafe config — parse env with defaults.

**Prompt**

get_env(name, default=None, type_=str) reads os.environ.
type_ in {str,int,float,bool}. bool accepts true/false/1/0 case-insensitive.
Missing → default; if default is None and missing → KeyError.

<details>
<summary>Solution</summary>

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

</details>

### 104. Structured log line

**Difficulty:** easy · **Slug:** `structured-log`

**Java trap:** JSON logs for backends — stable key order optional.

**Prompt**

log_json(level, msg, **fields) returns a dict suitable for json.dumps with keys level,msg + fields.

<details>
<summary>Solution</summary>

```python
def log_json(level, msg, **fields):
    return {'level': level, 'msg': msg, **fields}
```

</details>

### 105. JSONL stream reader

**Difficulty:** medium · **Slug:** `streaming-jsonl`

**Java trap:** Line-delimited JSON — memory-safe streaming parse.

**Prompt**

read_jsonl(text) yields dicts per non-empty line.

<details>
<summary>Solution</summary>

```python
import json

def read_jsonl(text):
    for line in text.splitlines():
        line = line.strip()
        if line:
            yield json.loads(line)
```

</details>

### 106. Tiny DI container

**Difficulty:** medium · **Slug:** `dependency-inject`

**Java trap:** Spring-lite: register factory by name, resolve once (singleton).

**Prompt**

Container with register(name, factory) and resolve(name) caching instance.

<details>
<summary>Solution</summary>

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

</details>

### 107. ETag conditional GET helper

**Difficulty:** easy · **Slug:** `etag-cache`

**Java trap:** HTTP caching semantics — 304 vs body.

**Prompt**

respond(body, request_etag=None) -> (status, etag, body_or_none)
etag is sha256 hex of body utf-8. If request_etag matches → 304 and body None.
Else 200 with body.

<details>
<summary>Solution</summary>

```python
import hashlib

def respond(body, request_etag=None):
    etag = hashlib.sha256(body.encode('utf-8')).hexdigest()
    if request_etag is not None and request_etag == etag:
        return 304, etag, None
    return 200, etag, body
```

</details>

### 108. Hand-rolled schema validation

**Difficulty:** medium · **Slug:** `validate-payload`

**Java trap:** Bean Validation / Pydantic mental model without the library.

**Prompt**

validate(payload, schema) where schema maps field -> type (or (type, required bool)).
Default required True. Return cleaned dict or raise ValueError with message.

<details>
<summary>Solution</summary>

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

</details>

### 109. URL build with query

**Difficulty:** easy · **Slug:** `url-join-query`

**Java trap:** UriBuilder; urllib.parse.urlencode.

**Prompt**

build_url(base, path, query:dict) joins and encodes query. No trailing ? if empty.

<details>
<summary>Solution</summary>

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

</details>

### 110. Chunked byte upload iterator

**Difficulty:** easy · **Slug:** `chunked-upload`

**Java trap:** Stream file in chunks for uploads.

**Prompt**

read_chunks(data: bytes, size) yields chunks of at most size.

<details>
<summary>Solution</summary>

```python
def read_chunks(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]
```

</details>

### 111. HMAC request signature

**Difficulty:** medium · **Slug:** `hmac-sign`

**Java trap:** API signing; hmac.compare_digest for safety.

**Prompt**

sign(secret, message) -> hex digest sha256.
verify(secret, message, signature) -> bool using compare_digest.

<details>
<summary>Solution</summary>

```python
import hmac
import hashlib

def sign(secret, message):
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()

def verify(secret, message, signature):
    expected = sign(secret, message)
    return hmac.compare_digest(expected, signature)
```

</details>

## 09 — AI engineer Python

### 112. Batch prompts for embedding API

**Difficulty:** easy · **Slug:** `batch-prompts`

**Java trap:** Same as batched — AI APIs need batching for throughput.

**Prompt**

batch_texts(texts, n) yield lists size <= n.

<details>
<summary>Solution</summary>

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

</details>

### 113. Top-k scored documents

**Difficulty:** easy · **Slug:** `topk-heap-scores`

**Java trap:** Retrieval ranking — heapq.nlargest with key.

**Prompt**

topk_docs(docs, k) docs are (id, score) → k ids by score desc.

<details>
<summary>Solution</summary>

```python
import heapq

def topk_docs(docs, k):
    return [doc_id for doc_id, _ in heapq.nlargest(k, docs, key=lambda x: x[1])]
```

</details>

### 114. Cosine similarity pure Python

**Difficulty:** medium · **Slug:** `cosine-similarity`

**Java trap:** Know the formula without numpy; mention vectorization later.

**Prompt**

cosine(a, b) for equal-length vectors. Empty → 0.0. Guard zero norms.

<details>
<summary>Solution</summary>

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

</details>

### 115. Numerically stable softmax

**Difficulty:** medium · **Slug:** `softmax`

**Java trap:** Subtract max before exp — classic ML numerical hygiene.

**Prompt**

softmax(xs) -> list of floats summing ~1.

<details>
<summary>Solution</summary>

```python
import math

def softmax(xs):
    m = max(xs)
    exps = [math.exp(x - m) for x in xs]
    s = sum(exps)
    return [e / s for e in exps]
```

</details>

### 116. Overlap document chunking

**Difficulty:** medium · **Slug:** `chunk-documents`

**Java trap:** RAG chunking with overlap — interview staple for AI eng.

**Prompt**

chunk_text(text, size, overlap) splits on character boundaries.
Windows advance by size-overlap. Reject overlap >= size.

<details>
<summary>Solution</summary>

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

</details>

### 117. Simple BPE-ish vocab encode

**Difficulty:** medium · **Slug:** `tokenize-whitespace`

**Java trap:** Token ids — build vocab from corpus, encode unknown as <unk>.

**Prompt**

build_vocab(texts, min_freq=1) -> dict token->id (sorted tokens, id from 1; 0 reserved unk).
encode(text, vocab) -> list ids whitespace tokens.

<details>
<summary>Solution</summary>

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

</details>

### 118. SSE token stream assembler

**Difficulty:** medium · **Slug:** `stream-tokens`

**Java trap:** LLM streaming — assemble deltas into final string.

**Prompt**

assemble(deltas) where each delta is a string chunk → final text.

<details>
<summary>Solution</summary>

```python
def assemble(deltas):
    return ''.join(deltas)
```

</details>

### 119. Safe prompt template

**Difficulty:** easy · **Slug:** `prompt-template`

**Java trap:** str.format with escaped braces for JSON examples.

**Prompt**

render(template, **vars) uses str.format_map.
Provide format_map that leaves missing keys as '{key}'.

<details>
<summary>Solution</summary>

```python
class _Safe(dict):
    def __missing__(self, key):
        return '{' + key + '}'

def render(template, **vars):
    return template.format_map(_Safe(**vars))
```

</details>

### 120. Tiny eval harness

**Difficulty:** medium · **Slug:** `eval-harness`

**Java trap:** AI eng interviews: accuracy over cases with predicate.

**Prompt**

evaluate(cases, predict) cases: list of (input, expected).
predict(input)->output. Return dict accuracy, total, correct.

<details>
<summary>Solution</summary>

```python
def evaluate(cases, predict):
    correct = sum(1 for x, y in cases if predict(x) == y)
    total = len(cases)
    return {'correct': correct, 'total': total, 'accuracy': correct / total if total else 0.0}
```

</details>

### 121. Rate-limited LLM client stub

**Difficulty:** medium · **Slug:** `rate-limited-client`

**Java trap:** Combine token bucket with call wrapper.

**Prompt**

RateLimitedClient(limiter, call_fn): .ask(prompt) waits until limiter.allow()
then returns call_fn(prompt). limiter has allow()->bool; busy-wait with
time.sleep(0.001) until allowed (ok for exercise).

<details>
<summary>Solution</summary>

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

</details>

### 122. Embedding table lookup

**Difficulty:** easy · **Slug:** `embedding-lookup`

**Java trap:** dict of vectors; mean-pool token embeddings.

**Prompt**

mean_pool(table, token_ids) average vectors; unknown id → skip; all missing → zeros dim from any table value or [].

<details>
<summary>Solution</summary>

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

</details>

### 123. Scaled dot-product scores

**Difficulty:** hard · **Slug:** `attention-scores`

**Java trap:** Attention interview whiteboard in pure Python.

**Prompt**

attention(q, ks) q vector, ks list of key vectors (same dim).
Return softmax over [dot(q,k)/sqrt(dim) for k in ks].

<details>
<summary>Solution</summary>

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

</details>

## 10 — Typing, packaging, tests

### 124. Generic Stack with TypeVar

**Difficulty:** medium · **Slug:** `type-hints-generics`

**Java trap:** Java Stack<E>; typing.TypeVar + Generic.

**Prompt**

Generic Stack[T] with push/pop/peek. pop on empty raises IndexError.

<details>
<summary>Solution</summary>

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

</details>

### 125. typing.overload documentation

**Difficulty:** medium · **Slug:** `overload-parse`

**Java trap:** Method overloads — Python uses @overload stubs + one impl.

**Prompt**

parse(x: str)->int and parse(x: list[str])->list[int] via overload.
Implementation accepts both.

<details>
<summary>Solution</summary>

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

</details>

### 126. TypedDict payload

**Difficulty:** easy · **Slug:** `typed-dict-user`

**Java trap:** DTOs without classes — TypedDict.

**Prompt**

define UserDict TypedDict with id:int, name:str, active:bool optional total=False for active only — use inheritance or Required.

<details>
<summary>Solution</summary>

```python
from typing import TypedDict, Required

class UserDict(TypedDict, total=False):
    id: Required[int]
    name: Required[str]
    active: bool

def make_user(id, name, active=True) -> UserDict:
    return {'id': id, 'name': name, 'active': active}
```

</details>

### 127. Parametrize cases builder

**Difficulty:** easy · **Slug:** `pytest-parametrize-fn`

**Java trap:** JUnitParameterized; build list of (input, expected) tuples.

**Prompt**

cases_for_square() returns [(0,0),(2,4),(-3,9)] for a square function test table.

<details>
<summary>Solution</summary>

```python
def cases_for_square():
    return [(0, 0), (2, 4), (-3, 9)]
```

</details>

### 128. dataclass slots=True

**Difficulty:** easy · **Slug:** `dataclass-slots-py312`

**Java trap:** Frozen + slots record.

**Prompt**

Item dataclass with sku:str, qty:int, slots=True, frozen=True.

<details>
<summary>Solution</summary>

```python
from dataclasses import dataclass

@dataclass(slots=True, frozen=True)
class Item:
    sku: str
    qty: int
```

</details>

### 129. __main__ argv parse

**Difficulty:** easy · **Slug:** `main-entrypoint`

**Java trap:** public static void main; Python __name__ == '__main__'.

**Prompt**

parse_args(argv) where argv like ['prog','--name','Ada'] → {'name':'Ada'}. Only --name supported.

<details>
<summary>Solution</summary>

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

</details>

### 130. Atomic file write

**Difficulty:** medium · **Slug:** `pathlib-atomic-write`

**Java trap:** Write temp then replace — crash-safe config writes.

**Prompt**

atomic_write(path, text) write via temp file in same dir then os.replace.

<details>
<summary>Solution</summary>

```python
import os
from pathlib import Path

def atomic_write(path, text):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    os.replace(tmp, path)
```

</details>

### 131. nullcontext optional resource

**Difficulty:** easy · **Slug:** `context-null`

**Java trap:** Optional AutoCloseable; contextlib.nullcontext.

**Prompt**

maybe_open(path_or_none) returns context manager yielding file or None.

<details>
<summary>Solution</summary>

```python
from contextlib import nullcontext

def maybe_open(path_or_none):
    if path_or_none is None:
        return nullcontext(None)
    return open(path_or_none, 'r', encoding='utf-8')
```

</details>

### 132. Exception notes / chaining

**Difficulty:** medium · **Slug:** `exception-group-notes`

**Java trap:** Suppressed/causes; Python raise X from Y and add_note (3.11).

**Prompt**

wrap_failure(fn) calls fn(); on exception raise RuntimeError('wrap') from e
and if add_note exists, add note 'failed in wrap_failure'.

<details>
<summary>Solution</summary>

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

</details>

### 133. runtime_checkable Protocol

**Difficulty:** medium · **Slug:** `protocol-supports-close`

**Java trap:** instanceof interface; @runtime_checkable Protocol.

**Prompt**

SupportsClose Protocol with close(). closer(obj) calls close if isinstance
via Protocol, else no-op. Mark runtime_checkable.

<details>
<summary>Solution</summary>

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None: ...

def closer(obj):
    if isinstance(obj, SupportsClose):
        obj.close()
```

</details>

