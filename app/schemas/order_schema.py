from pydantic import BaseModel
from datetime import datetime


class OrderBase(BaseModel):
    user_id: int
    order_datetime: datetime
    payment_method: str
    order_status: str


class OrderCreate(OrderBase):
    pass


class OrderUpdate(OrderBase):
    pass


class OrderResponse(OrderBase):
    order_id: int

    class Config:
        from_attributes = True