"""Official solutions for track: functions."""
from __future__ import annotations

# --- 043 closure-maker ---
def make_multiplier(n):
    def inner(x):
        return x * n
    return inner

# --- 044 late-binding-trap ---
def make_adders(n):
    return [lambda x, i=i: x + i for i in range(n)]

# --- 045 mutable-default ---
def append_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

# --- 046 decorator-time ---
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

# --- 047 decorator-retry ---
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

# --- 048 lru-cache-fib ---
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

# --- 049 partial-sort-key ---
from operator import itemgetter

def sort_by_field(rows, field):
    return sorted(rows, key=itemgetter(field))

# --- 050 singledispatch-jsonish ---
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

# --- 051 callback-compose ---
def compose(f, g):
    return lambda x: f(g(x))

# --- 052 map-filter-reduce ---
def sum_squares_of_odds(xs):
    return sum(map(lambda x: x * x, filter(lambda x: x % 2 == 1, xs)))

# --- 053 decorator-count-calls ---
from functools import wraps

def count_calls(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return fn(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

# --- 054 cache-method-per-instance ---
from functools import cached_property

class Loader:
    def __init__(self, data):
        self.data = data
        self.hits = 0

    @cached_property
    def expensive(self):
        self.hits += 1
        return len(self.data) * 2

