from pydantic import AnyUrl, ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment or .env file.

    Use `DATABASE_URL` to configure the database connection. Default is
    a local sqlite file for development. In production set the
    `DATABASE_URL` env var (eg. postgresql://user:pass@host:5432/dbname).
    """

    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8")

    DATABASE_URL: AnyUrl = "sqlite:///./test.db"
    DEBUG: bool = False


settings = Settings()
