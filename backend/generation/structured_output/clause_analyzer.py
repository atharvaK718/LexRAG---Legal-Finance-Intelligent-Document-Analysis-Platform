from typing import Any, Optional
from pydantic import BaseModel, Field

from generation.llm.base_llm import BaseLLM
from config.logging_config import get_logger

logger = get_logger(__name__)


class ClauseAnalysisOutput(BaseModel):
    clause_type: str = Field(description="The type of clause (e.g., Indemnification, Termination)")
    obligated_party: Optional[str] = Field(None, description="Party holding the obligation")
    benefited_party: Optional[str] = Field(None, description="Party benefiting from the obligation")
    obligation_type: str = Field("permissive", description="mandatory, permissive, or prohibitive")
    conditions: list[str] = Field(default_factory=list, description="Conditions that trigger the clause")
    exceptions: list[str] = Field(default_factory=list, description="Exceptions to the clause")
    remedies: list[str] = Field(default_factory=list, description="Remedies available")
    risk_assessment: str = Field(description="Brief assessment of risk associated with this clause")
    sources: list[str] = Field(default_factory=list, description="Source citations used for this analysis")


class ClauseAnalyzer:
    """
    Analyzes a legal clause and extracts structured data.
    """
    
    def __init__(self, llm: BaseLLM):
        self.llm = llm
        self.system_prompt = """You are a legal document analyzer.
Extract the structured information from the provided clause context.
Adhere strictly to the requested schema."""

    async def analyze(self, query: str, context: str) -> ClauseAnalysisOutput:
        logger.info("Executing ClauseAnalyzer")
        
        prompt = f"""
Analyze the following context based on the query: "{query}"

Context:
{context}
"""
        
        # Call the LLM to generate structured output based on the Pydantic schema
        result = await self.llm.generate_structured(
            prompt=prompt,
            system_message=self.system_prompt,
            response_format=ClauseAnalysisOutput
        )
        return result
