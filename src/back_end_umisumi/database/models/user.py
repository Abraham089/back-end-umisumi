from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .food_cart import FoodCart

class UserBase(SQLModel):
    name: str
    last_name: str
    username: str
    role: str
    is_active: bool

class UserCreate(UserBase):
    password_hash: str

class UserResponse(UserBase):
    id: int

class UserUpdate(SQLModel):
  id: int
  name: str | None = None
  last_name: str | None = None
  username: str | None = None
  password_hash:str | None = None
  role: str | None = None
  is_active: bool = True

class User(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  name: str
  last_name: str
  username: str = Field(unique=True, index= True)
  password_hash:str
  role: str
  is_active: bool
  
  food_cart: Optional["FoodCart"] = Relationship(back_populates="seller")