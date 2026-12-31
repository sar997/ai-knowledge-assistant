# Scope and architecture

The browser polls Vite's /ready proxy. FastAPI uses lifespan-managed clients and synchronous probes in its thread pool. /health reports process liveness. /ready returns 200 or 503 with separate dependency flags. Worker availability is verified separately by Celery ping.

The API and worker share Python code. Add routes, schemas, services and repository modules when business operations arrive. Inject interchangeable loaders, storage, embedding, search and LLM providers through factories. Keep LangChain adapters and LangGraph orchestration independent of HTTP.

Week one targets DOCX, XLSX and PPTX. MAX_UPLOAD_FILES and MAX_FILE_BYTES default to 2 and 2097152. Require server-side enforcement when adding uploads. There is currently no upload endpoint.

Continue with [prerequisites](01_PREREQUISITES.md) and [Docker](02_DOCKER_SETUP.md).
