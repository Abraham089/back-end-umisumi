from sqlmodel import SQLModel, Field, Relationship
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .product import Product

class CategoryCreate(SQLModel):
   name: str

class CategoryGet(SQLModel):
   id: int
   name: str

class Category(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  name: str = Field(unique=True, index=True)
  products: List["Product"] = Relationship(back_populates="category")
