from sqlmodel import Session, select
from ...database.models.user import User, UserCreate
from ...database.database import save

class UserService:
  def get_all_users(self, session: Session):
    users = select(User)
    return session.exec(users).all()

  def get_user(self, id_user: int, session: Session):
    user = session.get(User, id_user)
    if not user:
      return None
    return user

  def create_user(self, user_data: UserCreate, session: Session):
    new_user = User.model_validate(user_data)
    return save(session, new_user)
  