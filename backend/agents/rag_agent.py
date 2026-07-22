from typing import TypedDict, Annotated, Sequence, Any
import operator
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

from config.logging_config import get_logger
from retrieval.retrieval_pipeline import RetrievalPipeline
from generation.generation_pipeline import GenerationPipeline

logger = get_logger(__name__)

# Define State
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    query: str
    filters: dict[str, Any]
    plan: list[str]
    retrieval_result: dict[str, Any]
    generation_result: dict[str, Any]
    verification_status: str

class RagAgent:
    """
    LangGraph-based Agentic RAG.
    Orchestrates planning, retrieving, analyzing, and verifying complex queries.
    """
    
    def __init__(self, retrieval_pipeline: RetrievalPipeline, generation_pipeline: GenerationPipeline):
        self.retrieval_pipeline = retrieval_pipeline
        self.generation_pipeline = generation_pipeline
        self.graph = self._build_graph()
        
    def _build_graph(self):
        logger.info("Building LangGraph agent")
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("planner", self._plan_step)
        workflow.add_node("retriever", self._retrieve_step)
        workflow.add_node("synthesizer", self._synthesize_step)
        workflow.add_node("verifier", self._verify_step)
        
        # Define edges
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "retriever")
        workflow.add_edge("retriever", "synthesizer")
        workflow.add_edge("synthesizer", "verifier")
        workflow.add_conditional_edges(
            "verifier",
            self._check_verification,
            {
                "pass": END,
                "fail": "retriever" # Retry retrieval with different strategy
            }
        )
        
        return workflow.compile()
        
    async def _plan_step(self, state: AgentState):
        """Break down complex query into steps."""
        logger.debug("Agent: Planning step")
        # LLM call to create plan (Mocked for now)
        return {"plan": ["Find definitions", "Find obligations", "Compare"]}
        
    async def _retrieve_step(self, state: AgentState):
        """Execute retrieval tools based on plan."""
        logger.debug("Agent: Retrieval step")
        query = state.get("query", "")
        filters = state.get("filters", {})
        result = await self.retrieval_pipeline.retrieve_and_assemble(query, filters)
        return {"retrieval_result": result}
        
    async def _synthesize_step(self, state: AgentState):
        """Generate answer from context."""
        logger.debug("Agent: Synthesis step")
        retrieval_result = state.get("retrieval_result", {})
        result = await self.generation_pipeline.generate_and_verify(retrieval_result)
        
        answer = result.get("answer", "")
        return {
            "generation_result": result,
            "messages": [AIMessage(content=answer)]
        }
        
    async def _verify_step(self, state: AgentState):
        """Verify the generated answer."""
        logger.debug("Agent: Verification step")
        gen_result = state.get("generation_result", {})
        
        # Check verification status from generation pipeline
        status = "pass"
        if not gen_result.get("verification", {}).get("is_supported", True):
             status = "fail"
             
        return {"verification_status": status}
        
    def _check_verification(self, state: AgentState):
        """Conditional routing based on verification."""
        return state.get("verification_status", "fail")
