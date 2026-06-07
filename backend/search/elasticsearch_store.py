from typing import Any, Optional
from elasticsearch import AsyncElasticsearch
from elasticsearch.helpers import async_bulk

from config.settings import settings
from config.logging_config import get_logger

logger = get_logger(__name__)

class ElasticsearchStore:
    """
    Elasticsearch wrapper for BM25 sparse search and metadata filtering.
    """
    
    def __init__(self):
        auth = None
        if settings.es.ELASTICSEARCH_USER and settings.es.ELASTICSEARCH_PASSWORD:
            auth = (settings.es.ELASTICSEARCH_USER, settings.es.ELASTICSEARCH_PASSWORD)
            
        self.client = AsyncElasticsearch(
            settings.es.ELASTICSEARCH_URL,
            basic_auth=auth,
            verify_certs=False
        )
        self.index_name = settings.es.ELASTICSEARCH_INDEX_NAME

    async def create_index(self) -> bool:
        """Create index with custom analyzer for legal text."""
        try:
            if await self.client.indices.exists(index=self.index_name):
                logger.info(f"Elasticsearch index {self.index_name} already exists.")
                return True
                
            index_settings = {
                "settings": {
                    "analysis": {
                        "analyzer": {
                            "legal_analyzer": {
                                "type": "custom",
                                "tokenizer": "standard",
                                "filter": [
                                    "lowercase",
                                    "asciifolding",
                                    "english_stop",
                                    "english_stemmer"
                                ]
                            }
                        },
                        "filter": {
                            "english_stop": {
                                "type": "stop",
                                "stopwords": "_english_"
                            },
                            "english_stemmer": {
                                "type": "stemmer",
                                "language": "english"
                            }
                        }
                    }
                },
                "mappings": {
                    "properties": {
                        "document_id": {"type": "keyword"},
                        "chunk_id": {"type": "keyword"},
                        "text": {
                            "type": "text",
                            "analyzer": "legal_analyzer",
                            "search_analyzer": "legal_analyzer"
                        },
                        "chunk_type": {"type": "keyword"},
                        "section_path": {"type": "text"},
                        # We can add dynamic templates for metadata
                    }
                }
            }
            
            await self.client.indices.create(index=self.index_name, body=index_settings)
            logger.info(f"Created Elasticsearch index {self.index_name}")
            return True
        except Exception as e:
            logger.error(f"Failed to create Elasticsearch index: {e}")
            return False

    async def index_chunks(self, chunks: list[dict[str, Any]]) -> bool:
        """Bulk index chunks."""
        if not chunks:
            return True
            
        actions = []
        for chunk in chunks:
            action = {
                "_op_type": "index",
                "_index": self.index_name,
                "_id": chunk.get("id"),
                "_source": {
                    "document_id": chunk.get("document_id"),
                    "chunk_id": chunk.get("id"),
                    "text": chunk.get("text"),
                    "chunk_type": chunk.get("chunk_type"),
                    "section_path": chunk.get("section_path"),
                    **chunk.get("metadata", {})
                }
            }
            actions.append(action)
            
        try:
            success, failed = await async_bulk(self.client, actions)
            if failed:
                logger.warning(f"Failed to index {len(failed)} chunks in ES")
            return True
        except Exception as e:
            logger.error(f"Failed to bulk index in ES: {e}")
            return False

    async def search(self, query: str, limit: int = 10, filters: Optional[dict[str, Any]] = None) -> list[dict[str, Any]]:
        """BM25 search."""
        try:
            must_clauses: list[dict] = [
                {"match": {"text": query}}
            ]
            
            filter_clauses: list[dict] = []
            if filters:
                for k, v in filters.items():
                    if isinstance(v, list):
                        filter_clauses.append({"terms": {k: v}})
                    else:
                        filter_clauses.append({"term": {k: v}})
            
            query_body = {
                "query": {
                    "bool": {
                        "must": must_clauses,
                        "filter": filter_clauses
                    }
                },
                "size": limit
            }
            
            response = await self.client.search(index=self.index_name, body=query_body)
            
            results = []
            for hit in response["hits"]["hits"]:
                results.append({
                    "id": hit["_id"],
                    "score": hit["_score"],
                    "source": hit["_source"]
                })
                
            return results
        except Exception as e:
            logger.error(f"Elasticsearch search failed: {e}")
            return []
            
    async def delete_by_document(self, document_id: str) -> bool:
        """Delete all chunks for a document."""
        try:
            query = {
                "query": {
                    "term": {
                        "document_id": document_id
                    }
                }
            }
            await self.client.delete_by_query(index=self.index_name, body=query)
            return True
        except Exception as e:
            logger.error(f"Failed to delete document {document_id} from ES: {e}")
            return False
