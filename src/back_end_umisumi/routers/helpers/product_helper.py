from sqlmodel import Session, select
from ...database.models.product import Product, ProductCreate
from ...database.database import save
from .category_helper import CategoryHelper
from fastapi import HTTPException

category_helper = CategoryHelper()

class ProductHelper:
  def get_all_products(self, session: Session):
    products = select(Product)
    return session.exec(products).all()
  
  def get_product(self, id_product: int, session: Session):
    product = session.get(Product, id_product)
    if not product:
      raise HTTPException(status_code=400, detail="El producto no existe")
    return product
  
  def createProduct(self, product_data: ProductCreate, session: Session):
    category_helper.get_category(product_data.id_category, session)
    new_product = Product.model_validate(product_data)
    return save(session, new_product)
  
  def deleteProductID(self, id_product: int, session: Session):
    product = session.get(Product, id_product)
    if not product:
      raise HTTPException(status_code=400, detail="El producto no existe")
    session.delete(product)
    session.commit()
    return product
  
  def deleteProductByName(self, name_product: str, session: Session):
    product = session.exec(select(Product).where(Product.name == name_product)).first()
    if not product:
      raise HTTPException(status_code=400, detail="El producto no existe")
    session.delete(product)
    session.commit()
    return product