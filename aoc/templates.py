"""File templates for a new day."""

SOLUTION = '''\
"""Advent of Code 2026 - Day {day}: https://adventofcode.com/2026/day/{day}"""


def parse(data: str) -> list[str]:
    return data.strip().splitlines()


def part1(data: str) -> int:
    lines = parse(data)
    raise NotImplementedError


def part2(data: str) -> int:
    lines = parse(data)
    raise NotImplementedError
'''

TEST = '''\
"""Day {day}: paste the example(s) from the puzzle and fill in the expected answers.

A case with expected value None is skipped, so part 2 stays quiet until you get there.
Add as many (input, expected) cases as you like, e.g. edge cases you work out yourself.
"""

import pytest

from days.day{day:02d}.solution import part1, part2

EXAMPLE = """\\
"""

PART1_CASES = [
    # (input, expected)
    (EXAMPLE, None),
]

PART2_CASES = [
    (EXAMPLE, None),
]


def _check(func, data, expected):
    if expected is None:
        pytest.skip("expected answer not filled in yet")
    assert func(data) == expected


@pytest.mark.parametrize(("data", "expected"), PART1_CASES)
def test_part1(data, expected):
    _check(part1, data, expected)


@pytest.mark.parametrize(("data", "expected"), PART2_CASES)
def test_part2(data, expected):
    _check(part2, data, expected)
'''
