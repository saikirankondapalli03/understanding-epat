"""
119. Safe prompt template
Track: ai-python | Difficulty: easy

Java trap: str.format with escaped braces for JSON examples.

render(template, **vars) uses str.format_map.
Provide format_map that leaves missing keys as '{key}'.
"""
from __future__ import annotations

def render(template, **vars):
    raise NotImplementedError
