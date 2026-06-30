from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any


def load_jobs(path: str | Path) -> list[dict[str, Any]]:
    with Path(path).open(encoding="utf-8") as handle:
        data = json.load(handle)

    if not isinstance(data, list):
        raise ValueError("jobs file must contain a JSON array")
    return data


def summarize_jobs(jobs: list[dict[str, Any]]) -> dict[str, Any]:
    if not jobs:
        return {"total": 0, "processed": 0, "failed": 0, "average_ms": 0}

    processed = sum(1 for job in jobs if job.get("status") == "processed")
    failed = sum(1 for job in jobs if job.get("status") == "failed")
    durations = [int(job.get("duration_ms", 0)) for job in jobs]

    return {
        "total": len(jobs),
        "processed": processed,
        "failed": failed,
        "average_ms": round(mean(durations), 2),
    }


def build_report(jobs: list[dict[str, Any]]) -> str:
    summary = summarize_jobs(jobs)
    return json.dumps(summary, sort_keys=True)
