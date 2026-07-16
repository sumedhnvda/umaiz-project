from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, JSON, Text, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from ..database import Base

class SentimentEnum(str, enum.Enum):
    positive = "positive"
    neutral = "neutral"
    negative = "negative"

class CreatedViaEnum(str, enum.Enum):
    form = "form"
    chat = "chat"

interaction_materials = Table(
    'interaction_materials',
    Base.metadata,
    Column('interaction_id', Integer, ForeignKey('interactions.id', ondelete="CASCADE"), primary_key=True),
    Column('material_id', Integer, ForeignKey('materials.id', ondelete="CASCADE"), primary_key=True)
)

class InteractionSample(Base):
    __tablename__ = 'interaction_samples'
    interaction_id = Column(Integer, ForeignKey('interactions.id', ondelete="CASCADE"), primary_key=True)
    sample_id = Column(Integer, ForeignKey('samples.id', ondelete="CASCADE"), primary_key=True)
    quantity = Column(Integer, default=1)
    
    sample = relationship("Sample")

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcps.id", ondelete="SET NULL"), nullable=True)
    interaction_type = Column(String, nullable=True)
    occurred_at = Column(DateTime(timezone=True), nullable=True)
    attendees = Column(JSON, nullable=True)
    topics_discussed = Column(Text, nullable=True)
    sentiment = Column(Enum(SentimentEnum), nullable=True)
    outcomes = Column(Text, nullable=True)
    follow_up_actions = Column(Text, nullable=True)
    created_via = Column(Enum(CreatedViaEnum), default=CreatedViaEnum.form)
    raw_chat_transcript = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    hcp = relationship("HCP")
    materials = relationship("Material", secondary=interaction_materials)
    samples = relationship("InteractionSample", cascade="all, delete-orphan")
