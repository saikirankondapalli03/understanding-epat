"""Official solutions for track: concurrency."""
from __future__ import annotations

# --- 085 thread-safe-counter ---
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

# --- 086 bounded-queue-prodcon ---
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

# --- 087 concurrent-futures-map ---
from concurrent.futures import ThreadPoolExecutor

def parallel_square(xs):
    with ThreadPoolExecutor(max_workers=4) as ex:
        return list(ex.map(lambda x: x * x, xs))

# --- 088 asyncio-gather ---
import asyncio

async def parallel_fetch(ids, fetch_coro):
    return list(await asyncio.gather(*(fetch_coro(i) for i in ids)))

# --- 089 asyncio-timeout ---
import asyncio

async def with_timeout(coro, seconds):
    return await asyncio.wait_for(coro, timeout=seconds)

# --- 090 asyncio-semaphore ---
import asyncio

async def map_limited(xs, coro_fn, limit):
    sem = asyncio.Semaphore(limit)
    async def run(x):
        async with sem:
            return await coro_fn(x)
    return list(await asyncio.gather(*(run(x) for x in xs)))

# --- 091 asyncio-queue-workers ---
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

# --- 092 mp-cpu-bound ---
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

# --- 093 event-wait ---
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

# --- 094 asyncio-taskgroup ---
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

# --- 095 rlock-reentrant ---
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

# --- 096 gil-explanation-fn ---
def choose_pool(kind):
    if kind == 'io':
        return 'thread'
    if kind == 'cpu':
        return 'process'
    raise ValueError(kind)

