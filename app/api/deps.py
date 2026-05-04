from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

from app.core.config import settings

api_key_scheme = APIKeyHeader(
    name="GATEWAY_API_KEY",
    scheme_name="Bearer",
    description="API Key for accessing the API",
)


ApiKeyDep = Annotated[str, Depends(api_key_scheme)]


def check_api_key(api_key: ApiKeyDep):
    if api_key != settings.GATEWAY_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")


AuthenticationDep = Depends(check_api_key)
