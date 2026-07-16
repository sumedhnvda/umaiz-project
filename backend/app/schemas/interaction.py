from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime
from ..models.interaction import SentimentEnum, CreatedViaEnum

class InteractionSampleBase(BaseModel):
    sample_id: int
    quantity: int

class InteractionSample(InteractionSampleBase):
    class Config:
        from_attributes = True

class InteractionBase(BaseModel):
    hcp_id: Optional[int] = None
    interaction_type: Optional[str] = None
    occurred_at: Optional[datetime] = None
    attendees: Optional[Any] = None
    topics_discussed: Optional[str] = None
    sentiment: Optional[SentimentEnum] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None
    created_via: Optional[CreatedViaEnum] = CreatedViaEnum.form
    raw_chat_transcript: Optional[str] = None

class InteractionCreate(InteractionBase):
    material_ids: Optional[List[int]] = []
    samples: Optional[List[InteractionSampleBase]] = []

class InteractionUpdate(InteractionBase):
    material_ids: Optional[List[int]] = None
    samples: Optional[List[InteractionSampleBase]] = None

class Interaction(InteractionBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
