from fastapi import APIRouter

from app.api.endpoints.bin_data import router as bins_router

router = APIRouter()

@router.get("/api_health")
async def health_check():
    return {"status": "OK"}

router.include_router(bins_router)
