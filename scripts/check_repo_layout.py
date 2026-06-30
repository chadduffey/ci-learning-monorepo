"""Repository shape checks used by CI and local smoke tests."""

from __future__ import annotations

from pathlib import Path


REQUIRED_PATHS = [
    "apps/api/Dockerfile",
    "apps/api/.dockerignore",
    "apps/api/src/api_service/server.py",
    "apps/api/tests/test_server.py",
    "apps/web/Dockerfile",
    "apps/web/.dockerignore",
    "apps/web/package.json",
    "apps/web/src/server.js",
    "apps/worker/Dockerfile",
    "apps/worker/.dockerignore",
    "apps/worker/src/worker_service/worker.py",
    "apps/worker/tests/test_worker.py",
    "infra/k8s/base/kustomization.yaml",
    "infra/k8s/overlays/ci/kustomization.yaml",
    "infra/terraform/main.tf",
    ".github/workflows/ci.yml",
    ".github/workflows/containers.yml",
    ".github/workflows/k8s-preview.yml",
]


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    missing = [path for path in REQUIRED_PATHS if not (root / path).exists()]
    if missing:
        print("Missing required lab files:")
        for path in missing:
            print(f"- {path}")
        return 1

    print(f"Repository layout OK: {len(REQUIRED_PATHS)} required paths found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
