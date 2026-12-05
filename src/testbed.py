"""Open the urban edge testbed (a simulator that runs in the browser).

The page is backend/testbed/index.html. It is self-contained, so it opens
straight from disk; a running server also serves it at /testbed.
"""

from __future__ import annotations

import argparse
import webbrowser

from _backend import BACKEND

NAME = "Testbed"
DESCRIPTION = "Open the urban edge testbed simulator in the browser"
ORDER = 30

PAGE = BACKEND / "testbed" / "index.html"


def run(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="main.py testbed", description=DESCRIPTION)
    ap.add_argument("--print", action="store_true", help="only print where the page is")
    args = ap.parse_args(argv)

    if not PAGE.is_file():
        print(f"✗ {PAGE} is missing")
        return 1
    print(f"  page    {PAGE}")
    print("  server  http://127.0.0.1:8000/testbed  (when uvicorn is running)")
    if not args.print and not webbrowser.open(PAGE.as_uri()):
        print("✗ no browser found: open the page above by hand")
        return 1
    return 0
