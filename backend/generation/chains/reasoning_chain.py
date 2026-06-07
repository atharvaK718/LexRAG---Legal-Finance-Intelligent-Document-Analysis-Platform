from typing import Any

from generation.llm.base_llm import BaseLLM
from config.logging_config import get_logger

logger = get_logger(__name__)

class ReasoningChain:
    """
    Executes a Chain-of-Thought reasoning process for complex legal queries.
    """
    
    def __init__(self, llm: BaseLLM):
        self.llm = llm
        self.system_prompt = """You are an expert Legal AI assistant. 
Follow this step-by-step reasoning framework:
1. Identify relevant provisions in the provided context.
2. Analyze each provision's applicability to the query.
3. Consider defined terms.
4. Evaluate conditions, exceptions, and temporal aspects (deadlines).
5. Synthesize a conclusion.
ALWAYS cite your sources inline using [Source: Document Name, Section X].
If the context does not contain the answer, state that explicitly. Do not hallucinate."""

    async def execute(self, query: str, context: str) -> str:
        logger.info("Executing ReasoningChain")
        
        prompt = f"""
Query: {query}

Context:
{context}

Provide a comprehensive, well-reasoned answer based strictly on the context above.
"""
        
        response = await self.llm.generate(prompt, self.system_prompt)
        return response
