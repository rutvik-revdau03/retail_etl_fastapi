from sqlalchemy import Column, Integer, Float
from app.database import Base

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer)
    product_id = Column(Integer)
    quantity = Column(Integer)
    price_usd = Column(Float)
    total_amount_usd = Column(Float)