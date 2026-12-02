"""Checks every day's EXAMPLE against its EXAMPLE_PART1 / EXAMPLE_PART2.

Days with no example pasted in, or no expected answer set yet, are skipped.
"""
import importlib
from pathlib import Path

import pytest

DAYS = sorted(p.stem for p in (Path(__file__).parent.parent / "days").glob("day*.py"))


@pytest.mark.parametrize("part", [1, 2])
@pytest.mark.parametrize("day", DAYS)
def test_example(day, part):
    mod = importlib.import_module(f"days.{day}")
    expected = getattr(mod, f"EXAMPLE_PART{part}", None)
    if not mod.EXAMPLE.strip() or expected is None:
        pytest.skip("no example / expected answer yet")
    assert getattr(mod, f"part{part}")(mod.EXAMPLE) == expected
