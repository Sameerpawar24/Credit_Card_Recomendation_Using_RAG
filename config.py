import os
from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Credit Card Reccomendation System"
    GROQ_API_KEY: str =os.getenv("GROQ_API_KEY")
    QUAD_DIR: str = os.getenv("CHROMA_DIR", "./vectorstore/vector_db")
    VECTOR_CHUNK_SIZE: int = int(os.getenv("VECTOR_CHUNK_SIZE", "500"))
    VECTOR_CHUNK_OVERLAP: int = int(os.getenv("VECTOR_CHUNK_OVERLAP", "50"))

    model_config = ConfigDict(env_file=".env", extra="allow")



settings = Settings()
