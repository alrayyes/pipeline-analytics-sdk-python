# Contributing

## Requirements

- Python 3.12 or later.
- [uv](https://docs.astral.sh/uv/) for the environment and lockfile.
- [lefthook](https://github.com/evilmartians/lefthook) and
  [bun](https://bun.sh) (for commitlint). `bun install` then
  `lefthook install` once, after cloning.
- [Docker](https://www.docker.com/), for gitleaks: the hooks run it from the image
  pinned in `.github/workflows/gitleaks.yml` through `scripts/hook-tool.sh`, so
  nothing else is installed and the hook fails if Docker is missing. It scans
  for secrets in the pre-commit and pre-push hooks and in CI.

## Building and testing

```sh
uv sync --all-groups
uv run pytest
uv run ruff format --check .
uv run ruff check .
uv run mypy .
uv run bandit -r src/pipeline_analytics -x src/pipeline_analytics/_generated
uv run pip-audit
uv run mutmut run
```

`lefthook run pre-push` runs the fast subset of the above (format, lint,
type check, tests) and a gitleaks scan of the whole history before every push; mutation testing runs in CI, not the
hook, since a full `mutmut run` is too slow for every push.

Two jobs share the dependency audit, both through
[advisory-scan](https://github.com/alrayyes/advisory-scan). The `audit` job
runs on a pull request that changes `pyproject.toml` or `uv.lock`,
audits the head and the base, and fails only on advisories the pull request
adds. So an advisory published overnight doesn't turn unrelated pull requests
red. `advisory-scan.yml` audits `main` daily, on every push that changes those
files, and on demand, and keeps one open issue titled "Dependency advisories".
It closes that issue when the audit is clean. There's no ignore list: an
advisory with no fix stays in that issue until one ships.

No pre-push hook runs the audit: it would fail every push the day an
advisory lands on `main`, whatever the push changed. CI owns the gate. To
check by hand, run `uv run pip-audit`.

## Docs and reports

The API reference is built with mkdocs from the docstrings, and the test and
coverage reports are laid out beside it. Both run on every pull request in
CI, so a broken step fails before the merge. To do the same locally:

```sh
uv run pytest --cov=pipeline_analytics --cov-report=xml --cov-report=html \
  --junitxml=junit.xml -o junit_family=legacy
uv run mkdocs build --strict --site-dir site/docs
./hack/assemble-reports.sh . site/reports
```

Only a push to `main` deploys the result to GitHub Pages, as one site, and
then fetches the live `coverage.xml` to check it is being served.

## Regenerating the client

`src/pipeline_analytics/_generated/` is generated from `openapi/openapi.yaml`
by [openapi-python-client](https://github.com/openapi-generators/openapi-python-client)
— never hand-edit it. The spec itself is pinned to a commit of
[alrayyes/pipeline-analytics](https://github.com/alrayyes/pipeline-analytics)
recorded in `openapi/SPEC_COMMIT`; `.github/workflows/regenerate.yml` bumps
that pin weekly and opens a pull request when pipeline-analytics' spec has
moved. To do it by hand:

```sh
./hack/fetch-spec.sh
uv run openapi-python-client generate --path openapi/openapi.yaml \
  --meta none --output-path src/pipeline_analytics/_generated --overwrite
```

Diff `openapi/openapi.yaml` (not the generated Python) to decide whether a
change needs a major, minor or patch bump — see the "Versioning tracks the
contract, not the commits": the spec's shape is the public interface, so a
removed or changed operation is a major bump and an added one is a minor.

## Commits and releases

Commit messages follow [Conventional
Commits](https://www.conventionalcommits.org/), linted by commitlint on
`commit-msg`. Merging to `main` is what
[release-please](https://github.com/googleapis/release-please) reads to
keep an open release pull request with the next version and changelog;
merging that pull request tags the release and, once tagged, publishes to
PyPI via Trusted Publishing.

## Dependabot merges

Dependabot pull requests arm auto-merge themselves, under `RELEASE_TOKEN`. A
merge made with the default `GITHUB_TOKEN` starts no workflows, so `main` would
get no CI run and a `fix:` bump no release. A run that Dependabot triggers can't
read Actions secrets, so the repository holds `RELEASE_TOKEN` twice: under
Settings → Secrets and variables → Actions, and again under Dependabot. Rotate
both together.

`.github/scripts/auto-merge-token.test.sh` runs in the `changes` job. It fails
when a `*auto-merge.yml` workflow has no `gh pr merge` or `gh api …/merge` step
it recognises, or when such a step doesn't set `GH_TOKEN` to `RELEASE_TOKEN`. It
reads text, not YAML, so it guards against the usual slip and proves nothing
more.

## Branching

Every change lands through a pull request; nothing is pushed straight to
`main`.
