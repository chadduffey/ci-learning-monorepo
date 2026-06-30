# CI Learning Monorepo

This repository is a deliberately overbuilt CI/CD practice lab. It is small enough to understand, but it has enough moving parts to feel like a real work monorepo:

- multiple services in different runtimes
- unit tests and build checks
- Docker image builds
- Kubernetes manifests with a `kind` preview deployment
- Terraform-style infrastructure validation
- path-based CI gates
- PR labels, CODEOWNERS, Dependabot, and branch-protection-friendly aggregate checks
- manual "break this stage" drills for troubleshooting practice

The goal is not to ship a product. The goal is to practice reading CI failures, understanding dependency chains, fixing broken builds, and learning how deployment automation hangs together.

## Repository Layout

```text
apps/
  api/       Python HTTP API
  web/       Node.js HTTP web service
  worker/    Python batch worker
infra/
  k8s/       Kustomize manifests for local/CI Kubernetes deployment
  terraform/ Terraform-style environment metadata and validation
scripts/     CI helper scripts and drill gates
.github/     GitHub Actions, Dependabot, labels, CODEOWNERS
docs/        Lab setup notes and troubleshooting drills
```

## Main Workflows

- `CI` runs tests, lint/build checks, workflow linting, Kubernetes manifest rendering, and Terraform validation.
- `Containers` builds each service image with Docker Buildx and can push images to GitHub Container Registry.
- `Kubernetes Preview` creates an ephemeral `kind` cluster, loads local images, deploys the monorepo stack, and smoke-tests the services.
- `PR Labels` labels pull requests by changed area.

## Local Quick Start

Run the checks that do not require Kubernetes or Terraform:

```powershell
python -m unittest discover -s apps/api/tests
python -m unittest discover -s apps/worker/tests
Push-Location apps/web; npm install; npm test; npm run lint; npm run build; Pop-Location
python scripts/check_repo_layout.py
```

If Docker is running, build the service images:

```powershell
docker build -t ci-lab-api:local apps/api
docker build -t ci-lab-web:local apps/web
docker build -t ci-lab-worker:local apps/worker
```

## GitHub Setup

1. Create a new GitHub repository and push this repo.
2. In GitHub, enable Actions for the repository.
3. In repository settings, set Actions workflow permissions to allow GitHub Actions to write packages if you want GHCR pushes.
4. Add branch protection for `main` after the first green run. Good required checks:
   - `CI Complete`
   - `Containers`
   - `Kubernetes Preview`
5. Use pull requests for all changes. The lab is most useful when branch protection blocks merges.

See [docs/github-setup.md](docs/github-setup.md) for a fuller setup checklist.

## Practice Drills

The `CI` workflow has a manual `drill` input. Run it from the Actions tab and choose a stage to intentionally fail:

- `unit-api`
- `unit-web`
- `unit-worker`
- `infra`
- `workflow-lint`

There are also hands-on break/fix exercises in [docs/exercises.md](docs/exercises.md).

## Public Repo Alternatives

If you want a larger upstream repo to fork later, compare this lab with:

- [`quipper/monorepo-deploy-actions`](https://github.com/quipper/monorepo-deploy-actions) for GitHub Actions plus Argo CD monorepo deployment ideas.
- [`GoogleCloudPlatform/microservices-demo`](https://github.com/GoogleCloudPlatform/microservices-demo) for a larger Kubernetes microservices demo.
- [`cloudposse-archives/example-monorepo`](https://github.com/cloudposse-archives/example-monorepo) for an archived but still useful monorepo CI/CD pattern.

Those are useful references, but this repo is intentionally yours: you can break it freely, add fake production rules, and shape it around the CI skills you want to build.
