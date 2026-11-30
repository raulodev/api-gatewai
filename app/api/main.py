from fastapi import APIRouter

from app.api.deps import AuthenticationDep
from app.api.routes import google, groq, openrouter

api_router = APIRouter(dependencies=[AuthenticationDep])
api_router.include_router(google.router)
api_router.include_router(openrouter.router)
api_router.include_router(groq.router)
