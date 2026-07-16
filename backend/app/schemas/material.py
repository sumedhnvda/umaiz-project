from pydantic import BaseModel
from typing import Optional

class MaterialBase(BaseModel):
    name: str
    type: str
    url: Optional[str] = None

class Material(MaterialBase):
    id: int

    class Config:
        from_attributes = True

class SampleBase(BaseModel):
    name: str
    sku: str

class Sample(SampleBase):
    id: int

    class Config:
        from_attributes = True
