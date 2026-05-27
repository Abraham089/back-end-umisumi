from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, List
from datetime import datetime

if TYPE_CHECKING:
    from .food_cart import FoodCart
    from .sale_detail import SaleDetailCreate

class SaleCreate(SQLModel):
  date: datetime
  total_price: float
  id_food_cart: int

class SaleCreateModel(SaleCreate):
   sale_details: List[SaleDetailCreate]

   model_config ={
      "json_schema_extra": {
        "example": {
          "date": "datetime",
          "total_price": "float",
          "id_food_cart": "int",
          "sale_details": {
              "address_1": "354 calle de ejemplo",
              "city": "ciudad de ejemplo",
              "country": "pais de ejemplo"
              }
          }
      }
   }
  
class SaleUpdate(SQLModel):
  id: int
  date: datetime | None = None
  total_price: float | None = None
  id_food_cart: int | None = None

class Sale(SQLModel, table=True):
  id: int | None = Field(default=None, primary_key=True)
  date: datetime = Field(default_factory=datetime.utcnow)
  total_price: float
  id_food_cart: int = Field(foreign_key="foodcart.id")
  food_cart: "FoodCart" = Relationship(back_populates="sales")

  sale_details: List["SaleDetail"] = Relationship(back_populates="sale")