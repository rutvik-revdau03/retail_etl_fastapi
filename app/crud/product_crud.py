from typing import Optional
from sqlalchemy.orm import Session
from app.models.product_model import Product


def get_products(db: Session, category: Optional[str] = None, product_name: Optional[str] = None):
    query = db.query(Product)
    if category:
        query = query.filter(Product.category == category)
    if product_name:
        query = query.filter(Product.product_name.ilike(f"%{product_name}%"))
    return query.all()


def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.product_id == product_id).first()


def create_product(db: Session, product):

    db_product = Product(**product.dict())

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


def update_product(db: Session, product_id: int, product):

    db_product = db.query(Product).filter(Product.product_id == product_id).first()

    for key, value in product.dict().items():
        setattr(db_product, key, value)

    db.commit()

    return db_product


def delete_product(db: Session, product_id: int):

    db_product = db.query(Product).filter(Product.product_id == product_id).first()

    db.delete(db_product)
    db.commit()

    return True 