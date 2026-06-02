from fastapi import APIRouter, Depends, HTTPException
from starlette import status

router = APIRouter(
  prefix="/food_carts",
  tags=["food_carts"],
  responses= {404: {"description": "not found"}}
)

@router.post("/")
def create_food_cart():
  