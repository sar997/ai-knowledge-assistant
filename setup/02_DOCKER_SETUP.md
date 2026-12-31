# Local Docker setup

Run the [PowerShell quick start](../README.md) from this root. It generates a random password only if .env is absent. The example deliberately has a blank password. Compose requires a nonempty value.

The knowledge-assistant project uses six services and named pgdata, vectors, models and logs volumes. Redis is an ephemeral broker. Only backend and frontend publish loopback ports. Keep default mount targets unless provisioning writable directories for UID 1000. HF_HOME reserves space for future model downloads.

Use docker compose stop to preserve containers and data. Run docker compose up -d --build --wait after code changes. Builds copy source into images. Avoid volume removal. Use this stack only for local development. Production needs secrets management, authenticated services, TLS and a static frontend deployment.
