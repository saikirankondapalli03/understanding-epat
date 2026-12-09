"""
100. Cursor pagination iterator
Track: backend | Difficulty: medium

Java trap: Lazy page fetching — generator over API pages.

iterate_pages(fetch_page) where fetch_page(cursor) -> (items:list, next_cursor|None)
First cursor is None. Yield items one by one.
"""
from __future__ import annotations

def iterate_pages(fetch_page):
    raise NotImplementedError
