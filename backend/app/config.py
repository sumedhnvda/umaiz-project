from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GROQ_API_KEY: str = ""
    GROQ_MODEL_PRIMARY: str = "llama-3.1-8b-instant"
    GROQ_MODEL_CONTEXT: str = "llama-3.3-70b-versatile"
    DATABASE_URL: str = "sqlite:///./hcp_crm.db"

    class Config:
        env_file = ".env"

settings = Settings()
