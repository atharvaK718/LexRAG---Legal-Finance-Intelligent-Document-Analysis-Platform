from typing import Any

from config.logging_config import get_logger
from config.settings import settings

logger = get_logger(__name__)

class LegalEmbedder:
    """
    Wrapper for dense embedding model (e.g., BGE-large-en-v1.5).
    In production, this would load a sentence-transformer model onto GPU.
    """
    
    def __init__(self):
        self.model_name = settings.rag.PRIMARY_EMBEDDING_MODEL
        self.dimension = settings.rag.EMBEDDING_DIMENSION
        # self.model = SentenceTransformer(self.model_name)
        logger.info(f"Initialized LegalEmbedder with model {self.model_name}")
        
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Embed a list of document chunks."""
        logger.debug(f"Embedding {len(texts)} chunks")
        # In production:
        # return self.model.encode(texts, normalize_embeddings=True).tolist()
        
        # Mock embedding for template
        return [[0.1] * self.dimension for _ in texts]
        
    def embed_query(self, query: str) -> list[float]:
        """Embed a query. Some models (like BGE) require an instruction prefix for queries."""
        # prefix = "Represent this sentence for searching relevant passages: "
        # In production:
        # return self.model.encode([prefix + query], normalize_embeddings=True)[0].tolist()
        
        # Mock embedding
        return [0.1] * self.dimension
