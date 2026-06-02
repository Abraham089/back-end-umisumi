from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .sale import Sale
    from .product import Product

class SaleDetailInSale(SQLModel):
  quantity: int
  price_at_sale: float
  id_product: int

class SaleDetailResponse(SaleDetailInSale):
  id: int

class SaleDetailCreate(SQLModel):
  quantity: int
  price_at_sale: float
  id_sale: int
  id_product: int

class SaleDetailUpdate(SQLModel):
  id: int
  quantity: int | None = None
  price_at_sale: float | None = None
  id_sale: int | None = None
  id_product: int | None = None

class SaleDetail(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  quantity: int
  price_at_sale: float
  id_sale: int = Field(foreign_key="sale.id")
  id_product: int = Field(foreign_key="product.id")
  sale: "Sale" = Relationship(back_populates="sale_details")
  product: "Product" = Relationship(back_populates="sale_details")