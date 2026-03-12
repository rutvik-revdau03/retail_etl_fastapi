from typing import Optional
from sqlalchemy.orm import Session
from app.models.user_model import User


def get_users(db: Session, country: Optional[str] = None, city: Optional[str] = None, user_name: Optional[str] = None):
    query = db.query(User)
    if country:
        query = query.filter(User.country == country)
    if city:
        query = query.filter(User.city == city)
    if user_name:
        query = query.filter(User.user_name.ilike(f"%{user_name}%"))
    return query.all()


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.user_id == user_id).first()


def create_user(db: Session, user):

    db_user = User(**user.dict())

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def update_user(db: Session, user_id: int, user):

    db_user = db.query(User).filter(User.user_id == user_id).first()

    for key, value in user.dict().items():
        setattr(db_user, key, value)

    db.commit()

    return db_user


def delete_user(db: Session, user_id: int):

    db_user = db.query(User).filter(User.user_id == user_id).first()

    db.delete(db_user)
    db.commit()

    return True