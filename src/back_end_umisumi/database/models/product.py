from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING, List

if TYPE_CHECKING:
    from .category import Category
    from .sale_detail import SaleDetail

class ProductCreate(SQLModel):
   name: str
   description: str
   img: str
   sale_price: float
   current_stock: int
   minimum_stock: int
   id_category: int

class ProductUpdate(SQLModel):
   id: int
   name: str | None = None
   description: str | None = None
   img: str | None = None
   sale_price: float | None = None
   current_stock: int | None = None
   minimum_stock: int | None = None
   id_category: int | None = None

class Product(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  name: str = Field(unique=True, index=True)
  description: str
  img: str
  sale_price: float
  current_stock: int
  minimum_stock: int

  id_category: int = Field(foreign_key="category.id")
  category: Optional["Category"] = Relationship(back_populates="products")
  sale_details: List["SaleDetail"] = Relationship(back_populates="product")