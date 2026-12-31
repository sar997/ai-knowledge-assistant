FROM ghcr.io/astral-sh/uv:0.8.22-python3.12-bookworm-slim AS base
WORKDIR /app
ENV PATH="/app/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
COPY backend/pyproject.toml backend/uv.lock ./
RUN uv sync --locked --no-dev && mkdir logs models && chown 1000:1000 logs models
COPY backend/app app
COPY backend/migrations migrations
COPY backend/alembic.ini .
FROM base AS test
COPY backend/tests tests
RUN uv sync --locked && ruff check && pytest -q
FROM base AS runtime
USER 1000:1000
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--no-access-log"]
