"""
027. ABC repository interface
Track: data-model | Difficulty: medium

Java trap: Java abstract class/interface; Python abc.ABC + @abstractmethod.

Abstract Repository with abstract get(id) and save(entity).
InMemoryRepo implements with a dict. save uses entity.id as key.
"""
from __future__ import annotations

from abc import ABC, abstractmethod

class Repository(ABC):
    pass

class InMemoryRepo(Repository):
    pass
