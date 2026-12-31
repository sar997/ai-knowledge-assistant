# Atlas | AI Knowledge Assistant

Day 1 provides a local development stack with a responsive chat preview and live dependency status. Chat and file controls are disabled.

From the repository root in Windows PowerShell with Docker Desktop running, create a local .env once and start the stack.

```powershell
if (!(Test-Path .env)) { $bytes = New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes); (Get-Content .env.example) -replace '^POSTGRES_PASSWORD=$', ('POSTGRES_PASSWORD=' + [Convert]::ToBase64String($bytes)) | Set-Content -Encoding ascii .env }
docker compose up -d --build --wait
docker compose ps
Invoke-RestMethod http://127.0.0.1:8000/ready
```

Open [Atlas](http://127.0.0.1:6161) or [FastAPI docs](http://127.0.0.1:8000/docs). Stop with `docker compose stop`. Keep the password paired with the existing PostgreSQL volume.

See [overview](setup/00_PROJECT_OVERVIEW.md), [commands](setup/COMMAND_REFERENCE.md), [progress](setup/PROGRESS.md) and [troubleshooting](setup/TROUBLESHOOTING.md).
