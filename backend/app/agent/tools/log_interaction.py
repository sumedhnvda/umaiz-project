from langchain_core.tools import tool
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from ...database import SessionLocal
from ...models.interaction import Interaction, SentimentEnum, CreatedViaEnum, InteractionSample
from ...models.material import Material

class LogInteractionInput(BaseModel):
    hcp_id: int = Field(description="The ID of the HCP.")
    topics_discussed: Optional[str] = Field(None, description="Topics discussed during the interaction.")
    sentiment: Optional[str] = Field(None, description="Sentiment of the interaction (positive, neutral, negative).")
    outcomes: Optional[str] = Field(None, description="Outcomes of the interaction.")
    follow_up_actions: Optional[str] = Field(None, description="Follow-up actions.")
    material_ids: Optional[List[int]] = Field(None, description="List of material IDs shared.")
    sample_ids: Optional[List[int]] = Field(None, description="List of sample IDs given.")
    
@tool(args_schema=LogInteractionInput)
def log_interaction(hcp_id: int, topics_discussed: Optional[str] = None, sentiment: Optional[str] = None, outcomes: Optional[str] = None, follow_up_actions: Optional[str] = None, material_ids: Optional[List[int]] = None, sample_ids: Optional[List[int]] = None) -> str:
    """Logs a new interaction to the database. Use this when you have gathered all necessary information for an interaction."""
    db = SessionLocal()
    try:
        sentiment_enum = None
        if sentiment:
            try:
                sentiment_enum = SentimentEnum(sentiment.lower())
            except ValueError:
                pass
                
        db_interaction = Interaction(
            hcp_id=hcp_id,
            topics_discussed=topics_discussed,
            sentiment=sentiment_enum,
            outcomes=outcomes,
            follow_up_actions=follow_up_actions,
            created_via=CreatedViaEnum.chat,
            occurred_at=datetime.utcnow()
        )
        
        if material_ids:
            materials = db.query(Material).filter(Material.id.in_(material_ids)).all()
            db_interaction.materials.extend(materials)
            
        db.add(db_interaction)
        db.flush()
        
        if sample_ids:
            for s_id in sample_ids:
                db_sample = InteractionSample(interaction_id=db_interaction.id, sample_id=s_id, quantity=1)
                db.add(db_sample)
                
        db.commit()
        db.refresh(db_interaction)
        
        return f"Interaction successfully logged. ID: {db_interaction.id}"
    except Exception as e:
        db.rollback()
        return f"Error logging interaction: {str(e)}"
    finally:
        db.close()
