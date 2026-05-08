from sqlmodel import Session, select
from ...database.models.provider import Provider, ProviderCreate
from fastapi import HTTPException
from ...database.database import save

class ProviderHelper:

    def get_all_providers(self, session: Session):
        providers = select(Provider)
        return session.exec(providers).all()

    def get_provider(self, id_provider: int, session: Session):
        provider = session.get(Provider, id_provider)

        if not provider:
            raise HTTPException(
                status_code=404,
                detail=f"El proveedor {id_provider} no existe"
            )

        return provider

    def create_provider(
        self,
        provider_data: ProviderCreate,
        session: Session
    ):
        new_provider = Provider.model_validate(provider_data)

        return save(session, new_provider)