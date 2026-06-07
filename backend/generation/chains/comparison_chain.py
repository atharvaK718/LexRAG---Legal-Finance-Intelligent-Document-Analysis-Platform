from typing import Any

from generation.llm.base_llm import BaseLLM
from config.logging_config import get_logger

logger = get_logger(__name__)

class ComparisonChain:
    """
    Chain for comparing clauses across multiple documents.
    """
    
    def __init__(self, llm: BaseLLM):
        self.llm = llm
        self.system_prompt = """You are an expert Legal AI assistant specializing in contract comparison.
Compare the relevant provisions from the provided documents.
Structure your response as follows:
1. Identify the comparison dimension.
2. Extract relevant provisions from each document.
3. Create a structured comparison (use Markdown tables if helpful).
4. Highlight key differences.
5. Assess implications.
Always cite your sources."""

    async def execute(self, query: str, context: str) -> str:
        logger.info("Executing ComparisonChain")
        
        prompt = f"""
Query: {query}

Context from multiple documents:
{context}

Please compare the relevant provisions across the documents provided.
"""
        
        response = await self.llm.generate(prompt, self.system_prompt)
        return response
