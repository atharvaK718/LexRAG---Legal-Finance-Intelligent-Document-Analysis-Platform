from typing import Any, Optional

from .query_engine.query_classifier import QueryClassifier
from .query_engine.query_expander import QueryExpander
from .retrievers.hybrid_retriever import HybridRetriever
from .retrievers.graph_retriever import GraphRetriever
from .rerankers.cross_encoder_reranker import CrossEncoderReranker
from .postprocessors.context_assembler import ContextAssembler
from config.logging_config import get_logger
from config.settings import settings

logger = get_logger(__name__)

class RetrievalPipeline:
    """
    Orchestrates the entire multi-stage retrieval process.
    """
    
    def __init__(self, hybrid_retriever: HybridRetriever, graph_retriever: GraphRetriever):
        self.classifier = QueryClassifier()
        self.expander = QueryExpander()
        self.hybrid_retriever = hybrid_retriever
        self.graph_retriever = graph_retriever
        self.reranker = CrossEncoderReranker()
        self.assembler = ContextAssembler()
        
    async def retrieve_and_assemble(self, query: str, filters: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        """
        Execute the full retrieval pipeline and return the assembled context string and metadata.
        """
        logger.info(f"Starting retrieval pipeline for: '{query}'")
        
        # 1. Query Understanding
        classification = await self.classifier.classify(query)
        expansions = await self.expander.expand(query)
        
        # Combine base query and expansions
        search_queries = list(set([query] + expansions))
        
        # 2. Broad Retrieval (Hybrid)
        all_retrieved_chunks: dict[str, dict] = {} # Map ID to chunk to deduplicate
        
        for sq in search_queries:
            # We fetch more chunks to ensure a good pool for reranking
            results = await self.hybrid_retriever.retrieve(
                query=sq, 
                top_k=settings.rag.TOP_K_DENSE, 
                filters=filters
            )
            for r in results:
                all_retrieved_chunks[r["id"]] = r
                
        base_chunks = list(all_retrieved_chunks.values())
        
        # 3. Graph Retrieval (Expansion)
        if classification["query_type"] in ["LEGAL_REASONING", "DEFINITION_LOOKUP", "MULTI_HOP"]:
            graph_results = await self.graph_retriever.retrieve(
                query=query,
                base_chunks=base_chunks[:10], # Only expand from top 10 to avoid noise
                top_k=settings.rag.TOP_K_GRAPH
            )
            for r in graph_results:
                if r["id"] not in all_retrieved_chunks:
                    all_retrieved_chunks[r["id"]] = r
                    base_chunks.append(r)
                    
        # 4. Reranking
        # We need the full list to rerank
        reranked_chunks = await self.reranker.rerank(
            query=query, 
            chunks=base_chunks, 
            top_k=settings.rag.TOP_K_RERANK
        )
        
        # 5. Assembly
        context_string = self.assembler.assemble(reranked_chunks)
        
        return {
            "query": query,
            "classification": classification,
            "context_string": context_string,
            "retrieved_chunk_ids": [c["id"] for c in reranked_chunks],
            "raw_chunks": reranked_chunks
        }
