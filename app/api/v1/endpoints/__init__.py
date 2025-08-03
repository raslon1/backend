from .buildings import router as buildings_router
from .activities import router as activities_router
from .organizations import router as organizations_router

__all__ = ["buildings_router", "activities_router", "organizations_router"]