from typing import Any
import re

from config.logging_config import get_logger

logger = get_logger(__name__)

class NumericalVerifier:
    """
    Verifies that numbers present in the generated answer match the numbers in the source context.
    Critical for financial documents.
    """
    
    async def verify(self, response_text: str, context: str) -> dict[str, Any]:
        logger.info("Running Numerical Verification")
        
        # 1. Extract numbers from response
        # Improved regex to catch currency, percentages, commas, decimals
        num_pattern = r"\$?\d{1,3}(?:,\d{3})*(?:\.\d+)?%?"
        
        response_nums = set(re.findall(num_pattern, response_text))
        context_nums = set(re.findall(num_pattern, context))
        
        missing_nums = []
        for num in response_nums:
            # We don't verify small generic numbers like "1", "2"
            clean_num = num.replace(",", "").replace("$", "").replace("%", "")
            try:
                if float(clean_num) < 10 and clean_num == num:
                    continue
            except ValueError:
                pass
                
            if num not in context_nums:
                missing_nums.append(num)
                
        score = 1.0
        if response_nums:
            score = 1.0 - (len(missing_nums) / len(response_nums))
            
        status = "PASS"
        if missing_nums:
            status = "FLAG"
            logger.warning(f"Numerical mismatch found. Missing from context: {missing_nums}")
            
        return {
            "numerical_score": score,
            "missing_numbers": missing_nums,
            "status": status
        }
