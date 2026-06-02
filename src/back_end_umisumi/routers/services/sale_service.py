from sqlmodel import Session, select
from ...database.models.sale import Sale, SaleWithDetail
from ...database.models.sale_detail import SaleDetailCreate
from ...database.database import save
from .sale_detail_service import SaleDetailService

sale_detail_service = SaleDetailService()

class SaleService:
  def get_all_sales(self, session: Session):
    sales = select(Sale)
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
    
    try:
      session.add(new_sale)
      session.flush()
      
      for sale_detail in sale_data.sale_details:
        created_sale = sale_detail_service.create_sale_detail(new_sale.id, sale_detail, session)

        if created_sale:
          sale_details.append(created_sale)
        else:
          errors.append(sale_detail.id_product)

      if errors:
        session.rollback()
        return None, [], errors

      session.commit()
      session.refresh(new_sale)
      return new_sale, sale_details, []

    except Exception as e:
      session.rollback()
      return None, [], [0]
  
  def delete_sale(self, id_sale: int, session: Session):
    sale_detail_service.restore_stock_and_prepare_delete(id_sale, session)
    sale_to_delete = self.get_sale(id_sale, session)
    if not sale_to_delete:
      return None
    session.delete(sale_to_delete)
    session.commit()
    return id_sale