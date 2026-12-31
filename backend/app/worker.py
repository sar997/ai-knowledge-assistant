from celery import Celery, signals

from app.config import Settings
from app.logging_config import configure

settings = Settings()
app = Celery("assistant", broker=settings.redis_url.get_secret_value())
app.conf.update(accept_content=["json"], task_serializer="json")


@signals.setup_logging.connect
def setup_logs(**kwargs):
    configure(settings, "worker")
