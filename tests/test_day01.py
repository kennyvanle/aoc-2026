"""Tests for Day 1. Run with: python3 -m pytest tests/test_day01.py"""
import pytest

from days.day01 import part1, part2

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part1_example():
    # The three most common IDs are 76, 57 and 43; 76 * 57 * 43 = 186276
    assert part1(EXAMPLE) == 186276


@pytest.mark.skip(reason="part 2 not unlocked yet")
def test_part2_example():
    assert part2(EXAMPLE) == None  # replace None with the puzzle's example answer
