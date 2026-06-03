from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from src.back_end_umisumi.database.database import create_db_and_tables
from src.back_end_umisumi.routers import product, category, sales, user, food_cart

load_dotenv()
localhost_url = os.getenv("LOCALHOST")
ip_direction_url = os.getenv("IP_DIRECTION")

origins = [
    localhost_url,
    ip_direction_url
]

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan, separate_input_output_schemas=False)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(category.router)
app.include_router(product.router)
app.include_router(sales.router)
app.include_router(food_cart.router)
app.include_router(user.router)