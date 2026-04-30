from sqlmodel import Session, select
from ...database.models.category import Category, CategoryCreate
from fastapi import HTTPException
from ...database.database import save

class CategoryService:
  def get_all_categories(self, session: Session):
    categories = select(Category)
    return session.exec(categories).all()

  def get_category(self, id_category: int, session: Session):
    category = session.get(Category, id_category)
    if not category:
      raise HTTPException(status_code=404, detail=f"La categoria {id_category} no existe")
    return category

  def createCategory(self, category_data: CategoryCreate, session: Session):
    new_category = Category.model_validate(category_data)
    return save(session, new_category)
  