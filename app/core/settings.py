from pathlib import Path

from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # -----------------  .env / secrets -----------------
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480

    # ----------------- Constants / defaults -----------------
    DATABASE_URL: str = f"sqlite:///{BASE_DIR / 'geartrack.db'}"


    class Config:
        env_file = BASE_DIR / ".env"


settings = Settings()