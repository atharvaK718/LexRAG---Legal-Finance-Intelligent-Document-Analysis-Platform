from abc import ABC, abstractmethod
from typing import Any, AsyncGenerator

class BaseLLM(ABC):
    """Abstract interface for LLM providers."""
    
    @abstractmethod
    async def generate(self, prompt: str, system_message: str, **kwargs: Any) -> str:
        """Generate a complete text response."""
        pass
        
    @abstractmethod
    async def generate_stream(self, prompt: str, system_message: str, **kwargs: Any) -> AsyncGenerator[str, None]:
        """Generate a streaming response."""
        pass
        
    @abstractmethod
    async def generate_structured(self, prompt: str, system_message: str, response_format: Any, **kwargs: Any) -> Any:
        """Generate structured output adhering to a Pydantic schema."""
        pass
