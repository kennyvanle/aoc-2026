# Advent of Code 2026 (Python)

Standard library only, no installs needed (Python 3.10+).

## One-time setup (optional, for auto-downloading inputs)

```bash
cp .env.example .env
```

Then put your `session` cookie from adventofcode.com into `AOC_SESSION` in `.env`.
Without it, just paste your input into `inputs/dayNN.txt`.

## Daily workflow

1. `python run.py --new` creates `days/dayNN.py` for today and downloads the input.
2. Paste the puzzle's example into `EXAMPLE` and its answer into `EXAMPLE_PART1`.
3. Write `part1` (and later `part2`) in `days/dayNN.py`.
4. `python run.py` checks the example (✅/❌), then prints the answer for your real input.

Other options: `python run.py 5` (a specific day), `-p 1` (one part), `-e` (example only).

## Tests

```bash
python3 -m pytest              # every day's example answers + your own tests
python3 -m pytest -k day03     # just one day
```

`tests/test_examples.py` checks each day's `EXAMPLE` against `EXAMPLE_PART1`/`EXAMPLE_PART2`
(skipped until you fill them in). For extra cases, write `test_*` functions right in
`days/dayNN.py`; pytest picks them up. Install pytest with `pip install -r requirements.txt` if needed.

## Helpers (`aoc.py`, already imported in every day)

- `ints(s)`: every integer in a string, negatives included
- `lines(s)`, `blocks(s)`: split into lines / blank-line-separated chunks
- `grid(s)`: `{(row, col): char}`, plus `neighbors4`, `neighbors8`, `DIRS4`, `DIRS8`
- Re-exported: `Counter`, `defaultdict`, `deque`, `cache`, `heappush/heappop`,
  `combinations`, `permutations`, `product`, `gcd`, `lcm`, `prod`, `re`

Inputs and `.env` are gitignored (AoC asks that inputs not be shared publicly).
