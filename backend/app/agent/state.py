from typing import Annotated, TypedDict, Optional
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    session_id: str
    messages: Annotated[list[BaseMessage], add_messages]
    hcp_context: Optional[dict]       # resolved HCP once known
    interaction_draft: dict        # accumulating structured fields
    active_interaction_id: Optional[int]  # set once logged, enables edit_interaction
    pending_clarification: Optional[str]
