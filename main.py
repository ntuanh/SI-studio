"""SI-studio command line.

    python main.py                          # pick an option from the menu
    python main.py profile_gflops --repeat 5  # run one option directly

Every `src/*.py` (except `_*.py`) is an option.
An option defines NAME, DESCRIPTION and `run(argv) -> int`; see src/README.md.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC))


def options() -> dict[str, object]:
    found = {}
    for path in sorted(SRC.glob("*.py")):
        if path.stem.startswith("_"):
            continue
        module = importlib.import_module(path.stem)
        if callable(getattr(module, "run", None)):
            found[path.stem] = module
    return dict(sorted(found.items(), key=lambda kv: getattr(kv[1], "ORDER", 100)))


def menu(found: dict[str, object]) -> object | None:
    print("\nSI-studio\n")
    keys = list(found)
    for i, key in enumerate(keys, 1):
        module = found[key]
        print(f"  {i}. {getattr(module, 'NAME', key):<16} {getattr(module, 'DESCRIPTION', '')}")
    print("  0. Exit\n")
    choice = input("Choose: ").strip()
    if choice in ("", "0", "q"):
        return None
    if choice.isdigit() and 1 <= int(choice) <= len(keys):
        return found[keys[int(choice) - 1]]
    return found.get(choice) or menu(found)


def main(argv: list[str]) -> int:
    found = options()
    if argv:
        name, rest = argv[0], argv[1:]
        if name in ("-h", "--help"):
            print(__doc__)
            print("Options:", ", ".join(found))
            return 0
        if name not in found:
            print(f"unknown option {name!r}; choose from: {', '.join(found)}")
            return 2
        return found[name].run(rest)

    module = menu(found)
    return module.run([]) if module else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        print()
        sys.exit(130)
