from sqlmodel import Session, select
from ...database.models.sale import Sale, SaleWithDetail, SaleDetailInSale
from sqlalchemy.orm import selectinload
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
    try:
      sale_dict = sale_data.model_dump()
      details_data = sale_dict.pop("sale_details", [])

      new_sale = Sale.model_validate(sale_dict)
      sale_details = []
      errors = []
      calculated_total_price = 0.0

      if not new_sale:
        return None, [], []
      

      session.add(new_sale)
      session.flush()
      
      for detail_dict in details_data:
        detail_schema = SaleDetailInSale(**detail_dict)
        created_sale_detail = sale_detail_service.create_sale_detail(new_sale.id, detail_schema, session)

        if created_sale_detail:
          sale_details.append(created_sale_detail)
          calculated_total_price += created_sale_detail.quantity * created_sale_detail.price_at_sale
        else:
          errors.append(detail_schema.id_product)

      if errors:
        session.rollback()
        return None, [], errors
      
      new_sale.total_price = calculated_total_price
      session.add(new_sale)

      session.commit()
      session.refresh(new_sale)
      return new_sale, sale_details, []

    except Exception as e:
      session.rollback()
      print(f"El error real es: {e}")
      return None, [], [0]
  
  def delete_sale(self, id_sale: int, session: Session):
    sale_detail_service.restore_stock_and_prepare_delete(id_sale, session)
    sale_to_delete = self.get_sale(id_sale, session)
    if not sale_to_delete:
      return None
    session.delete(sale_to_delete)
    session.commit()
    return id_sale