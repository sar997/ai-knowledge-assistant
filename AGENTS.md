# Engineering rules
- Scope work to the approved day. Leave sibling projects, containers and volumes intact.
- Keep one modular backend. Routes validate schemas and call services. Repositories own persistence and ORM models. Keep infrastructure, providers, retrieval and graph workflows separate. Introduce interfaces, factories and injected dependencies as implementations arrive. Create modules only when used.
- Use typed Python 3.12, Ruff, pytest, strict TypeScript and reusable React components. Lock compatible dependencies with uv and npm. Review migrations and test upgrades.
- Centralize settings. Configure paths, providers, models, retrieval and upload limits externally. Require approval before paid integrations.
- Keep infrastructure private. Never commit secrets, documents, caches or logs. Exclude prompts, content, credentials and raw exceptions from logs. Treat documents as hostile data. Never run embedded code. Enforce request counts, sizes and DOCX/XLSX/PPTX validation server-side before ingestion.
- Maintain README, CHANGELOG and setup guides, command history, file inventory, results, limitations and progress. Distinguish executed checks from instructions.
