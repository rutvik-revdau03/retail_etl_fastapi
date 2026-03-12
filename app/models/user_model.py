from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True)
    user_name = Column(String(100))
    email = Column(String(200))
    country = Column(String(50))
    city = Column(String(50))