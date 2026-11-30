# Design

This is the plan the code follows. Each decision gets an ADR in [adr/](adr/) when the phase that implements it lands.

## What the service does

A user signs in, asks the API for an upload URL and uploads a video straight to S3. The client then calls `POST /v1/videos/{id}/complete`. The API checks that the file exists and queues a transcode job. A worker downloads the original, converts it to a 480p MP4 with ffmpeg and stores the result. The client polls `GET /v1/videos/{id}` until the video is `ready`, then downloads the 480p copy from a presigned URL.

## Decisions

| Area | Decision |
|---|---|
| Stack | Python 3.13, FastAPI, async SQLAlchemy with asyncpg, Alembic, Pydantic, uv, ruff, mypy, pytest |
| Auth | Email and password, argon2 hashes, short-lived JWT access tokens and rotating refresh tokens |
| Uploads | Presigned S3 POST, 1 GB limit, ffprobe check, the client confirms with `/complete` |
| Processing | SQS with a worker written for this project, ffmpeg on the CPU, one 480p MP4 per video, 3 attempts and then a dead-letter queue, idempotent jobs |
| Video states | `awaiting_upload`, `uploaded`, `processing`, `ready`, `failed` |
| Storage | S3 on AWS, RustFS locally. Originals expire 7 days after a successful transcode. The 480p copy stays until the user deletes the video |
| AWS | us-east-1. ECS Fargate for the API and the worker, with the worker scaling on queue depth down to zero. RDS PostgreSQL on db.t4g.micro. ALB behind CloudFront for HTTPS. VPC endpoints instead of a NAT gateway. Secrets Manager. CloudWatch logs and an alarm on the dead-letter queue |
| Terraform | A `bootstrap` stack (state bucket, ECR) that stays up, and a `main` stack created and destroyed on demand |
| CI/CD | GitHub Actions: lint and tests on every pull request, images pushed to ECR on `main`, manual apply and destroy jobs, OIDC instead of stored AWS keys |

## Phases

1. Repository skeleton, Docker Compose and CI
2. Users and authentication
3. Video uploads
4. Transcoding worker
5. Terraform and deployment
6. README with an architecture diagram and a demo
7. Upload support in the Kinetiqa desktop app
