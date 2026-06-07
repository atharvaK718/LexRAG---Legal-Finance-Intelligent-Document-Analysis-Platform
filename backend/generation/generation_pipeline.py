from typing import Any

from .llm.llm_router import LLMRouter
from .chains.reasoning_chain import ReasoningChain
from .chains.comparison_chain import ComparisonChain
from verification.verification_pipeline import VerificationPipeline
from config.logging_config import get_logger

logger = get_logger(__name__)

class GenerationPipeline:
    """
    Orchestrates the generation process: routing, executing chains, and verification.
    """
    
    def __init__(self):
        self.llm_router = LLMRouter()
        self.verifier = VerificationPipeline()
        
    async def generate_and_verify(self, retrieval_result: dict[str, Any]) -> dict[str, Any]:
        """
        Generate answer based on retrieved context, then verify it.
        """
        query = retrieval_result["query"]
        context = retrieval_result["context_string"]
        query_type = retrieval_result["classification"]["query_type"]
        
        logger.info(f"Starting generation pipeline for query type: {query_type}")
        
        # 1. Route to appropriate chain/LLM
        llm = self.llm_router.get_llm(query_type)
        
        if query_type == "COMPARISON":
            chain = ComparisonChain(llm)
        else:
            chain = ReasoningChain(llm)
            
        # 2. Generate initial answer
        logger.debug("Executing chain...")
        response_text = await chain.execute(query, context)
        
        # 3. Verify
        logger.debug("Verifying generation...")
        verification = await self.verifier.verify(response_text, context)
        
        # 4. Fallback / Retry logic (Simplified for template)
        if not verification["is_passed"]:
            logger.warning("Verification failed. Generating fallback response.")
            response_text = "I apologize, but I could not formulate a completely verified answer based on the provided documents. " + \
                            "Here is my analysis with caveats:\n\n" + response_text
                            
            for flag in verification["flags"]:
                response_text += f"\n\n[WARNING: {flag}]"
                
        # 5. Format Output
        final_output = {
            "answer": response_text,
            "confidence": verification["score"],
            "confidence_level": verification["confidence_level"],
            "verification": verification,
            "sources": self._format_sources(retrieval_result["raw_chunks"])
        }
        
        return final_output
        
    def _format_sources(self, raw_chunks: list[dict]) -> list[dict]:
        """Format chunks for the client response."""
        sources = []
        for chunk in raw_chunks:
            payload = chunk.get("payload", {})
            sources.append({
                "document_id": payload.get("document_id"),
                "section_path": payload.get("section_path"),
                "text_excerpt": payload.get("text", "")[:200] + "...",
                "relevance_score": chunk.get("rerank_score", 0.0)
            })
        return sources
