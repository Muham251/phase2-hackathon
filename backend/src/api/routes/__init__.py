# This file makes the 'routes' directory a Python package.
from fastapi import APIRouter
from . import tasks
from . import auth # Import auth router

api_router = APIRouter()
api_router.include_router(tasks.router) # Include tasks router
api_router.include_router(auth.router) # Include auth router