"""Download puzzle input (once, cached in days/dayNN/input.txt)."""

import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from aoc import ROOT, YEAR, day_dir

SESSION_FILE = ROOT / ".session"
# Puzzles unlock at midnight EST (UTC-5).
UNLOCK_TZ = timezone(timedelta(hours=-5))
DEFAULT_USER_AGENT = "AOC2026-python-scaffold (urllib)"


def unlock_time(day: int) -> datetime:
    return datetime(YEAR, 12, day, tzinfo=UNLOCK_TZ)


def read_session() -> str:
    token = os.environ.get("AOC_SESSION")
    if not token and SESSION_FILE.exists():
        token = SESSION_FILE.read_text().strip()
    if not token:
        raise SystemExit(
            "No AoC session cookie found. Put it in .session (repo root) "
            "or export AOC_SESSION=..."
        )
    return token


def fetch_input(day: int, force: bool = False) -> Path:
    target = day_dir(day) / "input.txt"
    if target.exists() and not force:
        print(f"Input for day {day} already present: {target.relative_to(ROOT)}")
        return target

    now = datetime.now(timezone.utc)
    if now < unlock_time(day):
        raise SystemExit(
            f"Day {day} unlocks at {unlock_time(day).astimezone():%Y-%m-%d %H:%M %Z}, "
            "not downloading yet."
        )

    request = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={read_session()}",
            "User-Agent": os.environ.get("AOC_USER_AGENT", DEFAULT_USER_AGENT),
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read().decode()
    except urllib.error.HTTPError as exc:
        hint = " (session cookie expired or invalid?)" if exc.code in (400, 401, 500) else ""
        raise SystemExit(f"Download failed: HTTP {exc.code}{hint}") from exc

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(data)
    print(f"Downloaded input for day {day}: {target.relative_to(ROOT)}")
    return target
