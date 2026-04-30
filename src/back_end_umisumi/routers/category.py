from fastapi import APIRouter, Depends, HTTPException
from ..database.models.category import CategoryCreate
from sqlmodel import Session
from starlette import status
from ..database.database import get_session
from .services.category_service import CategoryService

router = APIRouter(
  prefix="/category",
  tags=["category"],
  responses= {404: {"description": "not found"}}
)

service = CategoryService()

@router.get("/", status_code=status.HTTP_200_OK)
async def read_categories(session: Session = Depends(get_session)):
  categories = service.get_all_categories(session)
  return{
      "category" : categories,
      "total" : len(categories)
    }

@router.get("/{id_category}", status_code=status.HTTP_200_OK)
async def read_category_by_id(id_category: int, session: Session = Depends(get_session)):
  category = service.get_category(id_category, session)
  
  return category

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_new_category(category_data: CategoryCreate, session: Session = Depends(get_session)):
   saved_category = service.createCategory(category_data, session)
   if not saved_category:
      raise HTTPException(status_code=400, detail="No se pudo crear la categoria")
