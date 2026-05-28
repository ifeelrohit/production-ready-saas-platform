from fastapi import APIRouter
from app.services.localization import INDIAN_STATES, lookup_pincode

router = APIRouter(prefix="/pincode", tags=["pincode"])


@router.get("/{pin}")
async def lookup(pin: str):
    return lookup_pincode(pin)


@router.get("/india/states")
async def states():
    return INDIAN_STATES
