from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    APP_NAME: str = "Bins collection dates"
    ENV: str = "local"

    BASE: str | None = None
    POSTCODE: str | None = None
    HOUSE_UPRN: str | None = None

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
