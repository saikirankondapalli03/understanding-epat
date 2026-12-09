"""
122. Embedding table lookup
Track: ai-python | Difficulty: easy

Java trap: dict of vectors; mean-pool token embeddings.

mean_pool(table, token_ids) average vectors; unknown id → skip; all missing → zeros dim from any table value or [].
"""
from __future__ import annotations

def mean_pool(table, token_ids):
    raise NotImplementedError
