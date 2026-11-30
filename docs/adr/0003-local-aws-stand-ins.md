# 3. Local stand-ins for AWS services

Status: accepted

## Context

Development and integration tests need Postgres, S3 and SQS without an AWS account or network access. The code should talk to them through the same clients it uses in production.

## Decision

Docker Compose runs:

| AWS service | Local stand-in | Port |
|---|---|---|
| RDS PostgreSQL | `postgres:18.7` | 5432 |
| S3 | RustFS 1.0.7 | 9000, console on 9001 |
| SQS | ElasticMQ 1.7.1 | 9324, UI on 9325 |

The application reads endpoint URLs from settings. Locally they point at these containers. On AWS they are left unset and boto3 uses the real service endpoints.

## Reasons

- RustFS and ElasticMQ speak the S3 and SQS APIs, so boto3 works unchanged.
- The plan was MinIO for S3, but MinIO stopped publishing its community Docker image in 2025. RustFS is an open-source replacement that fills the same role.

## Alternatives

- LocalStack emulates both services in one container, but its free edition now requires an account token.
- moto server emulates S3 and SQS in one container. It's a mock that enforces fewer S3 rules, such as presigned POST conditions, than a real storage server.

## Consequences

- RustFS behaviour may differ from S3 in edge cases. The deployed environment is the final check.
