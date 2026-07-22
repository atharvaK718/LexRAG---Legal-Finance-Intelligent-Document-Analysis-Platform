import uuid
from typing import Any, Optional

from qdrant_client import AsyncQdrantClient
from qdrant_client.http import models as rest

from config.settings import settings
from config.logging_config import get_logger
from .base_store import BaseVectorStore

logger = get_logger(__name__)

class QdrantStore(BaseVectorStore):
    """
    Qdrant implementation of the vector store.
    Supports named vectors (dense and sparse in the same collection).
    """

    def __init__(self):
        self.client = AsyncQdrantClient(
            host=settings.qdrant.QDRANT_HOST,
            port=settings.qdrant.QDRANT_PORT,
            grpc_port=settings.qdrant.QDRANT_GRPC_PORT,
            prefer_grpc=True,
            api_key=settings.qdrant.QDRANT_API_KEY,
            https=settings.qdrant.QDRANT_HTTPS,
            check_compatibility=False
        )

    async def create_collection(self, collection_name: str, dimension: int, **kwargs) -> bool:
        """Create a collection configured for dense and sparse vectors."""
        logger.info(f"Ensuring Qdrant collection '{collection_name}' exists")
        try:
            collections = await self.client.get_collections()
            if any(c.name == collection_name for c in collections.collections):
                logger.info(f"Collection {collection_name} already exists.")
                return True

            # Configure for hybrid search
            await self.client.create_collection(
                collection_name=collection_name,
                vectors_config={
                    "dense": rest.VectorParams(
                        size=dimension,
                        distance=rest.Distance.COSINE,
                    )
                },
                sparse_vectors_config={
                    "sparse": rest.SparseVectorParams()
                },
                # HNSW config optimized for precision (important in legal)
                hnsw_config=rest.HnswConfigDiff(
                    m=16,
                    ef_construct=100,
                    full_scan_threshold=10000,
                )
            )
            
            # Create payload indices
            await self.client.create_payload_index(
                collection_name=collection_name,
                field_name="document_id",
                field_schema=rest.PayloadSchemaType.KEYWORD,
            )
            
            logger.info(f"Created collection {collection_name}")
            return True
        except Exception as e:
            logger.error(f"Failed to create collection {collection_name}: {e}")
            return False

    async def upsert(self, collection_name: str, points: list[dict[str, Any]]) -> bool:
        """Upsert points into Qdrant."""
        if not points:
            return True
            
        try:
            qdrant_points = []
            for p in points:
                # Expecting p["vector"] to be a dict if hybrid: {"dense": [...], "sparse": {...}}
                vectors = p.get("vectors") or p.get("vector")
                
                point = rest.PointStruct(
                    id=p.get("id", str(uuid.uuid4())),
                    vector=vectors,
                    payload=p.get("payload", {})
                )
                qdrant_points.append(point)

            await self.client.upsert(
                collection_name=collection_name,
                points=qdrant_points
            )
            return True
        except Exception as e:
            logger.error(f"Failed to upsert points: {e}")
            return False

    async def search(
        self, 
        collection_name: str, 
        query_vector: list[float], 
        limit: int = 10,
        filters: Optional[dict[str, Any]] = None,
        vector_name: Optional[str] = "dense"
    ) -> list[dict[str, Any]]:
        """Search dense vectors."""
        try:
            qdrant_filter = self._build_filter(filters) if filters else None
            
            search_result = await self.client.search(
                collection_name=collection_name,
                query_vector=(vector_name, query_vector),
                query_filter=qdrant_filter,
                limit=limit,
                with_payload=True,
                with_vectors=False
            )
            
            return [
                {
                    "id": hit.id,
                    "score": hit.score,
                    "payload": hit.payload
                }
                for hit in search_result
            ]
        except Exception as e:
            logger.error(f"Qdrant search failed: {e}")
            return []
            
    async def search_sparse(
        self,
        collection_name: str,
        sparse_indices: list[int],
        sparse_values: list[float],
        limit: int = 10,
        filters: Optional[dict[str, Any]] = None
    ) -> list[dict[str, Any]]:
        """Search using sparse vectors (SPLADE/BM25)."""
        try:
            qdrant_filter = self._build_filter(filters) if filters else None
            
            search_result = await self.client.search(
                collection_name=collection_name,
                query_vector=rest.NamedSparseVector(
                    name="sparse",
                    vector=rest.SparseVector(
                        indices=sparse_indices,
                        values=sparse_values
                    )
                ),
                query_filter=qdrant_filter,
                limit=limit,
                with_payload=True
            )
            
            return [
                {
                    "id": hit.id,
                    "score": hit.score,
                    "payload": hit.payload
                }
                for hit in search_result
            ]
        except Exception as e:
            logger.error(f"Qdrant sparse search failed: {e}")
            return []

    async def delete_by_document(self, collection_name: str, document_id: str) -> bool:
        """Delete all points belonging to a specific document."""
        try:
            await self.client.delete(
                collection_name=collection_name,
                points_selector=rest.FilterSelector(
                    filter=rest.Filter(
                        must=[
                            rest.FieldCondition(
                                key="document_id",
                                match=rest.MatchValue(value=document_id)
                            )
                        ]
                    )
                )
            )
            return True
        except Exception as e:
            logger.error(f"Failed to delete document {document_id} from Qdrant: {e}")
            return False
            
    def _build_filter(self, filters: dict[str, Any]) -> rest.Filter:
        """Convert basic dict filter to Qdrant Filter."""
        must_conditions = []
        for key, value in filters.items():
            if isinstance(value, list):
                must_conditions.append(
                    rest.FieldCondition(
                        key=key,
                        match=rest.MatchAny(any=value)
                    )
                )
            else:
                must_conditions.append(
                    rest.FieldCondition(
                        key=key,
                        match=rest.MatchValue(value=value)
                    )
                )
                
        return rest.Filter(must=must_conditions)
