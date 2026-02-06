import json

from datetime import datetime
from fastapi import APIRouter, status, Depends

from app.api.deps import get_bins_data
from app.core.bin_data import fetch_bins_data



router = APIRouter(prefix="/bins_collection", tags=["bins_collection"])

@router.get("/", status_code=status.HTTP_200_OK)
def get_bins_collection(data: json = Depends(get_bins_data)):
    return data


@router.post("/", status_code=status.HTTP_200_OK)
def update_now():
    fetch_bins_data()
    return {"updated": "Successfully updated", "updated at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

