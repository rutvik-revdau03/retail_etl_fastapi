from pydantic import BaseModel


class UserBase(BaseModel):
    user_name: str
    email: str
    country: str
    city: str


class UserCreate(UserBase):
    pass


class UserUpdate(UserBase):
    pass


class UserResponse(UserBase):
    user_id: int

    class Config:
        from_attributes = True