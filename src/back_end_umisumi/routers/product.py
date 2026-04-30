from fastapi import APIRouter, Depends, HTTPException
from ..database.models.product import ProductCreate
from sqlmodel import Session
from starlette import status
from ..database.database import get_session
from .services.product_service import ProductService

router = APIRouter(
  prefix="/products",
  tags=["products"],
  responses= {404: {"description": "not found"}}
)

service = ProductService()

@router.get("/{id_product}", status_code=status.HTTP_200_OK)
async def read_product_by_id(id_product: int, session: Session = Depends(get_session)):
  product = service.get_product(id_product, session)
  if not product:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
  
  return product

@router.get("/", status_code=status.HTTP_200_OK)
async def read_product_by_name(product_name: str | None = None, session: Session = Depends(get_session)):
  if product_name:
    products = service.get_product_by_name(product_name, session)
  else:
    products = service.get_all_products(session)
  return products

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_new_product(product_data: ProductCreate, session: Session = Depends(get_session)):
   saved_product = service.createProduct(product_data, session)
   if not saved_product:
      raise HTTPException(status_code=400, detail="No se pudo crear el producto")
   return saved_product
   
@router.delete("/", status_code=status.HTTP_200_OK)
async def delete_product_by_id(id: int, session: Session = Depends(get_session)):
   service.deleteProduct(id, session)