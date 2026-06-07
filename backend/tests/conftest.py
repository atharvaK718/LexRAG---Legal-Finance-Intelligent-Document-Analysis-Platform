import pytest
import pytest_asyncio
from typing import AsyncGenerator
from unittest.mock import MagicMock

# Base mock setups for tests
@pytest.fixture
def mock_qdrant() -> MagicMock:
    return MagicMock()

@pytest.fixture
def mock_elasticsearch() -> MagicMock:
    return MagicMock()

@pytest.fixture
def mock_neo4j() -> MagicMock:
    return MagicMock()

@pytest.fixture
def mock_llm() -> MagicMock:
    llm = MagicMock()
    llm.generate.return_value = "Mock response."
    return llm
