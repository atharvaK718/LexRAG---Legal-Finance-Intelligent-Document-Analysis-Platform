from typing import Any, Optional

from .base_retriever import BaseRetriever
from knowledge_graph.neo4j_client import Neo4jClient
from config.logging_config import get_logger

logger = get_logger(__name__)

class GraphRetriever(BaseRetriever):
    """
    Retrieves connected chunks based on relationships in the knowledge graph.
    Used to expand context with definitions, cross-references, and related obligations.
    """
    
    def __init__(self, neo4j_client: Neo4jClient):
        self.client = neo4j_client
        
    async def retrieve(self, query: str, top_k: int = 10, filters: Optional[dict[str, Any]] = None, **kwargs: Any) -> list[dict[str, Any]]:
        """
        In graph retrieval, 'query' usually implies starting node IDs or entities.
        Here we assume kwargs contains 'base_chunks' to traverse from.
        """
        base_chunks = kwargs.get("base_chunks", [])
        if not base_chunks:
            return []
            
        logger.info(f"Executing graph retrieval from {len(base_chunks)} base chunks")
        
        chunk_ids = [c["id"] for c in base_chunks]
        
        # Query: Find definitions for terms used in base chunks
        cypher_defs = """
        MATCH (c:Chunk)-[:DEFINES]->(t:DefinedTerm)<-[:USES]-(base:Chunk)
        WHERE base.id IN $chunk_ids AND c.id <> base.id
        RETURN c.id AS id, c.text AS text, c.section_path AS section_path, t.name AS term, 'definition' AS relation
        LIMIT $limit
        """
        
        # Query: Find cross-referenced sections
        cypher_refs = """
        MATCH (c:Chunk)<-[:REFERENCES]-(base:Chunk)
        WHERE base.id IN $chunk_ids AND c.id <> base.id
        RETURN c.id AS id, c.text AS text, c.section_path AS section_path, 'cross_reference' AS relation
        LIMIT $limit
        """
        
        graph_results = []
        
        def_records = await self.client.execute_query(cypher_defs, {"chunk_ids": chunk_ids, "limit": top_k // 2})
        for r in def_records:
            graph_results.append({
                "id": r["id"],
                "payload": {
                    "text": r["text"],
                    "section_path": r["section_path"],
                    "chunk_type": "definition",
                    "graph_relation": r["relation"],
                    "defined_term": r["term"]
                }
            })
            
        ref_records = await self.client.execute_query(cypher_refs, {"chunk_ids": chunk_ids, "limit": top_k // 2})
        for r in ref_records:
             graph_results.append({
                "id": r["id"],
                "payload": {
                    "text": r["text"],
                    "section_path": r["section_path"],
                    "chunk_type": "text",
                    "graph_relation": r["relation"]
                }
            })
            
        return graph_results
