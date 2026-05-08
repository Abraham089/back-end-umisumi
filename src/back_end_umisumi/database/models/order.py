from sqlmodel import SQLModel, Field

class OrderCreate(SQLModel):
    product_name: str
    quantity: int
    cost: float
    id_administrator: int
    id_provider: int

class OrderUpdate(SQLModel):
    product_name: str | None = None
    quantity: int | None = None
    cost: float | None = None
    id_administrator: int | None = None
    id_provider: int | None = None

class Order(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    product_name: str
    quantity: int
    cost: float

    id_administrator: int
    id_provider: int = Field(foreign_key="provider.id")