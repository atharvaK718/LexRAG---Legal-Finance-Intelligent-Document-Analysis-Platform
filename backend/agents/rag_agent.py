from typing import TypedDict, Annotated, Sequence
import operator
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

from config.logging_config import get_logger

logger = get_logger(__name__)

# Define State
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    plan: list[str]
    context: list[dict]
    verification_status: str

class RagAgent:
    """
    LangGraph-based Agentic RAG.
    Orchestrates planning, retrieving, analyzing, and verifying complex queries.
    """
    
    def __init__(self):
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
        
    def _plan_step(self, state: AgentState):
        """Break down complex query into steps."""
        logger.debug("Agent: Planning step")
        # LLM call to create plan
        return {"plan": ["Find definitions", "Find obligations", "Compare"]}
        
    def _retrieve_step(self, state: AgentState):
        """Execute retrieval tools based on plan."""
        logger.debug("Agent: Retrieval step")
        # Call RetrievalPipeline
        return {"context": [{"text": "Mock context"}]}
        
    def _synthesize_step(self, state: AgentState):
        """Generate answer from context."""
        logger.debug("Agent: Synthesis step")
        # Call GenerationPipeline
        return {"messages": [AIMessage(content="Generated answer based on context.")]}
        
    def _verify_step(self, state: AgentState):
        """Verify the generated answer."""
        logger.debug("Agent: Verification step")
        # Call VerificationPipeline
        return {"verification_status": "pass"}
        
    def _check_verification(self, state: AgentState):
        """Conditional routing based on verification."""
        return state.get("verification_status", "fail")
