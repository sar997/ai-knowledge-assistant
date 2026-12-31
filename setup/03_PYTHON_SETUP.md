# Python 3.12

backend/pyproject.toml separates runtime and dev groups. uv 0.8.22 resolves the Python 3.12 range and Celery Redis constraints together. The runtime uses uv sync --locked --no-dev. The test stage adds pytest and Ruff. Run the Docker test command in [commands](COMMAND_REFERENCE.md).

For an optional host environment with uv installed, from the root run

```powershell
Set-Location backend
uv sync --locked
uv run --locked pytest -q
uv run --locked ruff check
Set-Location ..
```

Use Compose for live dependency connections. Settings read environment variables with Pydantic. Each API response carries X-Request-ID. API and worker split JSON lines into events and errors with LOG_BYTES per file and LOG_BACKUPS archives. Use one writer per role. Runtime messages omit raw arguments and exceptions.
