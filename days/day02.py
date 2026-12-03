"""Advent of Code 2026 - Day 2
https://adventofcode.com/2026/day/2
"""
from aoc import *


def parse(data: str):
    return lines(data)


def distance(program: str) -> int:
    """Total distance the robot travels following one program (your Part 1 logic)."""
    arr = ['r','o','y','g','b','v']
    pointer = 0
    counter = 0
    for item in program:
        if arr[pointer] == item:
            counter += len(arr)
        while pointer < len(arr) and arr[pointer] != item:
            pointer = (pointer + 1) % len(arr)
            counter += 1
    return counter


def part1(data: str):
    items = parse(data)
    return distance(items[0])


def part2(data: str):
    items = parse(data)
    program = items[0]

    counts = {}
    for letter in program:
        counts[letter] = counts.get(letter, 0) + 1

    rearranged = ""
    for letter in "rvbgyo":
        rearranged += letter * counts.get(letter, 0)

    return distance(rearranged)
