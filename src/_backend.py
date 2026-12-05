"""Make `backend/` importable from the option files. Imported, never run."""

from __future__ import annotations

import importlib.util
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"

if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))   # -> `import app.…`

# Chart style names fonts (e.g. Segoe UI) that may be absent; matplotlib falls
# back fine but logs one warning per lookup, which floods a terminal.
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)


def agent(name: str):
    """Load `backend/agent/<name>.py`.

    The agent folder is plain scripts copied onto devices, not a package,
    so it is loaded by path rather than put on `sys.path`.
    """
    path = BACKEND / "agent" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"agent_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ask(prompt: str, default: str = "") -> str:
    """Read one answer from the terminal; Enter keeps `default`."""
    hint = f" [{default}]" if default else ""
    try:
        answer = input(f"{prompt}{hint}: ").strip()
    except EOFError:                 # piped input ran out
        answer = ""
    return answer or default
