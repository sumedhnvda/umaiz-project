from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.interaction import Interaction, InteractionSample
from ..models.material import Material
from ..models.sample import Sample
from ..schemas import interaction as interaction_schema

router = APIRouter(prefix="/interactions", tags=["interactions"])

@router.post("", response_model=interaction_schema.Interaction)
def create_interaction(interaction: interaction_schema.InteractionCreate, db: Session = Depends(get_db)):
    db_interaction = Interaction(
        hcp_id=interaction.hcp_id,
        interaction_type=interaction.interaction_type,
        occurred_at=interaction.occurred_at,
        attendees=interaction.attendees,
        topics_discussed=interaction.topics_discussed,
        sentiment=interaction.sentiment,
        outcomes=interaction.outcomes,
        follow_up_actions=interaction.follow_up_actions,
        created_via=interaction.created_via,
        raw_chat_transcript=interaction.raw_chat_transcript
    )
    
    if interaction.material_ids:
        materials = db.query(Material).filter(Material.id.in_(interaction.material_ids)).all()
        db_interaction.materials.extend(materials)
        
    db.add(db_interaction)
    db.flush() # To get the id for samples
    
    if interaction.samples:
        for s in interaction.samples:
            db_sample = InteractionSample(interaction_id=db_interaction.id, sample_id=s.sample_id, quantity=s.quantity)
            db.add(db_sample)
            
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

@router.get("/{id}", response_model=interaction_schema.Interaction)
def get_interaction(id: int, db: Session = Depends(get_db)):
    interaction = db.query(Interaction).filter(Interaction.id == id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction

@router.patch("/{id}", response_model=interaction_schema.Interaction)
def update_interaction(id: int, interaction: interaction_schema.InteractionUpdate, db: Session = Depends(get_db)):
    db_interaction = db.query(Interaction).filter(Interaction.id == id).first()
    if not db_interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
        
    update_data = interaction.model_dump(exclude_unset=True)
    
    material_ids = update_data.pop("material_ids", None)
    samples = update_data.pop("samples", None)
    
    for key, value in update_data.items():
        setattr(db_interaction, key, value)
        
    if material_ids is not None:
        db_interaction.materials = []
        materials = db.query(Material).filter(Material.id.in_(material_ids)).all()
        db_interaction.materials.extend(materials)
        
    if samples is not None:
        db.query(InteractionSample).filter(InteractionSample.interaction_id == id).delete()
        for s in samples:
            db_sample = InteractionSample(interaction_id=db_interaction.id, sample_id=s['sample_id'], quantity=s['quantity'])
            db.add(db_sample)
            
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

@router.get("", response_model=List[interaction_schema.Interaction])
def list_interactions(db: Session = Depends(get_db)):
    return db.query(Interaction).order_by(Interaction.created_at.desc()).limit(100).all()
