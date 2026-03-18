from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager

from src.back_end_umisumi.database.database import create_db_and_tables
from src.back_end_umisumi.routers import product, category

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan, separate_input_output_schemas=False)

app.include_router(category.router)
app.include_router(product.router)