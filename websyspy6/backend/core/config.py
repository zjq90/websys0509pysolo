import os

class Settings:
    PROJECT_NAME: str = "研究生管理系统"
    PROJECT_VERSION: str = "1.0.0"
    
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    CERTIFICATE_DIR = os.path.join(BASE_DIR, "certificates")
    
    ALLOWED_ORIGINS = [
        "http://localhost:3000",
        "http://localhost:8080",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8080",
    ]


settings = Settings()


os.makedirs(settings.CERTIFICATE_DIR, exist_ok=True)
