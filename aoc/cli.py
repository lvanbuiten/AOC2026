"""Command line: `aoc new N`, `aoc fetch N`, `aoc run N`."""

import argparse
import importlib
import sys
import time

from aoc import DAYS_DIR, LAST_DAY, ROOT, day_dir, templates
from aoc.fetch import fetch_input


def new_day(day: int, download: bool) -> None:
    folder = day_dir(day)
    folder.mkdir(parents=True, exist_ok=True)
    (DAYS_DIR / "__init__.py").touch()
    (folder / "__init__.py").touch()
    for name, template in (
        ("solution.py", templates.SOLUTION),
        ("test_solution.py", templates.TEST),
    ):
        path = folder / name
        if path.exists():
            print(f"Keeping existing {path.relative_to(ROOT)}")
        else:
            path.write_text(template.format(day=day))
            print(f"Created {path.relative_to(ROOT)}")
    if download:
        fetch_input(day)


def run_day(day: int, input_file: str | None) -> None:
    folder = day_dir(day)
    path = folder / (input_file or "input.txt")
    if not path.exists():
        raise SystemExit(f"{path.relative_to(ROOT)} not found, try `aoc fetch {day}`")
    data = path.read_text()
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    module = importlib.import_module(f"days.day{day:02d}.solution")

    for part in ("part1", "part2"):
        start = time.perf_counter()
        try:
            result = getattr(module, part)(data)
        except NotImplementedError:
            print(f"Day {day} {part}: not implemented yet")
            continue
        elapsed = (time.perf_counter() - start) * 1000
        print(f"Day {day} {part}: {result}  ({elapsed:.1f} ms)")


def day_number(value: str) -> int:
    day = int(value)
    if not 1 <= day <= LAST_DAY:
        raise argparse.ArgumentTypeError(f"day must be between 1 and {LAST_DAY}")
    return day


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code 2026 helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="scaffold a day and download its input")
    p_new.add_argument("day", type=day_number)
    p_new.add_argument("--no-download", action="store_true", help="skip input download")

    p_fetch = sub.add_parser("fetch", help="download a day's input")
    p_fetch.add_argument("day", type=day_number)
    p_fetch.add_argument("--force", action="store_true", help="re-download even if cached")

    p_run = sub.add_parser("run", help="run a day's solution on its input")
    p_run.add_argument("day", type=day_number)
    p_run.add_argument("-i", "--input", help="input file inside the day folder (default input.txt)")

    args = parser.parse_args()
    if args.command == "new":
        new_day(args.day, download=not args.no_download)
    elif args.command == "fetch":
        fetch_input(args.day, force=args.force)
    elif args.command == "run":
        run_day(args.day, args.input)


if __name__ == "__main__":
    main()
