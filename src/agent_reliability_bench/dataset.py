from __future__ import annotations

import json
from pathlib import Path
from collections.abc import Iterator

from .models import BenchmarkTask


def load_jsonl(path: str | Path) -> Iterator[BenchmarkTask]:
    source = Path(path)
    with source.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                payload = json.loads(line)
                yield BenchmarkTask.model_validate(payload)
            except (json.JSONDecodeError, ValueError) as exc:
                raise ValueError(f"Invalid task at {source}:{line_number}: {exc}") from exc
