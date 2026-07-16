from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class HCPBase(BaseModel):
    name: str
    specialty: str
    institution: str

class HCPCreate(HCPBase):
    pass

class HCP(HCPBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
