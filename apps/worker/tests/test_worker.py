from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from worker_service.worker import build_report, load_jobs, summarize_jobs


class WorkerTests(unittest.TestCase):
    def test_summarize_jobs_counts_statuses(self) -> None:
        jobs = [
            {"status": "processed", "duration_ms": 10},
            {"status": "processed", "duration_ms": 20},
            {"status": "failed", "duration_ms": 30},
        ]

        summary = summarize_jobs(jobs)

        self.assertEqual(summary["total"], 3)
        self.assertEqual(summary["processed"], 2)
        self.assertEqual(summary["failed"], 1)
        self.assertEqual(summary["average_ms"], 20)

    def test_empty_jobs_are_safe(self) -> None:
        self.assertEqual(
            summarize_jobs([]),
            {"total": 0, "processed": 0, "failed": 0, "average_ms": 0},
        )

    def test_load_jobs_requires_array(self) -> None:
        with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8") as handle:
            json.dump({"not": "an array"}, handle)
            path = handle.name

        with self.assertRaises(ValueError):
            load_jobs(path)

    def test_report_is_stable_json(self) -> None:
        report = build_report([{"status": "processed", "duration_ms": 10}])

        self.assertEqual(report, '{"average_ms": 10, "failed": 0, "processed": 1, "total": 1}')


if __name__ == "__main__":
    unittest.main()
