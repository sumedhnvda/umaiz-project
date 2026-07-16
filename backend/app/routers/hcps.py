from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.hcp import HCP
from ..schemas import hcp as hcp_schema

router = APIRouter(prefix="/hcps", tags=["hcps"])

@router.get("", response_model=List[hcp_schema.HCP])
def search_hcps(query: str = "", db: Session = Depends(get_db)):
    if query:
        return db.query(HCP).filter(HCP.name.ilike(f"%{query}%") | HCP.specialty.ilike(f"%{query}%")).all()
    return db.query(HCP).limit(50).all()
