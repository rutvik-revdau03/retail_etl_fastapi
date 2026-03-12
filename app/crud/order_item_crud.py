from typing import Optional
from sqlalchemy.orm import Session
from app.models.order_item_model import OrderItem

def get_order_items(db: Session, order_id: Optional[int] = None, product_id: Optional[int] = None):
    query = db.query(OrderItem)
    if order_id is not None:
        query = query.filter(OrderItem.order_id == order_id)
    if product_id is not None:
        query = query.filter(OrderItem.product_id == product_id)
    return query.all()

def get_order_item(db: Session, id: int):
    return db.query(OrderItem).filter(OrderItem.id == id).first()

def create_order_item(db: Session, order_item):
    db_order_item = OrderItem(**order_item.dict())
    db.add(db_order_item)
    db.commit()
    db.refresh(db_order_item)
    return db_order_item

def update_order_item(db: Session, id: int, order_item):
    db_order_item = db.query(OrderItem).filter(OrderItem.id == id).first()
    if db_order_item:
        for key, value in order_item.dict().items():
            setattr(db_order_item, key, value)
        db.commit()
    return db_order_item

def delete_order_item(db: Session, id: int):
    db_order_item = db.query(OrderItem).filter(OrderItem.id == id).first()
    if db_order_item:
        db.delete(db_order_item)
        db.commit()
    return True
