from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from ...database.models.sale import Sale, SaleWithDetail
from ...database.models.sale_detail import SaleDetailCreate
from ...database.database import save
from .sale_detail_service import SaleDetailService

sale_detail_service = SaleDetailService()

class SaleService:
  def get_all_sales(self, session: Session):
    sales = select(Sale).options(selectinload(Sale.sale_details))
    return session.exec(sales).all()

  def get_sale(self, id_sale: int, session: Session):
    sale = session.get(Sale, id_sale)
    if not sale:
      return None
    return sale

  def create_sale(self, sale_data: SaleWithDetail, session: Session):
    new_sale = Sale.model_validate(sale_data)
    sale_details = []
    errors = []

    if not new_sale:
      return None, [], []
    
    session.add(new_sale)
    session.flush()
    
    for sale_detail in sale_data.sale_details:
      new_sale_detail = SaleDetailCreate(
        quantity=sale_detail.quantity,
        price_at_sale=sale_detail.price_at_sale,
        id_sale=new_sale.id,
        id_product=sale_detail.id_product
      )

      created_sale = sale_detail_service.create_sale_detail(new_sale_detail, session)

      if created_sale:
        sale_details.append(created_sale)
      else:
        errors.append(sale_detail.id_product)

    session.commit()
    session.refresh(new_sale)
    return new_sale, sale_details, errors
  