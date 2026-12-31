# Prerequisites

Use Windows PowerShell, Git, Docker Desktop running Linux containers and Compose with --wait support. Allow Docker access to the workspace and outbound pulls from Docker Hub, GHCR, PyPI and npm. Reserve localhost ports 6161 and 8000 or change UI_PORT and API_PORT in .env. Host Python, uv and Node are optional.

```powershell
docker compose version
docker ps -a
docker volume ls
```
