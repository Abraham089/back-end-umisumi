from sqlmodel import SQLModel, Field, Relationship

class UserCreate(SQLModel):
  name: str
  last_name: str
  username: str
  password_hash:str
  role: str
  is_active: str

class UserUpdate(SQLModel):
  id: str
  name: str | None = None
  last_name: str | None = None
  username: str | None = None
  password_hash:str | None = None
  role: str | None = None
  is_active: str | None = None

class User(SQLModel):
  id: int | None = Field(default=None, primary_key=True)
  name: str
  last_name: str
  username: str = Field(unique=True, index= True)
  password_hash:str
  role: str
  is_active: str