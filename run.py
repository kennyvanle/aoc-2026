"""Advent of Code 2026 runner.

    python run.py            # run today's puzzle
    python run.py 3          # run day 3
    python run.py 3 -p 1     # only part 1
    python run.py 3 -e       # only the example (skip real input)
    python run.py 3 --new    # create days/day03.py and fetch input
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib
import os
import sys
import time
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).parent
DAYS = ROOT / "days"
INPUTS = ROOT / "inputs"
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
    DAYS.mkdir(exist_ok=True)
    sol = DAYS / f"day{day:02d}.py"
    if sol.exists():
        print(f"{sol.relative_to(ROOT)} already exists")
    else:
        sol.write_text((ROOT / "template.py").read_text().replace("{day}", str(day)))
        print(f"Created {sol.relative_to(ROOT)}")
    fetch_input(day)
    print(f"https://adventofcode.com/{YEAR}/day/{day}")


def timed(fn, data):
    start = time.perf_counter()
    result = fn(data)
    return result, (time.perf_counter() - start) * 1000


def run(day: int, parts: list[int], example_only: bool) -> None:
    if not (DAYS / f"day{day:02d}.py").exists():
        new_day(day)
    mod = importlib.import_module(f"days.day{day:02d}")
    print(f"--- Day {day} ---")
    for p in parts:
        fn = getattr(mod, f"part{p}")
        expected = getattr(mod, f"EXAMPLE_PART{p}", None)
        if mod.EXAMPLE.strip():
            got, ms = timed(fn, mod.EXAMPLE)
            if expected is None:
                status = "(no expected answer set)"
            elif got == expected:
                status = "✅"
            else:
                status = f"❌ expected {expected!r}"
            print(f"Part {p} example: {got!r} {status}  [{ms:.1f} ms]")
        if example_only:
            continue
        path = input_path(day)
        if not path.exists() or not path.read_text().strip():
            fetch_input(day)
        data = path.read_text() if path.exists() else ""
        if not data.strip():
            print(f"Part {p}: no input in {path.relative_to(ROOT)}")
            continue
        got, ms = timed(fn, data)
        print(f"Part {p}:         {got!r}  [{ms:.1f} ms]")


def main() -> None:
    load_env()
    ap = argparse.ArgumentParser(description="Advent of Code 2026 runner")
    ap.add_argument("day", nargs="?", type=int, default=None)
    ap.add_argument("-p", "--part", type=int, choices=[1, 2])
    ap.add_argument("-e", "--example", action="store_true", help="only run the example")
    ap.add_argument("--new", action="store_true", help="scaffold the day and fetch input")
    args = ap.parse_args()
    day = args.day or today()
    if args.new:
        new_day(day)
    else:
        run(day, [args.part] if args.part else [1, 2], args.example)


if __name__ == "__main__":
    main()
