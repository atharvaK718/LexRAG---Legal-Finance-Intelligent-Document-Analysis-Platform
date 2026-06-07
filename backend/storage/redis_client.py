import redis.asyncio as redis
from typing import Any, Optional
import json

from config.settings import settings
from config.logging_config import get_logger

logger = get_logger(__name__)


class RedisClient:
    """Async Redis client for caching and rate limiting."""
    
    def __init__(self):
        self.pool = redis.ConnectionPool.from_url(
            settings.redis.REDIS_URL, decode_responses=True
        )
        self.client = redis.Redis(connection_pool=self.pool)

    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        try:
            val = await self.client.get(key)
            if val:
                return json.loads(val)
            return None
        except Exception as e:
            logger.error(f"Redis get error: {e}")
            return None

    async def set(self, key: str, value: Any, expire_seconds: int = 3600) -> bool:
        """Set value in cache with expiration."""
        try:
            val_str = json.dumps(value)
            await self.client.set(key, val_str, ex=expire_seconds)
            return True
        except Exception as e:
            logger.error(f"Redis set error: {e}")
            return False
            
    async def close(self):
        """Close connections."""
        await self.client.close()
