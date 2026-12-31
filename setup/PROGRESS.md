# Day 1 complete · Awaiting review

- Six services running. Frontend and backend healthy after rebuild. PostgreSQL, Qdrant and Redis have no host port bindings.
- Locked Docker test stage passed Ruff and four pytest cases covering health and request IDs, both readiness states and invalid upload count. One Starlette warning deprecates HTTPX use in TestClient.
- TypeScript and Vite build passed. Frontend root and TSX module returned HTTP 200. No browser layout or interaction tests performed.
- API health returned ok with a request ID. API and frontend proxy returned ready with all three dependencies true. PostgreSQL assistant returned revision 0001 and Alembic confirmed head. Celery ping returned pong from one worker.
- API and worker event and error files present. Rotation thresholds configured but rollover untested.

Pending review before Day 2. Upload limits are settings only until server-side ingestion is added. No document handling, chat generation, RAG, guardrails, evaluation or paid providers. No domain tables, production hosting or authentication yet.
