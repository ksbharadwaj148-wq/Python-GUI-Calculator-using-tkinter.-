
"""JSON history for the calculator project ----------- json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DEFAULT_HISTORY_FILE = Path("history.json")


def load_history(path: Path = DEFAULT_HISTORY_FILE) -> list[dict[str, Any]]:
    """Load calculation history from a JSON file."""
    if not path.exists():
        return []

    try:
        raw = path.read_text(encoding="utf-8").strip()
        if not raw:
            return []
        data = json.loads(raw)
    except (OSError, json.JSONDecodeError):
        return []

    return data if isinstance(data, list) else []


def save_history(entries: list[dict[str, Any]], path: Path = DEFAULT_HISTORY_FILE) -> None:
    """Write calculation history entries to a JSON file."""
    path.write_text(json.dumps(entries, indent=2), encoding="utf-8")


def append_entry(
    expression: str,
    result: float,
    path: Path = DEFAULT_HISTORY_FILE,
) -> list[dict[str, Any]]:
    """Append one calculation record and persist it."""
    entries = load_history(path)
    entries.append({"expression": expression, "result": result})
    save_history(entries, path)
    return entries


def clear_history(path: Path = DEFAULT_HISTORY_FILE) -> None:
    """Clear saved calculation history."""
    save_history([], path)