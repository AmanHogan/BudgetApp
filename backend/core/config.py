from pydantic import BaseSettings, field_validator

class Settings(BaseSettings):
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = False
    DATABASE_URL: str

    class Config:
        env_file = ".env"
        env_file
        case_sensitive = True

settings = Settings()