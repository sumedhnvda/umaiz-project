from pydantic import BaseModel
from typing import Optional, Any

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    reply: str
    interaction_draft: Optional[Any] = None
    interaction_patch: Optional[Any] = None
