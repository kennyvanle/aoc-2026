"""Shared helpers for Advent of Code 2026. Import with `from aoc import *`."""
from __future__ import annotations

import re
from collections import Counter, defaultdict, deque
from functools import cache
from heapq import heappop, heappush
from itertools import combinations, permutations, product
from math import gcd, lcm, prod

__all__ = [
    "ints", "lines", "blocks", "grid", "neighbors4", "neighbors8",
    "DIRS4", "DIRS8",
    "Counter", "defaultdict", "deque", "cache", "heappush", "heappop",
    "combinations", "permutations", "product", "gcd", "lcm", "prod", "re",
]


def ints(s: str) -> list[int]:
    """All integers in a string, including negatives: 'a=-3, b=12' -> [-3, 12]."""
    return [int(x) for x in re.findall(r"-?\d+", s)]


def lines(s: str) -> list[str]:
    return s.strip("\n").splitlines()


def blocks(s: str) -> list[str]:
    """Split on blank lines (for inputs made of paragraphs)."""
    return s.strip("\n").split("\n\n")


def grid(s: str) -> dict[tuple[int, int], str]:
    """Parse a character grid into {(row, col): char}."""
    return {(r, c): ch for r, row in enumerate(lines(s)) for c, ch in enumerate(row)}


DIRS4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, 1), (1, -1)]


def neighbors4(r: int, c: int):
    for dr, dc in DIRS4:
        yield r + dr, c + dc


def neighbors8(r: int, c: int):
    for dr, dc in DIRS8:
        yield r + dr, c + dc
