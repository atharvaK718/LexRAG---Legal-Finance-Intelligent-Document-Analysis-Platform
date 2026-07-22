"""
Settings and configuration management for LexRAG.
"""
import os
from typing import Optional

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    """Core application settings."""
    ENVIRONMENT: str = "development"
    PROJECT_NAME: str = "LexRAG"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "default_secret_key_change_me_in_prod"
    LOG_LEVEL: str = "INFO"

    @model_validator(mode='after')
    def validate_production_secret_key(self) -> 'AppSettings':
        if self.ENVIRONMENT.lower() == 'production' and self.SECRET_KEY == "default_secret_key_change_me_in_prod":
            raise ValueError("SECRET_KEY must be changed in production environment!")
        return self


class DatabaseSettings(BaseSettings):
    """Relational database settings."""
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_DB: str = "lexrag"
    POSTGRES_PORT: int = 5432

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        """Construct SQLAlchemy connection string."""
        return "sqlite+aiosqlite:///./lexrag.db"


class RedisSettings(BaseSettings):
    """Redis cache and Celery broker settings."""
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: Optional[str] = None
    
    @property
    def REDIS_URL(self) -> str:
        if self.REDIS_PASSWORD:
            return f"redis://:{self.REDIS_PASSWORD}@{self.REDIS_HOST}:{self.REDIS_PORT}"
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"

    @property
    def CELERY_BROKER_URL(self) -> str:
        return f"{self.REDIS_URL}/0"

    @property
    def CELERY_RESULT_BACKEND(self) -> str:
        return f"{self.REDIS_URL}/1"


class QdrantSettings(BaseSettings):
    """Qdrant vector database settings."""
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    QDRANT_GRPC_PORT: int = 6334
    QDRANT_API_KEY: Optional[str] = None
    QDRANT_HTTPS: bool = False
    QDRANT_COLLECTION_NAME: str = "lexrag_documents"


class ElasticsearchSettings(BaseSettings):
    """Elasticsearch settings for sparse retrieval."""
    ELASTICSEARCH_URL: str = "http://localhost:9200"
    ELASTICSEARCH_USER: Optional[str] = None
    ELASTICSEARCH_PASSWORD: Optional[str] = None
    ELASTICSEARCH_INDEX_NAME: str = "lexrag_sparse"


class Neo4jSettings(BaseSettings):
    """Neo4j knowledge graph settings."""
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "changeme"


class LLMSettings(BaseSettings):
    """LLM configuration (Google Gemini, Azure OpenAI, and OpenAI)."""
    GEMINI_MODEL_NAME: str = "gemini-1.5-pro"
    GEMINI_MINI_MODEL_NAME: str = "gemini-1.5-flash"
    
    AZURE_OPENAI_API_KEY: Optional[str] = None
    AZURE_OPENAI_ENDPOINT: Optional[str] = None
    AZURE_OPENAI_API_VERSION: str = "2024-12-01-preview"
    AZURE_OPENAI_DEPLOYMENT_NAME: str = "gpt-4o"
    AZURE_OPENAI_MINI_DEPLOYMENT_NAME: str = "gpt-4o-mini"
    
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    GEMINI_API_KEY: Optional[str] = None
    
    # LLM Parameters
    DEFAULT_TEMPERATURE: float = 0.0
    MAX_TOKENS: int = 4096


class RAGSettings(BaseSettings):
    """Settings specific to Retrieval-Augmented Generation."""
    # Chunking
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    # Retrieval
    TOP_K_DENSE: int = 20
    TOP_K_SPARSE: int = 20
    TOP_K_GRAPH: int = 10
    TOP_K_RERANK: int = 20
    SIMILARITY_THRESHOLD: float = 0.75
    GRAPH_RETRIEVAL_MIN_SCORE: float = 0.01
    
    # Embedding Models
    PRIMARY_EMBEDDING_MODEL: str = "BAAI/bge-large-en-v1.5"
    EMBEDDING_DIMENSION: int = 1024
    EMBEDDING_BATCH_SIZE: int = 32
    
    # Reranking Model
    CROSS_ENCODER_MODEL: str = "cross-encoder/ms-marco-MiniLM-L-12-v2"


class Settings(BaseSettings):
    """Aggregated settings object."""
    app: AppSettings = AppSettings()
    db: DatabaseSettings = DatabaseSettings()
    redis: RedisSettings = RedisSettings()
    qdrant: QdrantSettings = QdrantSettings()
    es: ElasticsearchSettings = ElasticsearchSettings()
    neo4j: Neo4jSettings = Neo4jSettings()
    llm: LLMSettings = LLMSettings()
    rag: RAGSettings = RAGSettings()
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore"
    )

# Global settings instance
settings = Settings()
