from typing import Any
import json

from config.logging_config import get_logger
from config.settings import settings
from .base_llm import BaseLLM

logger = get_logger(__name__)

class MockLLM(BaseLLM):
    """Mock LLM for template implementation without actual API calls."""
    
    async def generate(self, prompt: str, system_message: str, **kwargs: Any) -> str:
        logger.info("MockLLM generating response")
        return "Based on the provided documents, here is the legal analysis you requested. The contract stipulates the obligations clearly. [Source: Document A, Section 1.1]"
        
    async def generate_stream(self, prompt: str, system_message: str, **kwargs: Any):
        words = self.generate(prompt, system_message).split()
        for w in words:
            yield w + " "
            
    async def generate_structured(self, prompt: str, system_message: str, response_format: Any, **kwargs: Any) -> Any:
        # Mock structured response
        return response_format()

class LLMRouter:
    """
    Routes queries to the appropriate LLM model based on complexity and cost.
    """
    
    def __init__(self):
        # In a real app, instantiate Gemini (Primary) and Azure OpenAI (Secondary) clients here
        self.primary_llm = MockLLM() # Represents Gemini
        self.fast_llm = MockLLM() # Represents Azure OpenAI fallback
        
    def get_llm(self, query_type: str, budget_tokens: int = 4000) -> BaseLLM:
        """Select appropriate LLM."""
        # Route complex reasoning to best model
        if query_type in ["LEGAL_REASONING", "COMPARISON", "MULTI_HOP"]:
            logger.debug("Routing complex query to Primary LLM")
            return self.primary_llm
            
        # Route simple extraction to fast model
        logger.debug("Routing simple query to Fast LLM")
        return self.fast_llm
