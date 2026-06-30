"""Intentionally fail selected CI stages during manual troubleshooting drills."""

from __future__ import annotations

import os
import sys


def main() -> int:
    drill = (sys.argv[1] if len(sys.argv) > 1 else os.getenv("CI_DRILL", "none")).strip()
    stage = (sys.argv[2] if len(sys.argv) > 2 else os.getenv("CI_STAGE", "")).strip()

    if not stage:
        print("No CI stage supplied to drill gate.")
        return 2

    if drill in {"", "none"}:
        print(f"Drill gate open for stage {stage}.")
        return 0

    if drill in {stage, "all"}:
        print(f"Intentional drill failure for stage {stage}.")
        print("This is expected when manually running the CI workflow with a drill input.")
        return 42

    print(f"Drill {drill!r} does not target stage {stage}; continuing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
