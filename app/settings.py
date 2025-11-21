# app/settings.py
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / ".env"


class Settings(BaseSettings):
    """Settings to config env variables"""
    model_config = SettingsConfigDict(env_file=env_path, case_sensitive=True)
    DEEPL_API_KEY: str = Field()
    DEEPL_API_URL: str = "https://api-free.deepl.com"
    USER_AGENT: str = Field()
    WIKIDATA_WBSEARCHENTITIES_API_ULR: str = Field()
    WIKIDATA_SEARCH_API_URL: str = Field()


settings = Settings()
