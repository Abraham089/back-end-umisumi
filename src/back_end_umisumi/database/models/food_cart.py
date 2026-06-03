from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .user import User
    from .sale import Sale

class FoodCartCreate(SQLModel):
  name: str
  id_seller: int

class FoodCartResponse(FoodCartCreate):
    id: int

class FoodCartUpdate(SQLModel):
  id: int
  name: str | None = None
  id_seller: int | None = None

class FoodCart(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  name: str
  id_seller: int = Field(foreign_key="user.id", unique=True)
  seller: "User" = Relationship(back_populates="food_cart")

  sales: List["Sale"] = Relationship(back_populates="food_cart")