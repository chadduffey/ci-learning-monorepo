from __future__ import annotations

import os

from worker_service import build_report, load_jobs


def main() -> int:
    jobs_file = os.getenv("JOBS_FILE", "/app/sample-jobs.json")
    jobs = load_jobs(jobs_file)
    print(build_report(jobs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
