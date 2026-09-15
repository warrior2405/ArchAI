"""
App configuration. Reads from a .env file (see .env.example) so the real
DB password / Ollama host never gets committed to the repo.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/archai_dev"

    # Placeholders for phases 2+, defined now so the file doesn't need
    # reshaping later — not used by anything in Phase 0.
    OLLAMA_HOST: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3:8b"
    ENVIRONMENT: str = "development"


settings = Settings()
