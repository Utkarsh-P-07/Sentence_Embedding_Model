from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    MODEL_NAME: str = "all-MiniLM-L6-v2"
    MODEL_VERSION: str = "1.0.0"
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    class Config:
        env_file = ".env"


settings = Settings()
