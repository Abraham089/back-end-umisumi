from fastapi import APIRouter, Depends, HTTPException
from starlette import status

router = APIRouter(
  prefix="/users",
  tags=["users"],
  responses= {404: {"description": "not found"}}
)

