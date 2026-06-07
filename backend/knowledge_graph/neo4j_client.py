from typing import Any, Optional
from neo4j import AsyncGraphDatabase, AsyncDriver

from config.settings import settings
from config.logging_config import get_logger

logger = get_logger(__name__)

class Neo4jClient:
    """Async client for Neo4j Knowledge Graph."""
    
    def __init__(self):
        try:
            self.driver: AsyncDriver = AsyncGraphDatabase.driver(
                settings.neo4j.NEO4J_URI,
                auth=(settings.neo4j.NEO4J_USER, settings.neo4j.NEO4J_PASSWORD)
            )
        except Exception as e:
            logger.error(f"Failed to initialize Neo4j client: {e}")
            self.driver = None

    async def close(self):
        if self.driver:
            await self.driver.close()
            
    async def execute_query(self, query: str, parameters: Optional[dict[str, Any]] = None) -> list[dict[str, Any]]:
        """Execute a Cypher query."""
        if not self.driver:
            return []
            
        try:
            async with self.driver.session() as session:
                result = await session.run(query, parameters or {})
                records = await result.data()
                return records
        except Exception as e:
            logger.error(f"Neo4j query execution failed: {e}")
            return []
            
    async def setup_constraints(self):
        """Setup uniqueness constraints and indexes."""
        queries = [
            "CREATE CONSTRAINT document_id IF NOT EXISTS FOR (d:Document) REQUIRE d.id IS UNIQUE",
            "CREATE CONSTRAINT chunk_id IF NOT EXISTS FOR (c:Chunk) REQUIRE c.id IS UNIQUE",
            "CREATE CONSTRAINT term_name IF NOT EXISTS FOR (t:DefinedTerm) REQUIRE t.name IS UNIQUE",
            "CREATE CONSTRAINT party_name IF NOT EXISTS FOR (p:Party) REQUIRE p.name IS UNIQUE",
            "CREATE INDEX section_path IF NOT EXISTS FOR (c:Chunk) ON (c.section_path)"
        ]
        
        for q in queries:
            await self.execute_query(q)
        logger.info("Neo4j constraints and indexes configured.")
