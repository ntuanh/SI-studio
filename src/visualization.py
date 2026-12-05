"""Chart a finished run's result directory (the Visual tab, from the terminal).

Logic lives in backend/app/reports/ — see local.py there.
"""

from __future__ import annotations

import argparse

from _backend import ask

NAME = "Visualization"
DESCRIPTION = "Chart a run's result directory into a report"
ORDER = 10


def run(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="main.py visualization", description=DESCRIPTION)
    ap.add_argument("directory", nargs="?", help="result directory the run wrote")
    ap.add_argument("--case", default=None, help="case-test name for the report")
    ap.add_argument("--window", nargs=2, type=float, metavar=("START", "END"),
                    help="only analyse START–END %% of the run, e.g. 5 95")
    args = ap.parse_args(argv)

    directory, case = args.directory, args.case
    if not directory:                       # opened from the menu: ask
        directory = ask("Result directory")
        if not directory:
            print("✗ no directory given")
            return 2
        case = case or ask("Case name", "untitled")
    start, end = args.window or (None, None)

    from app.reports.local import analyse_dir   # heavy import (matplotlib), only when used

    try:
        report = analyse_dir(directory, case or "", start, end)
    except (OSError, ValueError) as exc:
        print(f"✗ {exc}")
        return 1

    from app.reports.store import report_dir
    print(f"\n✓ {len(report.charts)} chart(s) from {len(report.files)} file(s)")
    print(f"  → {report_dir(report.id)}")
    for w in report.warnings:
        print(f"  ! {w}")
    return 0
