# PostgreSQL and migrations

PostgreSQL 16 initializes the configured user and database on first use of pgdata. SQLAlchemy constructs a psycopg URL from individual POSTGRES_* settings. The backend runs alembic upgrade head before Uvicorn. Revision 0001 creates only Alembic tracking. The readiness query requires a revision row. Check the actual head separately.

```powershell
docker compose exec backend alembic current
docker compose exec postgres psql -U assistant -d assistant -c "SELECT version_num FROM alembic_version"
```

Adjust the sample names for custom settings. Future models should inherit app.db.Base and be imported by migrations/env.py. Generate revisions in a writable source checkout with database connectivity, review both directions and rebuild. Runtime containers have no source bind mount.
