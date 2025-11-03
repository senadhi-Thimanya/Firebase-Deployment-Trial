from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Database
    database_url: str
    supabase_url: str = ""
    supabase_key: str = ""
    
    # LLM
    openai_api_key: str = ""
    google_api_key: str = ""
    
    # App
    app_env: str = "development"
    port: int = 8000
    host: str = "0.0.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache()
def get_settings():
    return Settings()