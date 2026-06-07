from typing import Any

from config.logging_config import get_logger

logger = get_logger(__name__)

class ChunkEnricher:
    """
    Enriches chunks with additional metadata to improve retrieval.
    This includes summaries, hypothetical questions, and entity extraction.
    """
    
    def enrich(self, chunk: dict[str, Any]) -> dict[str, Any]:
        """
        Enrich a single chunk.
        In production, this would batch LLM calls for efficiency.
        """
        text = chunk["text"]
        
        # Simulated enrichment
        # 1. Summary
        chunk["summary"] = self._generate_summary(text)
        
        # 2. Key Entities
        entities = self._extract_entities(text)
        chunk["metadata"]["entities"] = entities
        
        # 3. Hypothetical Questions (for HyDE-style indexing)
        questions = self._generate_questions(text)
        chunk["metadata"]["hypothetical_questions"] = questions
        
        return chunk
        
    def _generate_summary(self, text: str) -> str:
        """Simulate LLM summary generation."""
        # Just grab the first sentence as a proxy for summary for now
        return text.split(". ")[0][:200] + "..." if text else ""
        
    def _extract_entities(self, text: str) -> list[str]:
        """Simulate NER."""
        entities = []
        if "$" in text:
            entities.append("Financial Amount")
        if "Inc." in text or "LLC" in text:
            entities.append("Company")
        return entities
        
    def _generate_questions(self, text: str) -> list[str]:
        """Simulate generating questions this chunk could answer."""
        return ["What does this section cover?"]
