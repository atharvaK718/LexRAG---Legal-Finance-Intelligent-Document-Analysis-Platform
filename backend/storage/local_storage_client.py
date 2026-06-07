import os
import shutil
from typing import BinaryIO, Optional
import aiofiles

from config.settings import settings
from config.logging_config import get_logger

logger = get_logger(__name__)

class LocalStorageClient:
    """Client for interacting with local file system for document storage."""
    
    def __init__(self):
        # We assume LOCAL_STORAGE_DIR is set in environment or settings
        # Defaulting to './data/documents' if not present
        self.storage_dir = os.environ.get('LOCAL_STORAGE_DIR', './data/documents')
        
        # Ensure directory exists
        os.makedirs(self.storage_dir, exist_ok=True)
        logger.info(f"Initialized Local Storage Client at {self.storage_dir}")

    async def upload_file(self, file_stream: BinaryIO, object_name: str) -> Optional[str]:
        """Upload a file to the local storage directory."""
        file_path = os.path.join(self.storage_dir, object_name)
        
        # Ensure subdirectories exist if object_name contains slashes
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        try:
            # We use aiofiles for async file writing, though standard synchronous write 
            # is also okay for simple implementations if aiofiles isn't installed.
            # Assuming file_stream has a .read() method (like a fastapi UploadFile.file)
            with open(file_path, "wb") as f:
                shutil.copyfileobj(file_stream, f)
            
            logger.info(f"Successfully saved file to {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Failed to save file to local storage: {e}")
            return None

    async def get_file_stream(self, object_name: str) -> Optional[BinaryIO]:
        """Get file stream from local storage."""
        file_path = os.path.join(self.storage_dir, object_name)
        
        if not os.path.exists(file_path):
            logger.error(f"File not found in local storage: {file_path}")
            return None
            
        try:
            return open(file_path, 'rb')
        except Exception as e:
            logger.error(f"Failed to retrieve from local storage: {e}")
            return None
