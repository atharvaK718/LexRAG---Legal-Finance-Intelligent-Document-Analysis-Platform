from sqlalchemy import Column, String, Text
from app.models.base import Base

class SavedAnswer(Base):
    __tablename__ = "saved_answers"
    
    title = Column(String(255), nullable=False)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    
    # We omit user_id since we are using single-tenant setup
