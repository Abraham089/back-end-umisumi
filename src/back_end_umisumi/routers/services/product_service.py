from sqlmodel import Session, select
from ...database.models.product import Product, ProductCreate, ProductUpdate
from ...database.database import save
from .category_service import CategoryService
from fastapi import HTTPException

category_helper = CategoryService()

class ProductService:
  def get_all_products(self, session: Session):
    products = select(Product)
    return session.exec(products).all()
  
  def get_product(self, id_product: int, session: Session):
    product = session.get(Product, id_product)
    if not product:
      return None
    return product
  
  def get_product_by_name(self, product_name: str, session: Session):
    searching = f"%{product_name}%"
    products = select(Product).where(Product.name.ilike(searching))
    return session.exec(products).all()
  
  def create_product(self, product_data: ProductCreate, session: Session):
    category_helper.get_category(product_data.id_category, session)
    new_product = Product.model_validate(product_data)
    return save(session, new_product)
  
  def delete_product(self, id_product: int, session: Session):
    product_to_delete = self.get_product(id_product, session)
    if not product_to_delete:
      return None
    session.delete(product_to_delete)
    session.commit()
    return id_product

  def edit_product(self, product_data: ProductUpdate, session: Session):
    edited_product = self.get_product(product_data.id, session)
    if not edited_product:
      return None
    
    if product_data.name is not None:
      edited_product.name = product_data.name
    if product_data.description is not None:
      edited_product.description = product_data.description
    if product_data.img is not None:
      edited_product.img = product_data.img
    if product_data.sale_price is not None:
      edited_product.sale_price = product_data.sale_price
    if product_data.current_stock is not None:
      edited_product.current_stock = product_data.current_stock
    if product_data.minimum_stock is not None:
      edited_product.minimum_stock = product_data.minimum_stock
    if product_data.id_category is not None:
      edited_product.id_category = product_data.id_category

    return save(session, edited_product)
  
  def subtract_stock(self, product_id: int, quantity: int, session: Session) -> bool:
    product = session.get(Product, product_id)
    if not product or product.current_stock < quantity:
      return False
        
    product.current_stock -= quantity
    session.add(product)
    return True

  def add_stock(self, product_id: int, quantity: int, session: Session):
    product = session.get(Product, product_id)
    if product:
      product.current_stock += quantity
      session.add(product)