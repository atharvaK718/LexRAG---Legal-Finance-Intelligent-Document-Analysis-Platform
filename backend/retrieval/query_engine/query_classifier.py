from typing import Any

from config.logging_config import get_logger

logger = get_logger(__name__)

class QueryClassifier:
    """
    Classifies queries to determine the best retrieval and generation strategies.
    Uses a fast LLM or a local sequence classification model.
    """
    
    async def classify(self, query: str) -> dict[str, Any]:
        """
        Classify the query intent.
        """
        logger.info(f"Classifying query: '{query}'")
        
        # Simplified classification logic based on keywords for the template
        query_lower = query.lower()
        
        classification = {
            "query_type": "FACTUAL_EXTRACTION",
            "confidence": 0.85
        }
        
        if any(w in query_lower for w in ["compare", "difference between", "versus"]):
            classification["query_type"] = "COMPARISON"
        elif any(w in query_lower for w in ["summarize", "summary of"]):
            classification["query_type"] = "SUMMARIZATION"
        elif any(w in query_lower for w in ["what does", "define", "meaning of"]):
            classification["query_type"] = "DEFINITION_LOOKUP"
        elif any(w in query_lower for w in ["can the", "is it possible", "what happens if", "liable"]):
            classification["query_type"] = "LEGAL_REASONING"
            
        logger.debug(f"Query classified as {classification['query_type']}")
        return classification
