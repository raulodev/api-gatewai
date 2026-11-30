from fastapi import APIRouter

from app.api.deps import AuthenticationDep
from app.api.routes import google, openrouter

api_router = APIRouter(dependencies=[AuthenticationDep])
api_router.include_router(google.router)
api_router.include_router(openrouter.router)
