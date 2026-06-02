from fastapi import APIRouter, Depends, HTTPException
from starlette import status
from .services.user_service import UserService
from ..database.database import get_session
from sqlmodel import Session
from ..database.models.user import UserCreate, UserResponse

router = APIRouter(
  prefix="/users",
  tags=["users"],
  responses= {404: {"description": "not found"}}
)

user_service = UserService()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_new_user(user_data: UserCreate, session: Session = Depends(get_session)) -> UserResponse:
    """
    Registra un nuevo usuario en el sistema (vendedor, administrador, etc.).
    """
    new_user = user_service.create_user(user_data, session)
    
    if not new_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="No se pudo registrar el usuario."
        )
        
    return new_user