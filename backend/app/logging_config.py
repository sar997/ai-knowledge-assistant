import json
import logging
from contextvars import ContextVar
from datetime import UTC, datetime
from logging.handlers import RotatingFileHandler

from app.config import Settings

request_id = ContextVar("request_id", default="-")


class SafeFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps(
            {
                "timestamp": datetime.now(UTC).isoformat(),
                "level": record.levelname,
                "category": record.name,
                "request_id": request_id.get(),
                "event": record.msg
                if record.name == "assistant" and isinstance(record.msg, str)
                else "runtime",
                "status": getattr(record, "http_status", None),
            }
        )


def configure(settings: Settings, role: str):
    settings.log_dir.mkdir(parents=True, exist_ok=True)
    root = logging.getLogger()
    root.handlers.clear()
    root.setLevel(logging.INFO)
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        logger = logging.getLogger(name)
        logger.handlers.clear()
        logger.propagate = True
    console = logging.StreamHandler()
    console.setFormatter(SafeFormatter())
    root.addHandler(console)
    for category, errors in (("events", False), ("errors", True)):
        handler = RotatingFileHandler(
            settings.log_dir / f"{role}-{category}.jsonl",
            maxBytes=settings.log_bytes,
            backupCount=settings.log_backups,
        )
        handler.setFormatter(SafeFormatter())
        handler.addFilter(lambda r, e=errors: (r.levelno >= logging.ERROR) == e)
        root.addHandler(handler)
