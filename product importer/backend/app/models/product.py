
from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    sku = Column(String, unique=True, index=True)
    name = Column(String)
    description = Column(String)
    active = Column(Boolean, default=True)
