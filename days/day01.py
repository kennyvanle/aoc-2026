"""Advent of Code 2026 - Day 1
https://adventofcode.com/2026/day/1
"""
from aoc import *


def parse(data: str):
    return lines(data)


def part1(data: str):
    items = parse(data)
    values = {}
    for item in items:
        if item in values:
            values[item] += 1
        else:
            values[item] = 1
        print(f"Item: {item}, Count: {values[item]}")
    return None


def part2(data: str):
    items = parse(data)
    return None

