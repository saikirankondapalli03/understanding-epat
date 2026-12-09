"""Official solutions for track: collections."""
from __future__ import annotations

# --- 055 counter-anagram ---
from collections import Counter

def are_anagrams(a, b):
    norm = lambda s: Counter(ch.lower() for ch in s if not ch.isspace())
    return norm(a) == norm(b)

# --- 056 defaultdict-graph ---
from collections import defaultdict

def build_graph(edges):
    g = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    return {k: sorted(vs) for k, vs in g.items()}

# --- 057 deque-palindrome ---
from collections import deque

def is_palindrome(s):
    dq = deque(ch.lower() for ch in s if ch.isalnum())
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True

# --- 058 heap-topk ---
import heapq

def topk(xs, k):
    return heapq.nlargest(k, xs)

# --- 059 heap-merge-k ---
import heapq

def merge_sorted(lists):
    return list(heapq.merge(*lists))

# --- 060 bisect-grade ---
import bisect

def grade(score):
    breakpoints = [60, 70, 80, 90]
    labels = ['F', 'D', 'C', 'B', 'A']
    return labels[bisect.bisect(breakpoints, score)]

# --- 061 namedtuple-row ---
from collections import namedtuple

class Trade(namedtuple('Trade', 'symbol qty price')):
    @property
    def notional(self):
        return self.qty * self.price

def make_trade(symbol, qty, price):
    return Trade(symbol, qty, price)

# --- 062 dict-merge-deep ---
def deep_merge(a, b):
    out = dict(a)
    for k, v in b.items():
        if k in out and isinstance(out[k], dict) and isinstance(v, dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out

# --- 063 set-ops-index ---
def tag_report(required, have):
    req, hv = set(required), set(have)
    missing = req - hv
    extra = hv - req
    return {'missing': missing, 'extra': extra, 'ok': not missing}

# --- 064 sort-stable-multi ---
def sort_people(people):
    return sorted(people, key=lambda p: (p['dept'], p['age'], p['name']))

# --- 065 chainmap-defaults ---
from collections import ChainMap

def resolve(key, overlays):
    return ChainMap(*overlays)[key]

# --- 066 counter-most-common ---
from collections import Counter

def mode(xs):
    counts = Counter(xs)
    best = max(counts.values())
    return min(k for k, v in counts.items() if v == best)

# --- 067 deque-maxlen-log ---
from collections import deque

class RollingLog:
    def __init__(self, n):
        self._q = deque(maxlen=n)

    def add(self, item):
        self._q.append(item)

    def items(self):
        return list(self._q)

# --- 068 invert-index ---
from collections import defaultdict

def invert(docs):
    idx = defaultdict(set)
    for doc_id, terms in docs.items():
        for t in terms:
            idx[t].add(doc_id)
    return {t: sorted(ids) for t, ids in idx.items()}

# --- 069 transpose-rows ---
def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

