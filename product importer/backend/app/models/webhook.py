
from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Webhook(Base):
    __tablename__ = "webhooks"
    id = Column(Integer, primary_key=True)
    url = Column(String)
    event = Column(String)
    enabled = Column(Boolean, default=True)
