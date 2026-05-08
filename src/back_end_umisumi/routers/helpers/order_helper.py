from sqlmodel import Session, select
from ...database.models.order import Order, OrderCreate
from fastapi import HTTPException
from ...database.database import save

class OrderHelper:

    def get_all_orders(self, session: Session):
        orders = select(Order)
        return session.exec(orders).all()

    def get_order(self, id_order: int, session: Session):
        order = session.get(Order, id_order)

        if not order:
            raise HTTPException(
                status_code=404,
                detail=f"La orden {id_order} no existe"
            )

        return order

    def create_order(
        self,
        order_data: OrderCreate,
        session: Session
    ):
        new_order = Order.model_validate(order_data)

        return save(session, new_order)