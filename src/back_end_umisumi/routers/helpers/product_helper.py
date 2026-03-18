from sqlmodel import Session, select
from ...database.models.product import Product


class Product_helper:
  def get_all_products(self, session: Session):
    products = select(Product)
    
    return session.exec(products).all()
  
  def get_product(self, id_product: int, session: Session):
    product = session.get(Product, id_product)
    
    return product