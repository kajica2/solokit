# Docs site (GitHub Pages)

The user-facing documentation is published to GitHub Pages via MkDocs-material.

- **Live site:** <https://kajica2.github.io/solokit/>
- **Source:** `docs/` + `mkdocs.yml` (in this repo)
- **Deployed branch:** `gh-pages` (rendered HTML, no source)
- **Theme:** mkdocs-material 9.x (light/dark toggle, search, top-nav tabs)

## How it was deployed

Built locally and pushed the rendered `site/` directory to the `gh-pages`
branch using MkDocs's built-in `gh-deploy` command:

```bash
pip install -e ".[docs]"
mkdocs gh-deploy --force --clean --strict
```

This bypasses the GitHub Actions workflow file entirely. Works with a
basic OAuth token that only has the `repo` scope.

## How to update the docs

1. Edit the markdown under `docs/` or the `mkdocs.yml` config.
2. Run `mkdocs serve` to preview locally at <http://127.0.0.1:8000/>.
3. When happy, re-run `mkdocs gh-deploy --force --clean --strict`.

The whole site rebuilds in ~0.2s and the push takes ~10s. GitHub Pages
rebuilds the public site from the new `gh-pages` commit within ~10s.

## Optional: enable auto-rebuild on push

If you want every commit to `master` to auto-rebuild the docs (no
manual `mkdocs gh-deploy` step), add the GitHub Actions workflow file
`.github/workflows/docs.yml` (already written, sitting in the working
tree at `/Users/kajicadjuric/Documents/research/solokit/.github/workflows/docs.yml`).

**Why isn't it committed yet?** GitHub protects workflow files
(`.github/workflows/*.yml`) — pushing them requires the OAuth token to
have the `workflow` scope, which the `gh` CLI's default OAuth flow
doesn't grant. Both `git push` and the Contents API refuse the file
without that scope. See `CI_SETUP.md` for the same story on the CI
workflow file.

### Easiest: add the workflow file via the web UI

1. Go to <https://github.com/kajica2/solokit/tree/master/.github>
2. If `.github/workflows/` doesn't exist, create the directory
   (Add file → Create new file → type `workflows/docs.yml` as the path).
3. Click "Add file" → "Create new file" with the name
   `.github/workflows/docs.yml`.
4. Paste the contents of the local
   `.github/workflows/docs.yml`.
5. Commit directly to master.

GitHub will pick it up automatically. Next push to `master` that
changes `docs/`, `mkdocs.yml`, `pyproject.toml`, or the workflow file
itself will rebuild the site via `actions/deploy-pages@v4`.

### Alternative: re-authorize gh CLI with workflow scope

```bash
gh auth refresh -h github.com -s workflow
# browser opens, you confirm. Then:
cd /Users/kajicadjuric/Documents/research/solokit
git add .github/workflows/docs.yml
git -c user.name='Kajica Djuric' -c user.email='kai.djuric@gmail.com' \
    commit --author='Kajica Djuric <kai.djuric@gmail.com>' \
    -m "Add docs deploy GitHub Actions workflow"
git push origin master
```

### Alternative: PAT with workflow scope

```bash
# Generate a PAT at https://github.com/settings/tokens/new
# Scopes: repo, workflow
export GITHUB_TOKEN=ghp_xxxxxxxx
git remote set-url origin https://x-access-token:$GITHUB_TOKEN@github.com/kajica2/solokit.git
git add .github/workflows/docs.yml
git commit -m "Add docs deploy GitHub Actions workflow"
git push origin master
git remote set-url origin https://github.com/kajica2/solokit.git  # restore
unset GITHUB_TOKEN
```

## What the workflow does

`.github/workflows/docs.yml`:

1. Triggers on push to `master` (only when `docs/**`, `mkdocs.yml`,
   `pyproject.toml`, or the workflow file itself change) and on
   manual `workflow_dispatch`.
2. Spins up Python 3.12 + `mkdocs` + `mkdocs-material` only (no full
   solokit install — keeps CI fast).
3. Runs `mkdocs build --clean --strict` → `./site/`.
4. Uploads `./site/` as a Pages artifact.
5. Deploys via `actions/deploy-pages@v4` to the existing Pages
   environment (which is already configured to use the `gh-pages`
   branch + root).

Permissions are scoped (`contents: read`, `pages: write`, `id-token: write`)
so the workflow token can't push to other branches or modify the repo.

## When to use which approach

| Approach | Trigger | Trade-off |
|---|---|---|
| `mkdocs gh-deploy` (current) | Manual, from local dev machine | Simple, works with any OAuth scope, but requires a human to push |
| `actions/deploy-pages@v4` (GHA) | Every push to `master` | Set-and-forget, but needs `workflow` scope to add the file |
