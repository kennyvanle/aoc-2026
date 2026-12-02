"""Advent of Code 2026 - Day 1
https://adventofcode.com/2026/day/1
"""
from aoc import *


def parse(data: str):
    return lines(data)


def part1(data: str):
    items = parse(data)
    top3 = Counter(items).most_common(3)
    print(f"Top 3 most common items: {top3}")
    product = 1
    for item, _ in top3:
        product *= int(item)
    return product


def part2(data: str):
    items = parse(data)
    bottom3 = Counter(items).most_common()[:-4:-1]
    print(f"Bottom 3 least common items: {bottom3}")
    product = 1
    for item, _ in bottom3:
        product *= int(item)
    return product

