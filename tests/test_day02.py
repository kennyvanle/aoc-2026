"""Tests for Day 2. Run with: python3 -m pytest tests/test_day02.py"""
import pytest

from days.day02 import part1, part2


# Each robot program and the total distance it travels.
@pytest.mark.parametrize(
    "program, distance",
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1_example(program, distance):
    assert part1(program) == distance


# Each original program and the total distance of its best rearrangement.
@pytest.mark.parametrize(
    "program, distance",
    [
        ("rybryb", 32),  # rearranged into rrbbyy
        ("vrvbvg", 33),  # rearranged into rvvvbg
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2_example(program, distance):
    assert part2(program) == distance
