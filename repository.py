from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "fanuc_parameters.jsonl"


@lru_cache(maxsize=1)
def load_parameters() -> tuple[dict[str, Any], ...]:
    records: list[dict[str, Any]] = []
    with DATA_FILE.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at line {line_number}: {exc}") from exc
    return tuple(records)


def get_parameter(parameter_no: int) -> dict[str, Any] | None:
    return next(
        (record for record in load_parameters() if record["parameter"]["parameter_no"] == parameter_no),
        None,
    )


def search_parameters(query: str, include_unresolved: bool = True) -> list[dict[str, Any]]:
    needle = query.casefold().strip()
    results: list[dict[str, Any]] = []
    for record in load_parameters():
        if not include_unresolved and record["parameter"]["status"] == "unresolved":
            continue
        haystack = " ".join(
            [
                str(record["parameter"]["parameter_no"]),
                record["parameter"]["name"] or "",
                record["description"]["summary"] or "",
                record["search"]["search_text"],
                *record["search"]["keywords"],
            ]
        ).casefold()
        if not needle or needle in haystack:
            results.append(record)
    return results
