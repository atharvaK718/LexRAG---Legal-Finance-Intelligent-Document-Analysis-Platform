from typing import Any

from .dense.legal_embedder import LegalEmbedder
from config.logging_config import get_logger

logger = get_logger(__name__)

class EmbeddingManager:
    """
    Orchestrates generation of dense and sparse embeddings.
    Handles caching to avoid re-embedding.
    """
    
    def __init__(self):
        self.dense_embedder = LegalEmbedder()
        # self.sparse_embedder = SPLADEEmbedder() # If using SPLADE
        
    def embed_chunks(self, chunks: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """
        Takes a list of chunks, generates embeddings, and prepares payload for Qdrant.
        """
        logger.info(f"Generating embeddings for {len(chunks)} chunks")
        
        texts = [chunk["text"] for chunk in chunks]
        
        # Generate dense embeddings
        dense_vectors = self.dense_embedder.embed_documents(texts)
        
        # Prepare Qdrant points
        points = []
        for i, chunk in enumerate(chunks):
            # Qdrant payload
            payload = {
                "document_id": chunk["document_id"],
                "text": chunk["text"],
                "chunk_type": chunk.get("chunk_type", "text"),
                "section_path": chunk.get("section_path", ""),
                **chunk.get("metadata", {})
            }
            
            point = {
                "id": f"{chunk['document_id']}_{chunk.get('chunk_index', i)}", # Simplified UUID generation
                "vectors": {
                    "dense": dense_vectors[i]
                },
                "payload": payload
            }
            points.append(point)
            
        return points
        
    def embed_query(self, query: str) -> dict[str, list[float]]:
        """Embed a query for hybrid search."""
        return {
            "dense": self.dense_embedder.embed_query(query)
            # "sparse": self.sparse_embedder.embed_query(query)
        }
