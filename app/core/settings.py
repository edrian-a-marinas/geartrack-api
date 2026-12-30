from pathlib import Path

from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):


    # ----------------- Constants / defaults -----------------
    DATABASE_URL: str = f"sqlite:///{BASE_DIR / 'geartrack.db'}"


    class Config:
        env_file = BASE_DIR / ".env"


settings = Settings()