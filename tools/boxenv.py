"""Shared helpers: find the repo, load .env, know the timezone. Stdlib only."""

from __future__ import annotations

import os
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(os.environ.get("BOX_ROOT", Path(__file__).resolve().parents[1]))
DATA = ROOT / "data"


def load_env() -> None:
    """Read KEY=VALUE lines from .env into the environment (existing values win)."""
    path = ROOT / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def tz() -> ZoneInfo:
    load_env()
    try:
        return ZoneInfo(os.environ.get("BOX_TZ") or "UTC")
    except Exception:
        return ZoneInfo("UTC")
