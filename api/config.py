from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """PostgreSQL connection settings, read from api/.env or the environment."""

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_SERVER: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    BACKTESTER_PASSWORD: str | None = None
    BACKTESTER_USER: str | None = None
    CORS_ORIGINS: list[str] = ["http://localhost:5173"]

    model_config = SettingsConfigDict(
        env_file="api/.env", env_ignore_empty=True, extra="ignore"
    )

    @property
    def url(self):
        """Async SQLAlchemy connection URL built from the five POSTGRES_* settings."""
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


settings = Settings()  # type: ignore[call-arg]
