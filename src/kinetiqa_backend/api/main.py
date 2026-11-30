from fastapi import FastAPI
from pydantic import BaseModel

from kinetiqa_backend.core.config import get_settings


class HealthResponse(BaseModel):
    status: str
    environment: str


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="Kinetiqa backend", version="0.1.0")

    # The load balancer calls this to decide whether the container can take traffic.
    @app.get("/health", tags=["ops"])
    def health() -> HealthResponse:
        return HealthResponse(status="ok", environment=settings.environment)

    return app


app = create_app()
