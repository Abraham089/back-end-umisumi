from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..database.database import get_session
from .helpers.product_helper import Product_helper

router = APIRouter(
  prefix="/products",
  tags=["products"],
  responses= {404: {"description": "not found"}}
)

helper = Product_helper()

@router.get("/")
async def read_products(session: Session = Depends(get_session)):
  products = helper.get_all_products(session)
  return{
    "status": "success",
    "data": {
      "products" : products,
      "total" : len(products)
    },
    "errors": []
  }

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
