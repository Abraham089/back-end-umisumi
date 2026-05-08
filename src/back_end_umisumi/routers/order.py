from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from ..database.database import get_session
from ..database.models.order import OrderCreate
from .helpers.order_helper import OrderHelper

router = APIRouter(
    prefix="/order",
    tags=["order"],
    responses={404: {"description": "not found"}}
)

helper = OrderHelper()

@router.get("/")
async def read_orders(
    session: Session = Depends(get_session)
):
    orders = helper.get_all_orders(session)

    return {
        "status": "success",
        "data": {
            "order": orders,
            "total": len(orders)
        },
        "errors": []
    }

@router.get("/{id_order}")
async def read_order_by_id(
    id_order: int,
    session: Session = Depends(get_session)
):
    order = helper.get_order(id_order, session)

    return {
        "status": "success",
        "data": {
            "order": order
        },
        "errors": []
    }

@router.post("/")
async def create_new_order(
    order_data: OrderCreate,
    session: Session = Depends(get_session)
):
    saved_order = helper.create_order(
        order_data,
        session
    )

    if not saved_order:
        raise HTTPException(
            status_code=400,
            detail="No se pudo crear la orden"
        )

    return {
        "status": "success",
        "data": {
            "order": saved_order
        },
        "errors": []
    }