from typing import Any

from .hallucination_detector import HallucinationDetector
from config.logging_config import get_logger

logger = get_logger(__name__)

class VerificationPipeline:
    """
    Orchestrates post-generation verification checks.
    """
    
    def __init__(self):
        self.hallucination_detector = HallucinationDetector()
        
    async def verify(self, response_text: str, context: str) -> dict[str, Any]:
        """
        Run all verification steps on the generated response.
        Returns a dictionary with metrics and flags.
        """
        logger.info("Starting verification pipeline")
        
        result = await self.hallucination_detector.detect(response_text, context)
        
        flags = []
        if result["classification"] != "GROUNDED":
            if result["details"]["attribution"]["status"] == "FLAG":
                flags.append("Some claims could not be verified against the source text.")
            if result["details"]["numerical"]["status"] == "FLAG":
                nums = ", ".join(result["details"]["numerical"]["missing_numbers"])
                flags.append(f"Warning: The following numbers in the response could not be found in the source documents: {nums}")
                
        verification_data = {
            "is_passed": result["classification"] in ["GROUNDED", "PARTIALLY_GROUNDED"],
            "confidence_level": "HIGH" if result["classification"] == "GROUNDED" else "LOW",
            "score": result["confidence_score"],
            "flags": flags,
            "raw_results": result
        }
        
        return verification_data
