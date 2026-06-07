from typing import Any

from config.logging_config import get_logger
from .neo4j_client import Neo4jClient

logger = get_logger(__name__)

class GraphBuilder:
    """
    Builds the Neo4j Knowledge Graph from ingested documents and chunks.
    """
    
    def __init__(self, client: Neo4jClient):
        self.client = client
        
    async def build_from_document(self, document_id: str, metadata: dict[str, Any], chunks: list[dict[str, Any]]) -> bool:
        """
        Populate the graph with a document's entities and structure.
        """
        logger.info(f"Building knowledge graph for document {document_id}")
        
        if not self.client.driver:
            return False
            
        try:
            # 1. Create Document Node
            doc_query = """
            MERGE (d:Document {id: $doc_id})
            SET d.title = $title,
                d.type = $doc_type
            """
            await self.client.execute_query(doc_query, {
                "doc_id": document_id,
                "title": metadata.get("title", ""),
                "doc_type": metadata.get("document_type", "unknown")
            })
            
            # 2. Create Parties and link to Document
            parties = metadata.get("parties", [])
            for party in parties:
                party_query = """
                MERGE (p:Party {name: $party_name})
                WITH p
                MATCH (d:Document {id: $doc_id})
                MERGE (p)-[r:IS_PARTY_TO {role: $role}]->(d)
                """
                await self.client.execute_query(party_query, {
                    "party_name": party.get("name", "Unknown"),
                    "role": party.get("role", "Party"),
                    "doc_id": document_id
                })
                
            # 3. Create Chunks and Hierarchy
            for i, chunk in enumerate(chunks):
                chunk_id = f"{document_id}_{i}"
                
                chunk_query = """
                MERGE (c:Chunk {id: $chunk_id})
                SET c.text = $text,
                    c.type = $chunk_type,
                    c.section_path = $section_path
                WITH c
                MATCH (d:Document {id: $doc_id})
                MERGE (d)-[:CONTAINS]->(c)
                """
                await self.client.execute_query(chunk_query, {
                    "chunk_id": chunk_id,
                    "text": chunk.get("text", "")[:500], # Store snippet
                    "chunk_type": chunk.get("chunk_type", "text"),
                    "section_path": chunk.get("section_path", ""),
                    "doc_id": document_id
                })
                
                # Link Defined Terms
                if chunk.get("chunk_type") == "definition":
                    term = chunk.get("metadata", {}).get("defined_term")
                    if term:
                        term_query = """
                        MERGE (t:DefinedTerm {name: $term})
                        WITH t
                        MATCH (c:Chunk {id: $chunk_id})
                        MERGE (c)-[:DEFINES]->(t)
                        """
                        await self.client.execute_query(term_query, {
                            "term": term,
                            "chunk_id": chunk_id
                        })
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to build graph for {document_id}: {e}")
            return False
