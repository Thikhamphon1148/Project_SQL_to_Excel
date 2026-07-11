from fastapi import Depends
from my_project.config import Settings
from my_project.database import get_engine

def get_settings() -> Settings:
    return Settings()

def get_engine_dependency(settings: Settings = Depends(get_settings)):
    return get_engine(settings.database_url)