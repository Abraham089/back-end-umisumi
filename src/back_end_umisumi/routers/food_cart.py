from fastapi import APIRouter, Depends, HTTPException
from starlette import status
from .services.food_cart_service import FoodCartService
from ..database.database import get_session
from sqlmodel import Session
from ..database.models.food_cart import FoodCartCreate, FoodCartResponse

router = APIRouter(
  prefix="/food_carts",
  tags=["food_carts"],
  responses= {404: {"description": "not found"}}
)

food_cart_service = FoodCartService()

@router.post("/", response_model=FoodCartResponse, status_code=status.HTTP_201_CREATED)
def create_new_food_cart(food_cart_data: FoodCartCreate, session: Session = Depends(get_session)) -> FoodCartResponse:
    new_cart = food_cart_service.create_food_cart(food_cart_data, session)
    
    if not new_cart:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="No se pudo registrar el carrito de comida."
        )
        
    return new_cart