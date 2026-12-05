"""Small helpers more than one part of the app needs.

Kept dependency-free (stdlib only) so any module can import it without
pulling in the SSH, broker or database layers.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit


def as_text(value: Any) -> str:
    """`None` -> `""`, bytes decoded as UTF-8 (lossy), anything else `str()`."""
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    return str(value)


def sha256_file(path: Path) -> str:
    """Hex SHA-256 of a file, read in 1 MiB chunks."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def url_host(url: str) -> str:
    """The host part of a URL such as `amqp://user:pw@10.0.0.5:5672/`, or `""`."""
    try:
        return urlsplit(url).hostname or ""
    except ValueError:
        return ""
