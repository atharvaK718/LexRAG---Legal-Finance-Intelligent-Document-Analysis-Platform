from typing import Any
import asyncio

from config.logging_config import get_logger
from generation.llm.base_llm import BaseLLM

logger = get_logger(__name__)

class FaithfulnessMetric:
    """
    Evaluates if the generated answer is faithful to the retrieved context.
    Uses an LLM-as-a-judge approach.
    """
    
    def __init__(self, judge_llm: BaseLLM):
        self.llm = judge_llm
        
    async def measure(self, answer: str, context: str) -> float:
        """Return a score from 0.0 to 1.0."""
        logger.info("Measuring Faithfulness")
        
        prompt = f"""
Given the context and the answer, evaluate if the answer contains any information that is not supported by the context.
Return ONLY a score between 0.0 and 1.0, where 1.0 means perfectly faithful (no hallucinations) and 0.0 means completely hallucinated.

Context:
{context}

Answer:
{answer}
"""
        try:
            response = await self.llm.generate(prompt, "You are an impartial judge.")
            # Simple extraction logic for the template
            import re
            match = re.search(r"0\.\d+|1\.0", response)
            if match:
                return float(match.group(0))
            return 0.5
        except Exception as e:
            logger.error(f"Faithfulness measurement failed: {e}")
            return 0.0
