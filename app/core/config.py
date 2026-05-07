from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    GROQ_API_KEY: str

    OPENROUTER_API_KEY: str

    HF_TOKEN: str

    LLM_PROVIDER: str

    GROQ_MODEL: str

    OPENROUTER_MODEL: str

    QDRANT_URL: str

    QDRANT_COLLECTION: str

    EMBEDDING_MODEL: str

    class Config:
        env_file = ".env"


settings = Settings()