# LexRAG Architecture

LexRAG leverages an Agentic Hybrid-RAG approach to answer complex legal and financial queries with high accuracy and traceablity.

## Core Flow

1. **User Query**: Received via the Next.js frontend and routed to the FastAPI `/query` endpoint.
2. **Agentic Router (LangGraph)**:
   - A supervisor agent classifies the intent of the query (e.g., Factual Extraction, Comparison, Definition Lookup, Legal Reasoning).
   - The query is routed to the appropriate specialized sub-graph.
3. **Hybrid Retrieval**:
   - **Dense Retrieval (Qdrant)**: Extracts semantic meaning and conceptual similarity.
   - **Sparse Retrieval (Elasticsearch)**: Extracts exact keyword matches (e.g., specific clause numbers like "Section 4.2(a)").
   - **Graph Retrieval (Neo4j)**: Extracts entity relationships (e.g., "Company A is a subsidiary of Company B").
4. **Re-ranking**: Results from all three retrieval streams are scored and re-ranked using a Cross-Encoder to select the top `K` most relevant chunks.
5. **Generation & Verification**:
   - The LLM (Google Gemini `gemini-1.5-pro`) generates the answer with strict citations to the retrieved chunks.
   - An internal verifier agent checks the answer against the source chunks for hallucinations (Faithfulness).
6. **Response**: The verified answer, confidence score, and source citations are returned to the user.

## Telemetry & Observability

We use **LangSmith** to trace every agent invocation, tool call, and LLM generation. 
- Ensure `LANGCHAIN_TRACING_V2="true"` in your `.env`.
- Look for the project `lexrag-prod` in your LangSmith dashboard to debug state transitions.
