from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .category import Category

class Product(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  name: str = Field(unique=True, index=True)
  description: str
  sale_price: float
  current_stock: int
  minimum_stock: int

  id_category: int = Field(foreign_key="category.id")
  category: Optional["Category"] = Relationship(back_populates="product")
