from pathlib import Path

from pydantic import PositiveInt, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    postgres_user: str
    postgres_password: SecretStr
    postgres_db: str
    postgres_host: str = "postgres"
    postgres_port: int = 5432
    redis_url: SecretStr = SecretStr("redis://redis:6379/0")
    qdrant_url: str = "http://qdrant:6333"
    log_dir: Path = Path("logs")
    log_bytes: PositiveInt = 5242880
    log_backups: PositiveInt = 3
    max_upload_files: PositiveInt = 2
    max_file_bytes: PositiveInt = 2097152

    @property
    def database_url(self) -> URL:
        return URL.create(
            "postgresql+psycopg",
            self.postgres_user,
            self.postgres_password.get_secret_value(),
            self.postgres_host,
            self.postgres_port,
            self.postgres_db,
        )
