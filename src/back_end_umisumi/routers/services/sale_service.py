from sqlmodel import Session, select
from ...database.models.sale import Sale, SaleCreate
from ...database.database import save

class SaleService:
  def get_all_sales(self, session: Session):
    sales = select(Sale)
    return session.exec(sales).all()

  def get_sale(self, id_sale: int, session: Session):
    sale = session.get(Sale, id_sale)
    if not sale:
      return None
    return sale

  def create_sale(self, sale_data: SaleCreate, session: Session):
    new_sale = Sale.model_validate(sale_data)
    return save(session, new_sale)
  