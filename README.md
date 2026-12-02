# Advent of Code 2026 (Python)

Standard library only, no installs needed (Python 3.10+).

## One-time setup (optional, for auto-downloading inputs)

```bash
cp .env.example .env
```

Then put your `session` cookie from adventofcode.com into `AOC_SESSION` in `.env`.
Without it, just paste your input into `inputs/dayNN.txt`.

## Daily workflow (test-first)

1. `python3 run.py --new` creates `days/dayNN.py` (your solution) and
   `tests/test_dayNN.py` (its tests) for today, and downloads the input.
2. In `tests/test_dayNN.py`, paste the puzzle's example into `EXAMPLE`, put the example
   answer in `test_part1_example`, and delete its `@pytest.mark.skip` line.
3. `python3 -m pytest tests/test_dayNN.py` should fail (red). Write `part1` until it passes.
4. `python3 run.py` prints the answers for your real input.
5. Repeat for Part 2.

Other runner options: `python3 run.py 5` (a specific day), `-p 1` (one part only).

## Tests

```bash
python3 -m pytest                       # every day
python3 -m pytest tests/test_day03.py   # one day
python3 -m pytest -x                    # stop at the first failure
```

Tests only call `part1`/`part2` with puzzle text and check the answer, so you can
restructure the solution freely. Add more `test_*` functions to a day's test file for
extra cases. Install pytest with `pip install -r requirements.txt` if needed.

## Helpers (`aoc.py`, already imported in every day)

- `ints(s)`: every integer in a string, negatives included
- `lines(s)`, `blocks(s)`: split into lines / blank-line-separated chunks
- `grid(s)`: `{(row, col): char}`, plus `neighbors4`, `neighbors8`, `DIRS4`, `DIRS8`
- Re-exported: `Counter`, `defaultdict`, `deque`, `cache`, `heappush/heappop`,
  `combinations`, `permutations`, `product`, `gcd`, `lcm`, `prod`, `re`

Inputs and `.env` are gitignored (AoC asks that inputs not be shared publicly).
