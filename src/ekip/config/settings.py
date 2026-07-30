from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Central application configuration.

    All configuration values are loaded from the .env file
    and validated by Pydantic.
    """

    # =====================================================
    # Application
    # =====================================================
    APP_NAME: str
    APP_VERSION: str
    ENVIRONMENT: str
    LOG_LEVEL: str

    # =====================================================
    # LLM
    # =====================================================
    LLM_PROVIDER: str
    OLLAMA_BASE_URL: str
    OLLAMA_MODEL: str

    # =====================================================
    # Embeddings
    # =====================================================
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # =====================================================
    # Paths
    # =====================================================
    DATA_DIR: str
    INCOMING_DIR: str
    RAW_DATA_DIR: str
    PROCESSED_DATA_DIR: str
    ARCHIVE_DIR: str
    TEMP_DIR: str
    VECTOR_STORE_DIR: str
    VECTOR_STORE_PATH: str

    # =====================================================
    # API
    # =====================================================
    API_HOST: str
    API_PORT: int

    #retrieval part
    TOP_K: int = 5
    SEARCH_TYPE: str = "similarity"
    RELEVANCE_SCORE_THRESHOLD: float =1.40
    

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    # Chunking Configuration
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int


settings = Settings()