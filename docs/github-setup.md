# GitHub Setup Checklist

This lab gets much more interesting once GitHub blocks merges until CI passes.

## First Push

```powershell
git add .
git commit -m "Create CI learning monorepo"
git branch -M main
git remote add origin https://github.com/YOUR_USER/ci-learning-monorepo.git
git push -u origin main
```

After the first push, open the repository on GitHub and confirm that the Actions tab is enabled.

## Repository Settings

Recommended settings:

- Actions permissions: allow all actions and reusable workflows.
- Workflow permissions: read repository contents and write packages.
- Pull request settings: require a pull request before merging.
- Branch protection for `main`: require status checks before merging.
- Merge strategy: squash merge is easiest for a practice repo.

Recommended required checks after they have appeared at least once:

- `CI Complete`
- `Containers`
- `Kubernetes Preview`

## GitHub Container Registry

The `Containers` workflow can push to `ghcr.io` on `main`, tags, or manual dispatch.

Images use this naming pattern:

```text
ghcr.io/OWNER/REPO/api
ghcr.io/OWNER/REPO/web
ghcr.io/OWNER/REPO/worker
```

If a package is private, go to the package settings and connect it to the repository.

## Real Cluster Option

The default Kubernetes workflow uses `kind`, so it creates a temporary cluster inside the GitHub runner. That is perfect for learning because it requires no cloud credentials.

When you are ready for a more realistic deployment path, add a separate workflow that uses GitHub Environments and OpenID Connect to authenticate to a cloud provider. Keep that workflow manual at first, and require environment approval before it can deploy.

## Quick test

Test of branch protections.
