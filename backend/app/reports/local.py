"""Chart a result directory that is already on this machine.

`routers/reports.py::analyze` is this plus an SFTP pull: it fetches a device's
result directory into a staging folder and then does exactly what
`analyse_dir` does here. Sharing `render` keeps the two from drawing different
charts out of the same logs, and the report lands in the same `reports/` folder,
so one made from the command line shows up in the Visual tab's History too.
"""

from __future__ import annotations

import shutil
from datetime import datetime
from pathlib import Path
from typing import Any

from . import charts as chartmod
from . import parse as parsemod
from . import store


def render(
    source: Path,
    out_dir: Path,
    views: dict[str, chartmod.View] | None = None,
    window: chartmod.Window | None = None,
) -> tuple[Any, list[Any], list[Any], list[str]]:
    """Parse `source` and draw its charts into `out_dir`.

    CPU-bound (matplotlib): the API calls this from a worker thread.
    """
    parsed = parsemod.parse_tree(source)
    # `source_dir` lets the renderer recognise one of the server's own result
    # directories and draw the guide's catalogue against its real schema,
    # instead of the file-by-file view the schema-blind parser can offer.
    drawn, tiles, notes = chartmod.render(
        parsed, out_dir, source_dir=source, views=views, window=window
    )
    return parsed, drawn, tiles, notes


def analyse_dir(
    source: Path,
    case_name: str = "",
    window_start: float | None = None,
    window_end: float | None = None,
) -> store.Report:
    """Chart a local result directory and save it as a report.

    Raises `NotADirectoryError` / `FileNotFoundError` for a bad path and
    `ValueError` when the directory holds nothing readable.
    """
    source = Path(source).expanduser().resolve()
    if not source.exists():
        raise FileNotFoundError(f"{source} does not exist")
    if not source.is_dir():
        raise NotADirectoryError(f"{source} is a file — pick the directory the run wrote")

    window = chartmod.Window.of(window_start, window_end)
    when = datetime.now()
    report_id = store.report_id(case_name, when)
    directory = store.report_dir(report_id)
    if directory.exists():
        # Same case name inside the same minute: a re-run replaces it, as in the API.
        shutil.rmtree(directory, ignore_errors=True)

    parsed, drawn, tiles, notes = render(source, directory / store.IMG_DIR, None, window)
    if not parsed.read_files:
        shutil.rmtree(directory, ignore_errors=True)
        raise ValueError(f"{source} has no readable result files")
    kept, kept_bytes = store.keep_logs(report_id, source)

    report = store.Report(
        id=report_id,
        case_name=case_name.strip() or "untitled",
        created_at=when.isoformat(timespec="seconds"),
        label=when.strftime(store.LABEL_FORMAT),
        rendered_at=when.isoformat(timespec="seconds"),
        device_id="local",
        device_name="this machine",
        source_path=str(source),
        charts=[dict(c.to_dict(), note="") for c in drawn],
        tiles=[t.to_dict() for t in tiles],
        files=[
            {"path": f.path, "bytes": f.bytes, "lines": f.lines,
             "matches": f.matches, "kind": f.kind}
            for f in parsed.read_files
        ],
        metrics=[m.name for m in parsed.ranked()],
        warnings=list(parsed.warnings) + list(notes),
        window={} if window.whole else window.to_dict(),
        pulled={"files": len(parsed.read_files), "kept": kept, "kept_bytes": kept_bytes},
    )
    return store.write(report)
