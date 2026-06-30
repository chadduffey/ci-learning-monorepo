# CI Troubleshooting Exercises

Use these as deliberate practice. Make one change, open a PR, watch CI fail, then fix it.

## Beginner

1. Open a small documentation PR and run the `CI` workflow manually with `drill = unit-api`.
2. Break an API unit test by changing the default message in `apps/api/src/api_service/server.py`.
3. Add trailing whitespace in `apps/web/src/render.js` and watch the web lint job fail.
4. Change the worker test fixture so `processed` and `failed` counts are wrong.
5. Run the `CI` workflow manually with `drill = unit-api`, then inspect the failure.

## Intermediate

1. Change a Dockerfile port without changing the Kubernetes service target port.
2. Remove a readiness probe from a deployment and add a policy check to catch it.
3. Change `infra/terraform/main.tf` so the environment validation fails.
4. Make a PR that changes only `apps/web` and confirm that unrelated service jobs skip.

## Advanced

1. Add a fourth service and wire it through every workflow and Kustomize overlay.
2. Add a reusable workflow under `.github/workflows/reusable-service-ci.yml`.
3. Add a real staging environment protected by GitHub Environment approvals.
4. Add release tags and promote images by digest instead of tag.
5. Add a fake flaky test, then quarantine it behind a separate non-required check.

## Debugging Questions To Practice

- Which job failed first?
- Was it a source failure, test failure, dependency failure, infrastructure failure, or CI configuration failure?
- Did the workflow run because of the correct path filters?
- Is the failure reproducible locally?
- Is the failing check required by branch protection?
- Did the artifact, image tag, or deployed manifest contain the version you expected?
