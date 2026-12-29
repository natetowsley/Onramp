from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://onramp:onramp@localhost:5432/onramp"
    storage_dir: Path = Path("storage")


settings = Settings()
