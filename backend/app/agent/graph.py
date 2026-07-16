from langgraph.graph import StateGraph, END, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import SystemMessage

from .state import AgentState
from .llm import llm_primary
from .tools import ALL_TOOLS
from .prompts import SYSTEM_PROMPT
import re

llm_with_tools = llm_primary.bind_tools(ALL_TOOLS)

def llm_node(state: AgentState):
    messages = state.get("messages", [])
    if not messages or not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages
        
    response = llm_with_tools.invoke(messages)
    
    # We update active_interaction_id if log_interaction was successful.
    active_interaction_id = state.get("active_interaction_id")
    if messages and hasattr(messages[-1], "content"):
        if "Interaction successfully logged. ID:" in messages[-1].content:
            match = re.search(r"ID: (\d+)", messages[-1].content)
            if match:
                active_interaction_id = int(match.group(1))
                
    return {"messages": [response], "active_interaction_id": active_interaction_id}

workflow = StateGraph(AgentState)
workflow.add_node("llm", llm_node)
workflow.add_node("tools", ToolNode(ALL_TOOLS))

workflow.add_edge(START, "llm")
workflow.add_conditional_edges("llm", tools_condition)
workflow.add_edge("tools", "llm")

memory = MemorySaver()
graph = workflow.compile(checkpointer=memory)
