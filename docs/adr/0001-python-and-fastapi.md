# 1. Python and FastAPI

Status: accepted

## Context

The service needs an HTTP API, a background worker that runs ffmpeg, and a database. The language should have strong demand in backend job listings. The candidates were Python with FastAPI, Java with Spring Boot, TypeScript with Node and Go.

## Decision

Python 3.13 with FastAPI. The data layer is SQLAlchemy 2.0 in async mode with the asyncpg driver, and Alembic manages migrations. Pydantic validates requests and settings.

## Reasons

- FastAPI builds the OpenAPI schema and the `/docs` page from type hints, so the API documentation can't drift from the code.
- The API spends its time waiting on Postgres and S3. Async handlers let one process serve other requests during that wait.
- The worker's job is to start ffmpeg and wait for it, which needs no async. It stays synchronous and simpler.
- Python is also the main language for AI and automation work, so the same skills carry over.

## Alternatives

- Spring Boot has the most backend job listings, but it brings a large framework to learn alongside AWS and Terraform.
- Go suits video and infrastructure work and compiles to one small binary, but it has fewer junior openings.
- Node with TypeScript would work. It offers no advantage here over Python, and Python covers the AI interest.

## Consequences

- mypy runs in strict mode to recover some of the safety a compiled language gives.
- CPU-heavy work never runs inside the API process. It goes to the worker.
