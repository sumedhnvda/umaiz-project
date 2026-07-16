from langchain_core.tools import tool
from pydantic import BaseModel, Field
from typing import List, Optional
from ...database import SessionLocal
from ...models.interaction import Interaction, SentimentEnum, InteractionSample
from ...models.material import Material

class EditInteractionInput(BaseModel):
    interaction_id: int = Field(description="The ID of the interaction to edit.")
    topics_discussed: Optional[str] = Field(None, description="Updated topics discussed.")
    sentiment: Optional[str] = Field(None, description="Updated sentiment (positive, neutral, negative).")
    outcomes: Optional[str] = Field(None, description="Updated outcomes.")
    follow_up_actions: Optional[str] = Field(None, description="Updated follow-up actions.")
    material_ids: Optional[List[int]] = Field(None, description="Updated list of material IDs.")
    sample_ids: Optional[List[int]] = Field(None, description="Updated list of sample IDs.")
    
@tool(args_schema=EditInteractionInput)
def edit_interaction(interaction_id: int, topics_discussed: Optional[str] = None, sentiment: Optional[str] = None, outcomes: Optional[str] = None, follow_up_actions: Optional[str] = None, material_ids: Optional[List[int]] = None, sample_ids: Optional[List[int]] = None) -> str:
    """Edits an existing interaction."""
    db = SessionLocal()
    try:
        db_interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
        if not db_interaction:
            return f"Interaction {interaction_id} not found."
            
        if topics_discussed is not None:
            db_interaction.topics_discussed = topics_discussed
        if sentiment is not None:
            try:
                db_interaction.sentiment = SentimentEnum(sentiment.lower())
            except ValueError:
                pass
        if outcomes is not None:
            db_interaction.outcomes = outcomes
        if follow_up_actions is not None:
            db_interaction.follow_up_actions = follow_up_actions
            
        if material_ids is not None:
            db_interaction.materials = []
            materials = db.query(Material).filter(Material.id.in_(material_ids)).all()
            db_interaction.materials.extend(materials)
            
        if sample_ids is not None:
            db.query(InteractionSample).filter(InteractionSample.interaction_id == interaction_id).delete()
            for s_id in sample_ids:
                db_sample = InteractionSample(interaction_id=interaction_id, sample_id=s_id, quantity=1)
                db.add(db_sample)
                
        db.commit()
        return f"Interaction {interaction_id} successfully updated."
    except Exception as e:
        db.rollback()
        return f"Error updating interaction: {str(e)}"
    finally:
        db.close()
