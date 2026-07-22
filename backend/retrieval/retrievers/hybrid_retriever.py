from typing import Any, Optional

from .base_retriever import BaseRetriever
from vectorstore.qdrant_store import QdrantStore
from search.elasticsearch_store import ElasticsearchStore
from embeddings.embedding_manager import EmbeddingManager
from config.logging_config import get_logger
from config.settings import settings

logger = get_logger(__name__)

class HybridRetriever(BaseRetriever):
    """
    Combines dense retrieval (Qdrant) and sparse retrieval (Elasticsearch/BM25)
    using Reciprocal Rank Fusion (RRF).
    """
    
    def __init__(self, qdrant: QdrantStore, es: ElasticsearchStore, embedder: EmbeddingManager):
        self.qdrant = qdrant
        self.es = es
        self.embedder = embedder
        self.collection_name = settings.qdrant.QDRANT_COLLECTION_NAME
        
    async def retrieve(self, query: str, top_k: int = 10, filters: Optional[dict[str, Any]] = None, **kwargs: Any) -> list[dict[str, Any]]:
        logger.info(f"Executing hybrid retrieval for: '{query}'")
        
        # 1. Embed query
        query_embeddings = self.embedder.embed_query(query)
        dense_query = query_embeddings.get("dense")
        
        # 2. Execute parallel searches
        import asyncio
        dense_task = self.qdrant.search(
            collection_name=self.collection_name,
            query_vector=dense_query, # type: ignore
            limit=settings.rag.TOP_K_DENSE,
            filters=filters
        )
        
        sparse_task = self.es.search(
            query=query,
            limit=settings.rag.TOP_K_SPARSE,
            filters=filters
        )
        
        dense_results, sparse_results = await asyncio.gather(dense_task, sparse_task)
        
        # 3. Apply Reciprocal Rank Fusion (RRF)
        merged_results = self._reciprocal_rank_fusion(dense_results, sparse_results)
        
        # 4. Limit to requested top_k
        final_results = merged_results[:top_k]
        
        logger.debug(f"Hybrid retrieval found {len(final_results)} merged results")
        return final_results
        
    def _reciprocal_rank_fusion(self, dense_results: list[dict], sparse_results: list[dict], k: int = 60) -> list[dict]:
        """Merge results using RRF score: 1 / (k + rank)"""
        rrf_scores: dict[str, float] = {}
        items_map: dict[str, dict] = {}
        
        # Process dense
        for rank, item in enumerate(dense_results):
            item_id = item["id"]
            rrf_scores[item_id] = 1.0 / (k + rank + 1)
            items_map[item_id] = item
            
        # Process sparse
        for rank, item in enumerate(sparse_results):
            item_id = item["id"]
            score = 1.0 / (k + rank + 1)
            if item_id in rrf_scores:
                rrf_scores[item_id] += score
            else:
                rrf_scores[item_id] = score
                # Normalize structure to match Qdrant output for consistency
                items_map[item_id] = {
                    "id": item_id,
                    "payload": item["source"]
                }
                
        # Sort by RRF score descending
        sorted_ids = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)
        
        merged_results = []
        for item_id in sorted_ids:
            merged_item = items_map[item_id]
            merged_item["rrf_score"] = rrf_scores[item_id]
            merged_results.append(merged_item)
            
        return merged_results
