# 2026-12-31 · Day 1

Port follow-up after initial verification. Updated .env, .env.example, compose.yaml, README.md, setup/01_PREREQUISITES.md, setup/COMMAND_REFERENCE.md, this log and CHANGELOG.md. Only the frontend was recreated. Host 6161 was free and 8000 belonged exclusively to this API. Frontend returned HTTP 200 and both readiness probes returned ready. A separate IPv6 listener remained on 5173.

Started with only Git metadata. Host uv absent and Docker pipe denied in restricted shell. Used authorized Docker access, checked existing resources and created an independent knowledge-assistant stack. No changes to rag-basics. Generated an ignored .env with a random local database password and example defaults. No host packages installed.

[Executed commands](COMMAND_REFERENCE.md) include the PowerShell and Linux invocations, with repetitions consolidated. uv resolved 49 entries against Python 3.12.11. Runtime dependencies are FastAPI, Uvicorn, Pydantic Settings, SQLAlchemy, Alembic, psycopg binary, Celery with Redis, Redis client and HTTPX. Dev tools are pytest and Ruff. npm resolved React, React DOM, both type packages, Vite, TypeScript, Tailwind and its Vite plugin for Node 22. See backend/uv.lock and frontend/package-lock.json for exact versions and transitive dependencies. No AI packages or models installed.

Initial test builds stopped at Ruff. Formatting helper needed writable HOME and an explicit tool path. Sorted imports, formatted Python, documented deliberate exception boundaries. Windows bind mount executable flags triggered EXE002 only on that mount. First frontend startup failed despite Compose returning success. Granted the node user cache directory ownership and added a frontend probe. Rebuilt only project services. First live readiness body incorrectly said unavailable on success due to an unset response status. Set both status codes explicitly, expanded regression coverage and rebuilt backend.

Final checks are recorded in [progress](PROGRESS.md). Files created, including subsequent edits to the same files, are listed below. Local .env is intentionally omitted by Git.

```
.dockerignore
.env.example
.gitignore
AGENTS.md
CHANGELOG.md
README.md
backend/Dockerfile
backend/alembic.ini
backend/app/config.py
backend/app/db.py
backend/app/logging_config.py
backend/app/main.py
backend/app/worker.py
backend/migrations/env.py
backend/migrations/script.py.mako
backend/migrations/versions/0001_baseline.py
backend/pyproject.toml
backend/tests/test_api.py
backend/uv.lock
compose.yaml
frontend/Dockerfile
frontend/index.html
frontend/package-lock.json
frontend/package.json
frontend/src/main.tsx
frontend/src/style.css
frontend/tsconfig.json
frontend/vite.config.ts
setup/00_PROJECT_OVERVIEW.md
setup/01_PREREQUISITES.md
setup/02_DOCKER_SETUP.md
setup/03_PYTHON_SETUP.md
setup/04_FRONTEND_SETUP.md
setup/05_DATABASE_SETUP.md
setup/COMMAND_REFERENCE.md
setup/TROUBLESHOOTING.md
setup/DEVELOPMENT_LOG.md
setup/PROGRESS.md
```
