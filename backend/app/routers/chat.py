from fastapi import APIRouter
from ..schemas.chat import ChatRequest, ChatResponse
from ..agent.graph import graph
from langchain_core.messages import HumanMessage
import re

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest):
    config = {"configurable": {"thread_id": request.session_id}}
    
    # Check if there is an active interaction in the thread
    state = graph.get_state(config)
    
    messages = [HumanMessage(content=request.message)]
    
    # We invoke the graph with the new message
    result = graph.invoke({"messages": messages}, config)
    
    # Get the last AI message
    final_message = result["messages"][-1].content
    
    interaction_patch = {}
    if result.get("active_interaction_id"):
        from ..database import SessionLocal
        from ..models.interaction import Interaction
        db = SessionLocal()
        try:
            interaction = db.query(Interaction).filter(Interaction.id == result["active_interaction_id"]).first()
            if interaction:
                interaction_patch = {
                    "id": interaction.id,
                    "hcp_id": interaction.hcp_id,
                    "interaction_type": interaction.interaction_type,
                    "topics_discussed": interaction.topics_discussed,
                    "sentiment": interaction.sentiment.value if interaction.sentiment else None,
                    "outcomes": interaction.outcomes,
                    "follow_up_actions": interaction.follow_up_actions,
                    "material_ids": [m.id for m in interaction.materials],
                    "samples": [{"sample_id": s.sample_id, "quantity": s.quantity} for s in interaction.samples]
                }
        finally:
            db.close()
            
    print("Sending interaction patch to frontend:", interaction_patch)
    return ChatResponse(
        reply=final_message,
        interaction_draft={},
        interaction_patch=interaction_patch
    )
