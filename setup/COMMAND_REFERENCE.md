# Day 1 command record

## Current host ports

Use http://localhost:6161 for the UI and http://localhost:8000 for the API. Earlier host checks below using 5173 predate the change. Inside Docker, Vite still uses 5173.

PowerShell follow-up commands

```powershell
Get-Content AGENTS.md; Select-String -Path .env -Pattern '^(UI_PORT|API_PORT)='; git status --short; Get-ChildItem README.md,compose.yaml,.env.example,setup/*.md | Select-String '5173|8000' | ForEach-Object { "$($_.Filename) $($_.LineNumber)" }; docker ps --format "{{.Names}} {{.Ports}}"; netstat -ano -p tcp | Select-String ':(5173|6161|8000|6000|6162)\s+.*LISTENING'
docker ps -aq | ForEach-Object { docker inspect --format '{{.Name}} {{json .HostConfig.PortBindings}}' $_ }; Get-Process -Id 20420 | Select-Object ProcessName; netstat -ano | Select-String ':(5173|6161|8000|6000)\s+.*LISTENING'
foreach ($file in '.env','.env.example','compose.yaml','README.md','setup/01_PREREQUISITES.md') {
  $path = (Resolve-Path $file).Path
  $data = [IO.File]::ReadAllText($path)
  if ($file -eq 'compose.yaml') { $data = $data.Replace('UI_PORT:-5173','UI_PORT:-6161') } else { $data = $data.Replace('UI_PORT=5173','UI_PORT=6161').Replace(':5173',':6161').Replace('ports 5173','ports 6161') }
  [IO.File]::WriteAllText($path,$data,[Text.UTF8Encoding]::new($false))
}
docker compose config --quiet; if ($LASTEXITCODE -eq 0) { docker compose up -d --no-deps --wait frontend }
docker compose port frontend 5173; netstat -ano | Select-String ':(5173|6161|8000)\s+.*LISTENING'; (Invoke-WebRequest -UseBasicParsing http://localhost:6161/).StatusCode; foreach ($port in 6161,8000) { Invoke-RestMethod "http://localhost:$port/ready" | ConvertTo-Json -Compress }; Select-String -Path README.md,setup/01_PREREQUISITES.md,.env.example -Pattern '6161|5173'
```

PowerShell from the repository root. Repeated calls are listed once. The diagnostic and formatting calls below document the session, including failed attempts. For normal use follow README and run the test target. Docker commands required access outside the restricted shell. File creation and edits used the workspace patch tool.

## Inspection, resolution and local configuration
```powershell
Get-Location; Get-ChildItem -Force; if (Test-Path AGENTS.md) { Get-Content AGENTS.md }; git status --short; Get-Command uv,python,node,npm,docker; docker compose version; docker ps -a; docker volume ls
docker ps -a --format "{{.Names}} {{.Ports}}"; docker volume ls -q; docker images --format "{{.Repository}}:{{.Tag}}"
docker run --rm -v "${PWD}/backend:/app" -w /app ghcr.io/astral-sh/uv:0.8.22-python3.12-bookworm-slim uv lock
docker run --rm -v "${PWD}/frontend:/app" -w /app node:22-bookworm-slim npm install --package-lock-only --no-audit
docker pull redis:7-alpine; docker pull qdrant/qdrant:v1.15.5
git status --short -uall
if (!(Test-Path .env)) { $bytes = New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes); (Get-Content .env.example) -replace '^POSTGRES_PASSWORD=$', ('POSTGRES_PASSWORD=' + [Convert]::ToBase64String($bytes)) | Set-Content -Encoding ascii .env }; git check-ignore .env; git status --short -uall
```

## Builds, troubleshooting and verification
```powershell
docker build --progress plain --target test -f backend/Dockerfile .
docker compose config --quiet; if ($LASTEXITCODE -eq 0) { docker compose up -d --build --wait }
docker build --progress plain --target test -f backend/Dockerfile . 2>&1 | Select-Object -Last 55
docker compose ps; docker compose exec -T postgres psql -U assistant -d assistant -c "SELECT current_database(), version_num FROM alembic_version"; docker compose exec -T backend alembic current; docker compose exec -T worker celery -A app.worker:app inspect ping --timeout 5; docker compose exec -T backend ls -l logs; foreach ($url in 'http://127.0.0.1:8000/health','http://127.0.0.1:8000/ready','http://127.0.0.1:5173/','http://127.0.0.1:5173/ready','http://127.0.0.1:5173/src/main.tsx') { $r = Invoke-WebRequest -UseBasicParsing $url; Write-Output "$url $($r.StatusCode) $($r.Headers['X-Request-ID'])"; if ($url -match 'health|ready') { $r.Content } }
docker run --rm -v "${PWD}/backend:/src" -w /src -e UV_PROJECT_ENVIRONMENT=/tmp/check knowledge-assistant-backend:latest sh -c 'uv sync --locked && ruff format && ruff check --fix --output-format concise'
docker run --rm -v "${PWD}/backend:/src" -w /src -e HOME=/tmp -e UV_PROJECT_ENVIRONMENT=/tmp/check knowledge-assistant-backend:latest sh -c 'uv sync --locked && ruff format && ruff check --fix --output-format concise'
docker compose logs --tail 12 frontend backend
docker run --rm -v "${PWD}/backend:/src" -w /src -e HOME=/tmp -e UV_PROJECT_ENVIRONMENT=/tmp/check knowledge-assistant-backend:latest sh -c 'uv sync --locked && /tmp/check/bin/ruff format && /tmp/check/bin/ruff check --fix --output-format concise'
docker compose ps -a; docker compose logs --tail 8 backend
docker compose up -d --build --wait backend
docker compose ps --format "{{.Service}} {{.Status}} {{.Ports}}"; docker compose exec -T postgres psql -U assistant -d assistant -c "SELECT current_database(), version_num FROM alembic_version"; foreach ($port in 8000,5173) { $r = Invoke-RestMethod "http://127.0.0.1:$port/ready"; $r | ConvertTo-Json -Compress; if ($r.status -ne 'ready') { throw 'Readiness failed' } }; Invoke-RestMethod http://127.0.0.1:8000/health
```

## Commands inside containers

The docker run and compose exec lines above include uv lock, npm resolution, formatting, psql, Alembic, Celery inspection and log directory inspection. The Dockerfiles and Compose configuration run these build and startup commands in Linux.

```sh
uv sync --locked --no-dev && mkdir logs models && chown 1000:1000 logs models
uv sync --locked && ruff check && pytest -q
npm ci --no-audit
npm run build && mkdir -p node_modules/.vite node_modules/.vite-temp && chown node:node node_modules/.vite node_modules/.vite-temp
tsc --noEmit && vite build
alembic upgrade head && exec uvicorn app.main:app --host 0.0.0.0 --no-access-log
celery -A app.worker:app worker --pool=solo --loglevel=INFO --without-gossip --without-mingle
npm run dev -- --host 0.0.0.0
pg_isready -U $POSTGRES_USER -d $POSTGRES_DB
redis-cli ping
python -c "import urllib.request as u; u.urlopen('http://localhost:8000/ready', timeout=8)"
node -e "fetch('http://127.0.0.1:5173/').then(r=>process.exit(r.ok?0:1))"
```

To stop without removing resources use `docker compose stop`. Optional host instructions in the language guides were not run.
