from fastapi import APIRouter, Depends, HTTPException
from ..database.models.product import ProductCreate
from sqlmodel import Session
from ..database.database import get_session
from .helpers.product_helper import ProductHelper

router = APIRouter(
  prefix="/products",
  tags=["products"],
  responses= {404: {"description": "not found"}}
)

helper = ProductHelper()

# @router.get("/")
# async def read_products(session: Session = Depends(get_session)):
#   products = helper.get_all_products(session)
#   return{
#     "status": "success",
#     "data": {
#       "products" : products,
#       "total" : len(products)
#     },
#     "errors": []
#   }

@router.get("/{id_product}")
async def read_product_by_id(id_product: int, session: Session = Depends(get_session)):
  product = helper.get_product(id_product, session)
  if not product:
      raise HTTPException(status_code=404, detail="Producto no encontrado")
  
  return{
    "status": "success",
    "data": {
      "product" : product,
    },
    "errors": []
  }

@router.get("/")
async def read_product_by_name(product_name: str | None = None, session: Session = Depends(get_session)):
  if product_name:
    products = helper.get_product_by_name(product_name, session)
  else:
    products = helper.get_all_products(session)
  return{
    "status": "success",
    "data": {
      "product" : products,
    },
    "errors": []
  }

@router.post("/")
async def create_new_product(product_data: ProductCreate, session: Session = Depends(get_session)):
   saved_product = helper.createProduct(product_data, session)
   if not saved_product:
      raise HTTPException(status_code=400, detail="No se pudo crear el producto")
   return{
    "status": "success",
    "data": {
      "product" : saved_product,
    },
    "errors": []
  }