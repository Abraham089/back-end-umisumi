from sqlmodel import Session, select
from ...database.models.sale_detail import SaleDetail, SaleDetailCreate
from ...database.database import save

class SaleDetailService:
  def get_all_sale_details(self, session: Session):
    sale_details = select(SaleDetail)
    return session.exec(sale_details).all()

  def get_sale_detail(self, id_sale_detail: int, session: Session):
    sale_detail = session.get(SaleDetail, id_sale_detail)
    if not sale_detail:
      return None
    return sale_detail

  def create_sale_detail(self, sale_detail_data: SaleDetailCreate, session: Session):
    new_sale_detail = SaleDetail.model_validate(sale_detail_data)
    if not new_sale_detail:
      return None
    return save(session, new_sale_detail)
  