from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_sort_stable_multi():
    people = [
        {'name': 'b', 'dept': 'eng', 'age': 30},
        {'name': 'a', 'dept': 'eng', 'age': 30},
        {'name': 'c', 'dept': 'ops', 'age': 20},
    ]
    got = sort_people(people)
    assert [p['name'] for p in got] == ['a', 'b', 'c']
