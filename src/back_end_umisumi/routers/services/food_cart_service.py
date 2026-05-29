from sqlmodel import Session, select
from ...database.models.food_cart import FoodCart, FoodCartCreate
from ...database.database import save

class FoodCartService:
  def get_all_food_carts(self, session: Session):
    food_cart = select(FoodCart)
    return session.exec(food_cart).all()

  def get_food_cart(self, id_food_cart: int, session: Session):
    food_cart = session.get(FoodCart, id_food_cart)
    if not food_cart:
      return None
    return food_cart

  def create_food_cart(self, food_cart_data: FoodCartCreate, session: Session):
    new_food_cart = FoodCart.model_validate(food_cart_data)
    return save(session, new_food_cart)
  