from sqlmodel import create_engine, SQLModel, Session
from .models.category import Category
from .models.product import Product
from .models.user import User
from .models.food_cart import FoodCart
from .models.sale import Sale
from .models.sale_detail import SaleDetail

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    create_db_and_tables()

def get_session():
    with Session(engine) as session:
        yield session

def save(session: Session, model_instance):
    session.add(model_instance)
    session.commit()
    session.refresh(model_instance)
    return model_instance