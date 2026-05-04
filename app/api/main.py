from fastapi import APIRouter

from app.api.deps import AuthenticationDep
from app.api.routes import google

api_router = APIRouter(dependencies=[AuthenticationDep])
api_router.include_router(google.router)
