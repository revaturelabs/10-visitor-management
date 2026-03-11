from fastapi import APIRouter
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.visitors import router as visitors_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(visitors_router)
