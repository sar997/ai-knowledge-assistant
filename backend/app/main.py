import logging
from contextlib import asynccontextmanager
from uuid import uuid4

import httpx
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from redis import Redis
from sqlalchemy import text

from app.config import Settings
from app.db import make_engine
from app.logging_config import configure, request_id

log = logging.getLogger("assistant")


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = Settings()
    configure(settings, "api")
    engine = make_engine(settings)
    cache = Redis.from_url(
        settings.redis_url.get_secret_value(),
        socket_connect_timeout=2,
        socket_timeout=2,
    )

    def database():
        with engine.connect() as connection:
            connection.execute(
                text("SELECT 1 FROM alembic_version WHERE version_num IS NOT NULL")
            ).one()

    with httpx.Client(
        base_url=settings.qdrant_url, timeout=2, trust_env=False
    ) as client:
        app.state.checks = {
            "postgres": database,
            "redis": cache.ping,
            "qdrant": lambda: client.get("/readyz").raise_for_status(),
        }
        try:
            yield
        finally:
            cache.close()
            engine.dispose()


app = FastAPI(title="Knowledge Assistant", lifespan=lifespan)


@app.middleware("http")
async def trace(request: Request, call_next):
    token = request_id.set(uuid4().hex)
    try:
        try:
            response = await call_next(request)
        except Exception:  # noqa: BLE001 - redact unexpected failures at the HTTP boundary
            response = JSONResponse({"detail": "Internal error"}, status_code=500)
        response.headers["X-Request-ID"] = request_id.get()
        log.log(
            logging.ERROR if response.status_code >= 500 else logging.INFO,
            "request",
            extra={"http_status": response.status_code},
        )
        return response
    finally:
        request_id.reset(token)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready(request: Request, response: Response):
    checks = {}
    for name, check in request.app.state.checks.items():
        try:
            checks[name] = check() is not False
        except Exception:  # noqa: BLE001 - isolate each dependency probe
            checks[name] = False
    response.status_code = 200 if all(checks.values()) else 503
    return {
        "status": "ready" if response.status_code == 200 else "unavailable",
        "checks": checks,
    }
