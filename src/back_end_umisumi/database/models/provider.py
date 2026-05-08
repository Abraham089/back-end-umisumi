from sqlmodel import SQLModel, Field

class ProviderCreate(SQLModel):
    company_name: str
    contact: str
    phone: str
    address: str

class ProviderUpdate(SQLModel):
    company_name: str | None = None
    contact: str | None = None
    phone: str | None = None
    address: str | None = None

class Provider(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    company_name: str = Field(index=True)
    contact: str
    phone: str
    address: str