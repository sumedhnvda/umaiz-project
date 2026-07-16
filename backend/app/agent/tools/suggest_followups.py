from langchain_core.tools import tool
from pydantic import BaseModel, Field
from typing import Optional
from ..llm import llm_primary
from langchain_core.messages import SystemMessage, HumanMessage
import json
from ...database import SessionLocal
from ...models.interaction import Interaction

class SuggestFollowupsInput(BaseModel):
    hcp_id: Optional[int] = Field(None, description="The ID of the HCP.")
    current_draft: str = Field(description="The current interaction details so far.")

@tool(args_schema=SuggestFollowupsInput)
def suggest_followups(current_draft: str, hcp_id: Optional[int] = None) -> str:
    """Returns 2-4 concrete next-best-actions based on current interaction and history."""
    history = ""
    if hcp_id:
        db = SessionLocal()
        try:
            past_interactions = db.query(Interaction).filter(Interaction.hcp_id == hcp_id).order_by(Interaction.occurred_at.desc()).limit(3).all()
            if past_interactions:
                history = "Past Interactions:\n" + "\n".join([f"- {i.occurred_at.strftime('%Y-%m-%d')} ({i.interaction_type}): {i.outcomes}" for i in past_interactions if i.occurred_at])
        finally:
            db.close()
            
    prompt = f"""Suggest 2-4 concrete, short next-best-actions (follow-up tasks) for this pharma rep.
Current Interaction Draft: {current_draft}
{history}

Return as a JSON array of strings:
["Schedule follow-up in 2 weeks", "Send PDF"]
"""
    response = llm_primary.invoke([
        SystemMessage(content="You suggest concise follow-up actions. Output valid JSON array of strings only."),
        HumanMessage(content=prompt)
    ])
    
    try:
        data = json.loads(response.content)
        return json.dumps(data)
    except json.JSONDecodeError:
        return response.content
