# Troubleshooting

- Docker pipe denied or config unreadable — check Desktop and the current account's Docker access. Use an authorized PowerShell session.
- Missing password — follow README on first setup. Restore the original local secret for existing data. Changing .env alone will not rotate a database password.
- UI unreachable — check docker compose ps -a and docker compose logs frontend. Vite needs writable node_modules/.vite and .vite-temp. Rebuild after Dockerfile changes.
- Readiness 503 — inspect the checks object, PostgreSQL migration state, Redis ping and Qdrant startup. Check backend logs by request ID. Avoid sharing raw environment dumps.
- Bind-mounted Windows files can appear executable to Ruff. Use the Linux Docker test stage for the canonical check. For temporary uv runs as UID 1000 set HOME to a writable directory and invoke tools from the selected virtual environment.
- Registry failures — check Docker proxy and network access, then repeat the locked build. Keep volumes intact.
