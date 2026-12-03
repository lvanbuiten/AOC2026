# AOC2026
Advent of Code 2026 - Python

12 puzzles (Day 1 to Day 12), unlocking daily at midnight EST (06:00 CET).

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

To download inputs, store your session cookie (the `session` cookie from adventofcode.com,
via your browser's dev tools) in `.session` in the repo root, or export `AOC_SESSION`.
Optionally set `AOC_USER_AGENT` to include your contact info, as the AoC author requests for tools.

`.session` and all `input.txt` files are gitignored: puzzle inputs must not be published.

## Daily workflow

```bash
uv run aoc new 3              # create days/day03/ (solution.py, test_solution.py) + download input
# paste the example and expected answer(s) into days/day03/test_solution.py
uv run pytest days/day03      # run the example checks (cases with expected=None are skipped)
# implement part1/part2 in days/day03/solution.py until the tests pass
uv run aoc run 3              # run on the real input and print the answers
```

Other commands:

```bash
uv run aoc fetch 3 [--force]  # (re)download the input only
uv run aoc run 3 -i other.txt # run on another file in the day folder
uv run pytest                 # run the tests for all days
```

## Layout

```
aoc/            helper CLI (scaffold, download, run)
days/dayNN/
  solution.py       part1(data) / part2(data), data is the raw input as a string
  test_solution.py  example input + expected answers
  input.txt         your puzzle input (gitignored)
```
