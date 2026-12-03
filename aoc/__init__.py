"""Advent of Code 2026 helpers: scaffolding, input download and runner."""

from pathlib import Path

YEAR = 2026
LAST_DAY = 12
ROOT = Path(__file__).resolve().parent.parent
DAYS_DIR = ROOT / "days"


def day_dir(day: int) -> Path:
    return DAYS_DIR / f"day{day:02d}"
