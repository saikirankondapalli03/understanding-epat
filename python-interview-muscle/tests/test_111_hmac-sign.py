from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_hmac_sign():
    sig = sign('s', 'body')
    assert verify('s', 'body', sig) and not verify('s', 'body', 'dead')
