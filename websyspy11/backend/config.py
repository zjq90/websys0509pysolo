import os

class Settings:
    APP_NAME = "研究生考勤管理系统"
    DEBUG = True
    SECRET_KEY = "your-secret-key-here-change-in-production"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7
    
    BASE_DIR = os.path.dirname(__file__)
    DATABASE_URL = os.path.join(BASE_DIR, "database", "attendance.db")
    UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
    MAX_UPLOAD_SIZE = 10 * 1024 * 1024

settings = Settings()

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
