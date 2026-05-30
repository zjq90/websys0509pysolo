from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "博士后在站成果管理系统"
    APP_VERSION: str = "1.0.0"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7
    DATABASE_URL: str = "sqlite:///./postdoc.db"

    class Config:
        env_file = ".env"


settings = Settings()
