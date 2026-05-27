from fastapi import APIRouter, Depends, HTTPException
from starlette import status

router = APIRouter(
  prefix="/sales",
  tags=["sales"],
  responses= {404: {"description": "not found"}}
)
