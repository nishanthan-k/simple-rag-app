from fastapi import APIRouter
from app.api.ask.router import router as ask_router

router = APIRouter()

router.include_router(ask_router, prefix="/ask")