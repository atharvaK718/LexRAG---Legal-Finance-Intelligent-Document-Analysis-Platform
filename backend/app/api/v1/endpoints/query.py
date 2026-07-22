from fastapi import APIRouter, Depends, HTTPException, status
from typing import Any
from langchain_core.messages import HumanMessage

from app.api.v1.schemas.query_schemas import QueryRequest, QueryResponse
from retrieval.retrieval_pipeline import RetrievalPipeline
from generation.generation_pipeline import GenerationPipeline
from retrieval.retrievers.hybrid_retriever import HybridRetriever
from retrieval.retrievers.graph_retriever import GraphRetriever
from vectorstore.qdrant_store import QdrantStore
from search.elasticsearch_store import ElasticsearchStore
from embeddings.embedding_manager import EmbeddingManager
from knowledge_graph.neo4j_client import Neo4jClient
from agents.rag_agent import RagAgent
from config.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()

# In a real app, these would be injected via dependencies
qdrant = QdrantStore()
es = ElasticsearchStore()
embedder = EmbeddingManager()
neo4j = Neo4jClient()

hybrid_retriever = HybridRetriever(qdrant, es, embedder)
graph_retriever = GraphRetriever(neo4j)

retrieval_pipeline = RetrievalPipeline(hybrid_retriever, graph_retriever)
generation_pipeline = GenerationPipeline()
rag_agent = RagAgent(retrieval_pipeline, generation_pipeline)

@router.post("/", response_model=QueryResponse)
async def execute_query(request: QueryRequest) -> Any:
    """
    Execute a RAG query against the knowledge base.
    """
    logger.info(f"Received query: {request.query}")
    
    try:
        # Build filters from request
        filters = request.filters or {}
        if request.document_ids:
            filters["document_id"] = request.document_ids
        if request.collection_id:
            filters["collection_id"] = request.collection_id
            
        # Run LangGraph Agent
        state = {
            "messages": [HumanMessage(content=request.query)],
            "query": request.query,
            "filters": filters
        }
        
        # ainvoke for async graph execution
        final_state = await rag_agent.graph.ainvoke(state)
        
        # Return generation result stored in state
        return final_state.get("generation_result", {})
        
    except Exception as e:
        logger.error(f"Query execution failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process query."
        )
