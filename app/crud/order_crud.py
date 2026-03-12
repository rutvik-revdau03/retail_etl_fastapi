from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.order_model import Order


def get_orders(
    db: Session,
    status: Optional[str] = None,
    payment_method: Optional[str] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None
):
    query = db.query(Order)
    if status:
        query = query.filter(Order.order_status == status)
    if payment_method:
        query = query.filter(Order.payment_method == payment_method)
    if date_from:
        query = query.filter(Order.order_datetime >= date_from)
    if date_to:
        query = query.filter(Order.order_datetime <= date_to)
    return query.all()


def get_order(db: Session, order_id: int):
    return db.query(Order).filter(Order.order_id == order_id).first()


def create_order(db: Session, order):

    db_order = Order(**order.dict())

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    return db_order


def update_order(db: Session, order_id: int, order):

    db_order = db.query(Order).filter(Order.order_id == order_id).first()

    for key, value in order.dict().items():
        setattr(db_order, key, value)

    db.commit()

    return db_order


def delete_order(db: Session, order_id: int):

    db_order = db.query(Order).filter(Order.order_id == order_id).first()

    db.delete(db_order)
    db.commit()

    return True