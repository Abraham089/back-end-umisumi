from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from ..database.database import get_session
from ..database.models.provider import ProviderCreate
from .helpers.provider_helper import ProviderHelper

router = APIRouter(
    prefix="/provider",
    tags=["provider"],
    responses={404: {"description": "not found"}}
)

helper = ProviderHelper()

@router.get("/")
async def read_providers(
    session: Session = Depends(get_session)
):
    providers = helper.get_all_providers(session)

    return {
        "status": "success",
        "data": {
            "provider": providers,
            "total": len(providers)
        },
        "errors": []
    }

@router.get("/{id_provider}")
async def read_provider_by_id(
    id_provider: int,
    session: Session = Depends(get_session)
):
    provider = helper.get_provider(id_provider, session)

    return {
        "status": "success",
        "data": {
            "provider": provider
        },
        "errors": []
    }

@router.post("/")
async def create_new_provider(
    provider_data: ProviderCreate,
    session: Session = Depends(get_session)
):
    saved_provider = helper.create_provider(
        provider_data,
        session
    )

    if not saved_provider:
        raise HTTPException(
            status_code=400,
            detail="No se pudo crear el proveedor"
        )

    return {
        "status": "success",
        "data": {
            "provider": saved_provider
        },
        "errors": []
    }