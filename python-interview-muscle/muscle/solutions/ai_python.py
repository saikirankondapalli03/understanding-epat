"""Official solutions for track: ai-python."""
from __future__ import annotations

# --- 112 batch-prompts ---
def batch_texts(texts, n):
    batch = []
    for t in texts:
        batch.append(t)
        if len(batch) == n:
            yield batch
            batch = []
    if batch:
        yield batch

# --- 113 topk-heap-scores ---
import heapq

def topk_docs(docs, k):
    return [doc_id for doc_id, _ in heapq.nlargest(k, docs, key=lambda x: x[1])]

# --- 114 cosine-similarity ---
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

# --- 115 softmax ---
import math

def softmax(xs):
    m = max(xs)
    exps = [math.exp(x - m) for x in xs]
    s = sum(exps)
    return [e / s for e in exps]

# --- 116 chunk-documents ---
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

# --- 117 tokenize-whitespace ---
from collections import Counter

def build_vocab(texts, min_freq=1):
    counts = Counter()
    for t in texts:
        counts.update(t.split())
    tokens = sorted(tok for tok, c in counts.items() if c >= min_freq)
    return {tok: i for i, tok in enumerate(tokens, start=1)}

def encode(text, vocab):
    return [vocab.get(tok, 0) for tok in text.split()]

# --- 118 stream-tokens ---
def assemble(deltas):
    return ''.join(deltas)

# --- 119 prompt-template ---
class _Safe(dict):
    def __missing__(self, key):
        return '{' + key + '}'

def render(template, **vars):
    return template.format_map(_Safe(**vars))

# --- 120 eval-harness ---
def evaluate(cases, predict):
    correct = sum(1 for x, y in cases if predict(x) == y)
    total = len(cases)
    return {'correct': correct, 'total': total, 'accuracy': correct / total if total else 0.0}

# --- 121 rate-limited-client ---
import time

class RateLimitedClient:
    def __init__(self, limiter, call_fn):
        self.limiter = limiter
        self.call_fn = call_fn

    def ask(self, prompt):
        while not self.limiter.allow():
            time.sleep(0.001)
        return self.call_fn(prompt)

# --- 122 embedding-lookup ---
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

# --- 123 attention-scores ---
import math

def attention(q, ks):
    dim = len(q)
    scale = math.sqrt(dim)
    scores = [sum(a * b for a, b in zip(q, k)) / scale for k in ks]
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    s = sum(exps)
    return [e / s for e in exps]

