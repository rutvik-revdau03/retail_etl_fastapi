from typing import Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.order_item_schema import OrderItemCreate, OrderItemUpdate, OrderItemResponse
from app.crud import order_item_crud

router = APIRouter(prefix="/order-items", tags=["Order Items"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[OrderItemResponse])
def get_order_items(
    order_id: Optional[int] = None,
    product_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    return order_item_crud.get_order_items(db, order_id=order_id, product_id=product_id)

@router.post("/", response_model=OrderItemResponse)
def create_order_item(order_item: OrderItemCreate, db: Session = Depends(get_db)):
    return order_item_crud.create_order_item(db, order_item)

@router.put("/{id}", response_model=OrderItemResponse)
def update_order_item(id: int, order_item: OrderItemUpdate, db: Session = Depends(get_db)):
    return order_item_crud.update_order_item(db, id, order_item)

@router.delete("/{id}")
def delete_order_item(id: int, db: Session = Depends(get_db)):
    order_item_crud.delete_order_item(db, id)
    return {"message": "Order item deleted"}
