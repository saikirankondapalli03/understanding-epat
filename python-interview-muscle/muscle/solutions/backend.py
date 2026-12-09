"""Official solutions for track: backend."""
from __future__ import annotations

# --- 097 retry-backoff ---
def backoff_schedule(retries, base=0.1, factor=2):
    return [base * (factor ** i) for i in range(retries)]

# --- 098 token-bucket ---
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

# --- 099 circuit-breaker ---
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

# --- 100 paginate-iterator ---
def iterate_pages(fetch_page):
    cursor = None
    while True:
        items, cursor = fetch_page(cursor)
        yield from items
        if cursor is None:
            return

# --- 101 middleware-chain ---
def apply_middleware(handler, middlewares):
    call = handler
    for mw in reversed(middlewares):
        next_call = call
        def call(request, mw=mw, next_call=next_call):
            return mw(request, next_call)
    return call

# --- 102 idempotency-cache ---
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

# --- 103 env-config ---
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

# --- 104 structured-log ---
def log_json(level, msg, **fields):
    return {'level': level, 'msg': msg, **fields}

# --- 105 streaming-jsonl ---
import json

def read_jsonl(text):
    for line in text.splitlines():
        line = line.strip()
        if line:
            yield json.loads(line)

# --- 106 dependency-inject ---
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

# --- 107 etag-cache ---
import hashlib

def respond(body, request_etag=None):
    etag = hashlib.sha256(body.encode('utf-8')).hexdigest()
    if request_etag is not None and request_etag == etag:
        return 304, etag, None
    return 200, etag, body

# --- 108 validate-payload ---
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

# --- 109 url-join-query ---
from urllib.parse import urlencode

def build_url(base, path, query=None):
    base = base.rstrip('/')
    path = '/' + path.lstrip('/')
    url = base + path
    if query:
        url += '?' + urlencode(query, doseq=True)
    return url

# --- 110 chunked-upload ---
def read_chunks(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]

# --- 111 hmac-sign ---
import hmac
import hashlib

def sign(secret, message):
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()

def verify(secret, message, signature):
    expected = sign(secret, message)
    return hmac.compare_digest(expected, signature)

