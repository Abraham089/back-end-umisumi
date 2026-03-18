from fastapi import APIRouter, Depends, HTTPException
from ..database.models.category import CategoryCreate
from sqlmodel import Session
from ..database.database import get_session
from .helpers.category_helper import CategoryHelper

router = APIRouter(
  prefix="/category",
  tags=["category"],
  responses= {404: {"description": "not found"}}
)

helper = CategoryHelper()

@router.get("/")
async def read_categories(session: Session = Depends(get_session)):
  categories = helper.get_all_categories(session)
  return{
    "status": "success",
    "data": {
      "category" : categories,
      "total" : len(categories)
    },
    "errors": []
  }

@router.get("/{id_category}")
async def read_category_by_id(id_category: int, session: Session = Depends(get_session)):
  category = helper.get_category(id_category, session)
  
  return{
    "status": "success",
    "data": {
      "category" : category,
    },
    "errors": []
  }

@router.post("/")
async def create_new_category(category_data: CategoryCreate, session: Session = Depends(get_session)):
   saved_category = helper.createCategory(category_data, session)
   if not saved_category:
      raise HTTPException(status_code=400, detail="No se pudo crear la categoria")
   return{
    "status": "success",
    "data": {
      "category" : saved_category,
    },
    "errors": []
  }
