from decouple import config
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_ignore_empty=True,
        extra="ignore",
    )

    PROJECT_NAME: str = "Api Gatewai"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    GEMINI_API_KEY: str | None = config("GEMINI_API_KEY")
    GATEWAY_API_KEY: str | None = config("GATEWAY_API_KEY")


settings = Settings()
