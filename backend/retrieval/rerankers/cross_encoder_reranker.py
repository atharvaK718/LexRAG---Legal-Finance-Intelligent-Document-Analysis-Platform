from typing import Any

from config.logging_config import get_logger
from config.settings import settings

logger = get_logger(__name__)

class CrossEncoderReranker:
    """
    Reranks retrieved chunks using a Cross-Encoder model.
    In production, this loads a sentence-transformers CrossEncoder.
    """
    
    def __init__(self):
        self.model_name = settings.rag.CROSS_ENCODER_MODEL
        # self.model = CrossEncoder(self.model_name)
        logger.info(f"Initialized CrossEncoderReranker with model {self.model_name}")
        
    async def rerank(self, query: str, chunks: list[dict[str, Any]], top_k: int = 20) -> list[dict[str, Any]]:
        """
        Score query-chunk pairs and return top_k sorted chunks.
        """
        if not chunks:
            return []
            
        logger.info(f"Reranking {len(chunks)} chunks")
        
        # In production:
        # pairs = [[query, chunk["payload"]["text"]] for chunk in chunks]
        # scores = self.model.predict(pairs)
        # for i, chunk in enumerate(chunks):
        #     chunk["rerank_score"] = float(scores[i])
        
        # Mock scoring for template (maintain original order mostly)
        for i, chunk in enumerate(chunks):
            chunk["rerank_score"] = chunk.get("rrf_score", 1.0) * 0.9 + (len(chunks)-i)*0.01
            
        # Sort by new score
        sorted_chunks = sorted(chunks, key=lambda x: x["rerank_score"], reverse=True)
        
        return sorted_chunks[:top_k]
