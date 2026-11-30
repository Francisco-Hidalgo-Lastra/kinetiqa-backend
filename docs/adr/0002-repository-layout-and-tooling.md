# 2. Repository layout and tooling

Status: accepted

## Context

The API and the worker share database models, settings and the S3 client. They deploy as separate containers but change together.

## Decision

One repository and one Python package, `kinetiqa_backend`, with three subpackages:

- `api`: FastAPI routes and request handling
- `worker`: the queue consumer and ffmpeg code
- `core`: settings, models and clients that both use

Terraform lives in `infra/` in the same repository.

Tooling:

- uv manages Python versions, dependencies and the lockfile (`uv.lock`).
- ruff lints and formats.
- mypy checks types in strict mode.
- pytest runs the tests.

Work happens on branches and merges into `main` through pull requests. `main` is protected and requires CI to pass. Commit messages follow Conventional Commits (`feat:`, `fix:`, `chore:`).

## Reasons

- A change to a model and the code that uses it land in one pull request, so the two services never disagree about the schema.
- uv installs from the lockfile in seconds, which keeps CI and Docker builds fast and repeatable.
- ruff replaces flake8, isort and black with one tool.

## Alternatives

- One repository per service would add a shared library to version and publish, for two services owned by one person.
- Poetry was the common choice before uv. It does the same job but resolves and installs more slowly.

## Consequences

- The API and worker images are built from the same Dockerfile and differ only in their start command.
