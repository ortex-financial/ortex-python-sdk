# Contributing

Thank you for your interest in the ORTEX Python SDK.

## Reporting a problem

Open a GitHub issue with the SDK version, the Python version, the call you made and the
response or traceback you got. Never include your API key. The `requestId` from an error
message helps us find the request on our side.

## Pull requests

Pull requests against the 1.x line are welcome: fixes, documentation and tests. Open an issue
first for anything larger than a fix so we can agree the shape before you spend time on it.

By opening a pull request, you agree that your contribution is licensed under the
[MIT License](LICENSE) that covers this project, and that you have the right to license it.

Version 2 is developed in a private repository and released here as one commit per release.
Its resource classes under `src/ortex/_generated/` are generated from the published API
specifications and cannot be edited by hand, so a pull request that changes them cannot be
merged. Please open an issue describing the change instead and we will carry it into the next
release.

## Development setup

```bash
uv sync --group dev
uv run ruff check . && uv run ruff format --check .
uv run mypy
uv run pytest
uv run python -m tools.docs_site
```

The GitHub workflow runs the tests on every supported Python version, and the other checks on
the oldest.

## Commit messages

Use Conventional Commits: `type(scope): subject`, for example `fix(core): honor Retry-After on
429`.
