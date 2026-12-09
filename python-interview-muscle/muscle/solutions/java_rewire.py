"""Official solutions for track: java-rewire."""
from __future__ import annotations

# --- 001 tuple-swap ---
def swap(a, b):
    return b, a

# --- 002 unpack-rest ---
def head_rest_tail(xs):
    if len(xs) < 2:
        raise ValueError('need at least 2 elements')
    first, *middle, last = xs
    return first, middle, last

# --- 003 truthiness-filter ---
def keep_truthy(xs):
    return [x for x in xs if x]

# --- 004 eafp-parse-int ---
def parse_ints(xs):
    out = []
    for x in xs:
        try:
            out.append(int(x))
        except (TypeError, ValueError):
            continue
    return out

# --- 005 slice-rotate ---
def rotate_left(xs, k):
    n = len(xs)
    if n == 0:
        return []
    k %= n
    return xs[k:] + xs[:k]

# --- 006 dict-get-default ---
def nested_name(data, default='anonymous'):
    return data.get('user', {}).get('profile', {}).get('name', default)

# --- 007 enumerate-pairs ---
def label_items(xs, start=0):
    return [f'{i}:{v}' for i, v in enumerate(xs, start=start)]

# --- 008 zip-strict ---
def dict_from_parallel(keys, values):
    try:
        return dict(zip(keys, values, strict=True))
    except TypeError:
        if len(keys) != len(values):
            raise ValueError('length mismatch')
        return dict(zip(keys, values))

# --- 009 is-vs-eq ---
def compare_pair(a, b):
    return (a == b, a is b)

# --- 010 walrus-chunk-read ---
def drain_chunks(read_chunk):
    out = []
    while chunk := read_chunk():
        out.extend(chunk)
    return out

# --- 011 context-temp-file ---
def write_and_read(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

# --- 012 fstring-debug ---
def debug_score(name, score):
    return f'{name=} {score=}'

# --- 013 match-http ---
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

# --- 014 kwargs-merge-config ---
def merge_config(defaults, overrides):
    return {**defaults, **overrides}

# --- 015 pathlib-suffix-walk ---
from pathlib import Path

def find_by_suffix(root, suffix):
    root = Path(root)
    return sorted(str(p) for p in root.rglob(f'*{suffix}') if p.is_file())

