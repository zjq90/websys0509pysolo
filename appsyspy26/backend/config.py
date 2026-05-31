from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    BASE_DIR: Path = Path(__file__).resolve().parent
    DATABASE_URL: str = f"sqlite:///{BASE_DIR}/landlord.db"
    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    EXPORT_DIR: Path = BASE_DIR / "exports"
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "个人房东收租系统"
    PROJECT_VERSION: str = "1.0.0"

    class Config:
        env_file = ".env"


settings = Settings()

settings.UPLOAD_DIR.mkdir(exist_ok=True)
settings.EXPORT_DIR.mkdir(exist_ok=True)
