from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./test.db"
    APP_NAME: str = "fastapi-clean-minimal"

    class Config:
        env_file = ".env"


settings = Settings()
