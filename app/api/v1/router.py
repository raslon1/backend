from fastapi import APIRouter
from app.api.v1.endpoints import buildings_router, activities_router, organizations_router
api_router = APIRouter(prefix="/v1")


api_router.include_router(buildings_router)
api_router.include_router(activities_router)
api_router.include_router(organizations_router)