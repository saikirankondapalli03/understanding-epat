"""Official solutions for track: iterators."""
from __future__ import annotations

# --- 028 gen-countdown ---
def countdown(n):
    while n > 0:
        yield n
        n -= 1

# --- 029 gen-exhaust-once ---
def sum_twice(iterable):
    # sum() calls iter() each time — lists re-iterate; generators stay exhausted.
    first = sum(iterable)
    second = sum(iterable)
    return first, second

# --- 030 yield-from-flatten ---
def flatten(list_of_lists):
    for xs in list_of_lists:
        yield from xs

# --- 031 sliding-window ---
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

# --- 032 batched-iter ---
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

# --- 033 itertools-groupby-words ---
from itertools import groupby
from operator import itemgetter

def group_sorted(pairs):
    out = {}
    for key, group in groupby(pairs, key=itemgetter(0)):
        out[key] = [v for _, v in group]
    return out

# --- 034 islice-page ---
from itertools import islice

def page(xs, page_size, page_idx):
    start = page_idx * page_size
    return list(islice(xs, start, start + page_size))

# --- 035 tee-branch ---
from itertools import tee

def count_and_sum(iterable):
    a, b = tee(iterable)
    return sum(1 for _ in a), sum(b)

# --- 036 accumulate-running ---
from itertools import accumulate

def running_balance(deltas):
    return list(accumulate(deltas))

# --- 037 unique-everseen ---
def unique_everseen(iterable):
    seen = set()
    for item in iterable:
        if item not in seen:
            seen.add(item)
            yield item

# --- 038 roundrobin ---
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

# --- 039 pipeline-lazy ---
def pipeline(nums):
    return (str(n * n) for n in nums if n % 2 == 0)

# --- 040 send-running-avg ---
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

# --- 041 iter-with-sentinel ---
def drain_reader(read_fn, sentinel=''):
    return list(iter(read_fn, sentinel))

# --- 042 pairwise-diff ---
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

