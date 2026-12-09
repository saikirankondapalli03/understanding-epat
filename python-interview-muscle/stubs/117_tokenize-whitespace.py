"""
117. Simple BPE-ish vocab encode
Track: ai-python | Difficulty: medium

Java trap: Token ids — build vocab from corpus, encode unknown as <unk>.

build_vocab(texts, min_freq=1) -> dict token->id (sorted tokens, id from 1; 0 reserved unk).
encode(text, vocab) -> list ids whitespace tokens.
"""
from __future__ import annotations

def build_vocab(texts, min_freq=1):
    raise NotImplementedError

def encode(text, vocab):
    raise NotImplementedError
