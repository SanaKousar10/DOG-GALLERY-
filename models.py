from sqlalchemy import Column, Integer, String
from database import Base

class Like(Base):
    __tablename__ = "likes"
    id = Column(Integer, primary_key=True)
    image_url = Column(String, unique=True)
    breed = Column(String)