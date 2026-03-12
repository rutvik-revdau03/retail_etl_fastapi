from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from app.database import Base

class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    order_datetime = Column(DateTime)
    payment_method = Column(String(50))
    order_status = Column(String(50))