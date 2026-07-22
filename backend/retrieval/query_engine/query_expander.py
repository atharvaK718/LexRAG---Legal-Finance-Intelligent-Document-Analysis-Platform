from typing import Any

from config.logging_config import get_logger

logger = get_logger(__name__)

class QueryExpander:
    """
    Expands the query with synonyms, related terms, and legal variants
    to improve recall during retrieval.
    """
    
    async def expand(self, query: str) -> list[str]:
        """Generate variations of the query."""
        logger.debug("Expanding query")
        
        expansions = [query]
        
        # In a real scenario, this would use an LLM or a domain-specific dictionary
        # to generate meaningful variations.
        query_lower = query.lower()
        
        # Simple mock expansions based on legal synonyms
        if "breach" in query_lower:
            expansions.append(query_lower.replace("breach", "violation"))
            expansions.append(query_lower.replace("breach", "default"))
        if "terminate" in query_lower:
            expansions.append(query_lower.replace("terminate", "cancel"))
            expansions.append(query_lower.replace("terminate", "end"))
            
        # Cap expansions to original query + 1 variant maximum
        return expansions[:2]
