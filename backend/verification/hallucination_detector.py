from typing import Any

from .attribution_checker import AttributionChecker
from .numerical_verifier import NumericalVerifier
from config.logging_config import get_logger

logger = get_logger(__name__)

class HallucinationDetector:
    """
    Combines multiple verification signals to detect hallucinations.
    """
    
    def __init__(self):
        self.attribution_checker = AttributionChecker()
        self.numerical_verifier = NumericalVerifier()
        
    async def detect(self, response_text: str, context: str) -> dict[str, Any]:
        logger.info("Running Hallucination Detection")
        
        # 1. Check Attribution
        attr_result = await self.attribution_checker.check(response_text, context)
        
        # 2. Check Numbers
        num_result = await self.numerical_verifier.verify(response_text, context)
        
        # 3. Composite Score
        composite_score = (attr_result["attribution_score"] * 0.7) + (num_result["numerical_score"] * 0.3)
        
        # 4. Classification
        classification = "GROUNDED"
        if composite_score < 0.7 or num_result["status"] == "FLAG":
            classification = "HALLUCINATED"
        elif composite_score < 0.9:
            classification = "PARTIALLY_GROUNDED"
            
        return {
            "classification": classification,
            "confidence_score": composite_score,
            "details": {
                "attribution": attr_result,
                "numerical": num_result
            }
        }
