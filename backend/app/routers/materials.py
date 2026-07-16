from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from ..database import get_db
from ..models.material import Material
from ..models.sample import Sample
from ..schemas import material as material_schema

router = APIRouter(prefix="/materials", tags=["materials"])

@router.get("", response_model=List[material_schema.Material])
def search_materials(query: str = "", db: Session = Depends(get_db)):
    if query:
        return db.query(Material).filter(Material.name.ilike(f"%{query}%")).all()
    return db.query(Material).limit(50).all()

@router.get("/samples", response_model=List[material_schema.Sample])
def search_samples(query: str = "", db: Session = Depends(get_db)):
    if query:
        return db.query(Sample).filter(Sample.name.ilike(f"%{query}%")).all()
    return db.query(Sample).limit(50).all()
