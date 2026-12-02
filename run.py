"""Advent of Code 2026 runner.

    python run.py            # run today's puzzle
    python run.py 3          # run day 3
    python run.py 3 -p 1     # only part 1
    python run.py 3 --new    # create days/day03.py + tests/test_day03.py and fetch input

Example tests live in tests/ and run with: python3 -m pytest
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).parent
DAYS = ROOT / "days"
INPUTS = ROOT / "inputs"
TESTS = ROOT / "tests"
TEMPLATES = ROOT / "templates"
sys.path.insert(0, str(ROOT))


def load_env() -> None:
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def today() -> int:
    # Puzzles unlock at midnight US Eastern (UTC-5).
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-5)))
    return now.day if now.month == 12 else 1


def input_path(day: int) -> Path:
    return INPUTS / f"day{day:02d}.txt"


def fetch_input(day: int) -> None:
    path = input_path(day)
    if path.exists():
        return
    token = os.environ.get("AOC_SESSION")
    if not token:
        print(f"No AOC_SESSION in .env - paste your input into {path.relative_to(ROOT)} manually.")
        path.parent.mkdir(exist_ok=True)
        path.touch()
        return
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={token}",
            "User-Agent": os.environ.get("AOC_USER_AGENT", "personal aoc runner (python urllib)"),
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            data = resp.read().decode()
    except Exception as e:  # noqa: BLE001
        print(f"Couldn't fetch input for day {day}: {e}")
        return
    path.parent.mkdir(exist_ok=True)
    path.write_text(data)
    print(f"Downloaded input -> {path.relative_to(ROOT)}")


def new_day(day: int) -> None:
    for folder, name, template in [
        (DAYS, f"day{day:02d}.py", "day.py.tmpl"),
        (TESTS, f"test_day{day:02d}.py", "test_day.py.tmpl"),
    ]:
        folder.mkdir(exist_ok=True)
        path = folder / name
        if path.exists():
            print(f"{path.relative_to(ROOT)} already exists")
            continue
        text = (TEMPLATES / template).read_text()
        path.write_text(text.replace("{day}", str(day)).replace("{dd}", f"{day:02d}"))
        print(f"Created {path.relative_to(ROOT)}")
    fetch_input(day)
    print(f"https://adventofcode.com/{YEAR}/day/{day}")


def timed(fn, data):
    start = time.perf_counter()
    result = fn(data)
    return result, (time.perf_counter() - start) * 1000


def run(day: int, parts: list[int]) -> None:
    if not (DAYS / f"day{day:02d}.py").exists():
        new_day(day)
    mod = importlib.import_module(f"days.day{day:02d}")
    path = input_path(day)
    if not path.exists() or not path.read_text().strip():
        fetch_input(day)
    data = path.read_text() if path.exists() else ""
    if not data.strip():
        print(f"No input yet - paste it into {path.relative_to(ROOT)}")
        return
    print(f"--- Day {day} ---")
    for p in parts:
        got, ms = timed(getattr(mod, f"part{p}"), data)
        print(f"Part {p}: {got!r}  [{ms:.1f} ms]")


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description="Advent of Code 2026 runner")
    ap.add_argument("day", nargs="?", default=None, help="day number, or a file like days/day03.py")
    ap.add_argument("-p", "--part", type=int, choices=[1, 2])
    ap.add_argument("--new", action="store_true", help="scaffold the day and fetch input")
    args = ap.parse_args()
    digits = re.findall(r"\d+", Path(args.day).name) if args.day else []
    day = int(digits[-1]) if digits else today()
    if args.new:
        new_day(day)
    else:
        run(day, [args.part] if args.part else [1, 2])


if __name__ == "__main__":
    main()
