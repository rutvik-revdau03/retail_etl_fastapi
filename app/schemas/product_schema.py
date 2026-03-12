from pydantic import BaseModel


class ProductBase(BaseModel):
    product_name: str
    category: str
    price_usd: float


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductResponse(ProductBase):
    product_id: int

    class Config:
        from_attributes = True